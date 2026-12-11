// Iqamly Studio: a private page (iqamly.com/studio) for the video bot.
// Start a video edit, watch its progress, play/download the results, change captions, send a voice file.
//
// Needs two Cloudflare secrets (Workers → iqamly-site → Settings → Variables and Secrets):
//   STUDIO_PASSWORD  the password for the page (at least 10 characters)
//   GITHUB_TOKEN     a fine-grained GitHub token for ONLY the iqamly-video-bot repo:
//                    Issues = Read and write, Contents = Read and write
// The token never reaches the browser. Optional: BOT_REPO (default below).

import PAGE from "./studio.html";

const REPO_DEFAULT = "nurmohammad0419/iqamly-video-bot";
const MAX_UPLOAD = 95 * 1024 * 1024; // Cloudflare's request limit is 100 MB
const DAY = 86400;

function json(data, status = 200, extra = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...extra },
  });
}

// ---------- login ----------
const enc = new TextEncoder();
async function hmac(key, msg) {
  const k = await crypto.subtle.importKey("raw", enc.encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, enc.encode(msg));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
async function same(a, b, key) { return (await hmac(key, "cmp:" + a)) === (await hmac(key, "cmp:" + b)); }

async function makeCookie(env) {
  const exp = Math.floor(Date.now() / 1000) + 30 * DAY;
  const sig = await hmac(env.STUDIO_PASSWORD, "studio:" + exp);
  return `st=${exp}.${sig}; Path=/; Max-Age=${30 * DAY}; HttpOnly; Secure; SameSite=Strict`;
}
async function loggedIn(request, env) {
  const m = (request.headers.get("cookie") || "").match(/(?:^|;\s*)st=(\d+)\.([0-9a-f]{64})/);
  if (!m || Number(m[1]) < Date.now() / 1000) return false;
  return same(m[2], await hmac(env.STUDIO_PASSWORD, "studio:" + m[1]), env.STUDIO_PASSWORD);
}

// too many wrong passwords → wait 15 minutes (kept in the same D1 database as feedback)
async function failures(env, add) {
  if (!env.DB) return 0;
  await env.DB.prepare("CREATE TABLE IF NOT EXISTS studio_fail (ts INTEGER NOT NULL)").run();
  const now = Math.floor(Date.now() / 1000);
  if (add) await env.DB.prepare("INSERT INTO studio_fail (ts) VALUES (?)").bind(now).run();
  await env.DB.prepare("DELETE FROM studio_fail WHERE ts < ?").bind(now - 900).run();
  const r = await env.DB.prepare("SELECT COUNT(*) AS n FROM studio_fail").first();
  return r ? r.n : 0;
}

async function login(request, env) {
  if ((await failures(env, false)) >= 8) return json({ ok: false, error: "locked" }, 429);
  let body = {};
  try { body = await request.json(); } catch {}
  const pw = String(body.password || "");
  if (pw && await same(pw, env.STUDIO_PASSWORD, env.STUDIO_PASSWORD)) {
    if (env.DB) await env.DB.prepare("DELETE FROM studio_fail").run();
    return json({ ok: true }, 200, { "set-cookie": await makeCookie(env) });
  }
  await failures(env, true);
  await new Promise((r) => setTimeout(r, 800));
  return json({ ok: false, error: "wrong" }, 401);
}

// ---------- GitHub ----------
function gh(env, path, opts = {}) {
  const repo = env.BOT_REPO || REPO_DEFAULT;
  const url = path.startsWith("https://") ? path : `https://api.github.com/repos/${repo}${path}`;
  return fetch(url, {
    ...opts,
    headers: {
      authorization: `Bearer ${env.GITHUB_TOKEN}`,
      accept: "application/vnd.github+json",
      "user-agent": "iqamly-studio",
      "x-github-api-version": "2022-11-28",
      ...(opts.headers || {}),
    },
  });
}
async function ghJson(env, path, opts) {
  const r = await gh(env, path, opts);
  if (!r.ok) throw new Error(`GitHub ${r.status}`);
  return r.json();
}
// the title the user typed (the issue body has "title: …"); the issue title is the fallback
const titleOf = (i) => ((i.body || "").match(/^[ \t]*(?:title|টাইটেল|শিরোনাম)[ \t]*[:：][ \t]*(\S.*)$/im) || [])[1]?.trim()
  || i.title.replace(/^ভিডিও:\s*/, "") || `ভিডিও #${i.number}`;
const isBot = (c) => c.user && c.user.type === "Bot";

// what the bot's last message says
function status(issue, comments) {
  const bot = comments.filter(isBot);
  const last = bot[bot.length - 1];
  const lastMine = [...comments].reverse().find((c) => !isBot(c));
  const age = (t) => (Date.now() - Date.parse(t)) / 1000;
  if (lastMine && (!last || Date.parse(lastMine.created_at) > Date.parse(last.created_at)) && age(lastMine.created_at) < 600)
    return "starting";
  if (!last) return age(issue.created_at) < 600 ? "starting" : "idle";
  const t = last.body.trim();
  if (t.startsWith("⏳")) return "running";
  if (t.startsWith("✅")) return "done";
  if (t.startsWith("❌")) return "failed";
  return "idle";
}

async function jobs(env) {
  const [issues, comments] = await Promise.all([
    ghJson(env, "/issues?state=all&per_page=40&sort=created&direction=desc"),
    ghJson(env, "/issues/comments?sort=created&direction=desc&per_page=100"),
  ]);
  const byIssue = {};
  for (const c of comments.reverse()) {
    const n = Number(c.issue_url.split("/").pop());
    (byIssue[n] = byIssue[n] || []).push(c);
  }
  return issues.filter((i) => !i.pull_request).map((i) => ({
    n: i.number,
    title: titleOf(i),
    created: i.created_at,
    status: status(i, byIssue[i.number] || []),
  }));
}

async function assetText(env, id) {
  const r = await gh(env, `/releases/assets/${id}`, { headers: { accept: "application/octet-stream" }, redirect: "manual" });
  const loc = r.headers.get("location");
  const r2 = loc ? await fetch(loc) : r;
  return r2.ok ? r2.text() : "";
}

async function job(env, n) {
  const [issue, comments, releases] = await Promise.all([
    ghJson(env, `/issues/${n}`),
    ghJson(env, `/issues/${n}/comments?per_page=100`),
    ghJson(env, "/releases?per_page=100"),
  ]);
  const rel = releases
    .filter((r) => r.tag_name.startsWith(`video-${n}-`))
    .sort((a, b) => Date.parse(b.created_at) - Date.parse(a.created_at))[0];
  const files = {};
  let captions = "", script = "", yt = null;
  if (rel) {
    for (const a of rel.assets) files[a.name] = { id: a.id, size: a.size };
    const tasks = [];
    if (files["captions.txt"]) tasks.push(assetText(env, files["captions.txt"].id).then((t) => (captions = t)));
    if (files["voice-script.txt"]) tasks.push(assetText(env, files["voice-script.txt"].id).then((t) => (script = t)));
    if (files["youtube.json"]) tasks.push(assetText(env, files["youtube.json"].id).then((t) => { try { yt = JSON.parse(t); } catch {} }));
    await Promise.all(tasks);
  }
  const fail = [...comments].reverse().find((c) => isBot(c) && c.body.startsWith("❌"));
  return {
    n,
    title: titleOf(issue),
    status: status(issue, comments),
    made: rel ? rel.created_at : null,
    files,
    captions: captions.split("\n").filter((l) => /^\s*\d+\s*\|/.test(l)).join("\n"),
    script: script.split("\n").slice(2).join("\n").trim(),
    youtube: yt && { title: String(yt.title || ""), shorts_title: String(yt.shorts_title || ""), description: String(yt.description || ""), tags: String(yt.tags || "") },
    failLink: fail ? (fail.body.match(/https:\/\/github\.com\/\S+/) || [""])[0] : "",
  };
}

const clean = (s, max) => String(s || "").replace(/[\r\n]+/g, " ").trim().slice(0, max);
const isLink = (s) => /^https:\/\/\S+$/.test(s) || /^gh:[\w.-]+\/[\w.-]+$/.test(s);

async function newJob(env, body) {
  const title = clean(body.title, 120), video = clean(body.video, 500), cut = clean(body.cut, 200);
  const images = (Array.isArray(body.images) ? body.images : []).map((x) => clean(x, 200)).filter(isLink).slice(0, 40);
  if (!title || (!isLink(video) && !images.length)) return json({ ok: false, error: "title and video or screenshots needed" }, 400);
  const text = images.length ? `title: ${title}\nimages: ${images.join(" ")}\n` : `title: ${title}\nvideo: ${video}\ncut: ${cut}\n`;
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `ভিডিও: ${title}`, body: text }) });
  return json({ ok: true, n: i.number });
}

async function update(env, n, body) {
  const lines = [];
  if (body.captions) {
    const caps = String(body.captions).split("\n").map((l) => l.trim()).filter((l) => /^\d+\s*\|\s*\S/.test(l)).slice(0, 60);
    lines.push(...caps.map((l) => l.slice(0, 200)));
  }
  const voice = clean(body.voice, 500);
  if (voice) { if (!isLink(voice)) return json({ ok: false, error: "bad link" }, 400); lines.push(`voice: ${voice}`); }
  const cut = clean(body.cut, 200);
  if (cut) lines.push(`cut: ${cut}`);
  if (body.fresh) lines.push("আবার নতুন (again)");
  else if (!lines.length) lines.push("আবার (again)");
  await ghJson(env, `/issues/${n}/comments`, { method: "POST", body: JSON.stringify({ body: lines.join("\n") }) });
  return json({ ok: true });
}

// a file the browser can play or save. GitHub gives a short-lived link with a generic type that
// iPhone will not play, so the bytes pass through here with the right type (and seeking still works).
const TYPES = { mp4: "video/mp4", jpg: "image/jpeg", zip: "application/zip", txt: "text/plain; charset=utf-8", json: "application/json" };
async function file(request, env, id, url) {
  const r = await gh(env, `/releases/assets/${id}`, { headers: { accept: "application/octet-stream" }, redirect: "manual" });
  const loc = r.headers.get("location");
  if (!loc) return new Response("Not found", { status: 404 });
  const range = request.headers.get("range");
  const s = await fetch(loc, { headers: range ? { range } : {} });
  const h = new Headers({ "cache-control": "private, max-age=600", "accept-ranges": "bytes" });
  for (const k of ["content-length", "content-range"]) if (s.headers.get(k)) h.set(k, s.headers.get(k));
  const t = url.searchParams.get("t") || "";
  h.set("content-type", TYPES[t] || "application/octet-stream");
  const name = (url.searchParams.get("name") || "").replace(/[^\w.-]/g, "");
  if (name) h.set("content-disposition", `attachment; filename="${name}"`);
  return new Response(s.body, { status: s.status, headers: h });
}

// voice (or a small video) straight from the phone → kept in the bot repo's "uploads" release
async function upload(request, env, url) {
  const len = Number(request.headers.get("content-length") || 0);
  if (!len || len > MAX_UPLOAD) return json({ ok: false, error: "too big" }, 413);
  const ext = (url.searchParams.get("ext") || "bin").toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 5) || "bin";
  const kind = ["video", "image"].includes(url.searchParams.get("kind")) ? url.searchParams.get("kind") : "voice";
  let rel = await gh(env, "/releases/tags/uploads");
  if (rel.status === 404) {
    rel = await gh(env, "/releases", { method: "POST", body: JSON.stringify({ tag_name: "uploads", name: "Uploads from Iqamly Studio", prerelease: true, body: "Files sent from iqamly.com/studio" }) });
  }
  if (!rel.ok) return json({ ok: false, error: `GitHub ${rel.status}` }, 502);
  const r = await rel.json();
  const name = `${kind}-${Date.now()}-${crypto.randomUUID().slice(0, 6)}.${ext}`;
  const { readable, writable } = new FixedLengthStream(len);
  request.body.pipeTo(writable);
  const up = await gh(env, `https://uploads.github.com/repos/${env.BOT_REPO || REPO_DEFAULT}/releases/${r.id}/assets?name=${name}`, {
    method: "POST",
    body: readable,
    headers: { "content-type": request.headers.get("content-type") || "application/octet-stream", "content-length": String(len) },
  });
  if (!up.ok) return json({ ok: false, error: `GitHub ${up.status}` }, 502);
  return json({ ok: true, ref: `gh:uploads/${name}` });
}

// ---------- router ----------
export async function handleStudio(request, env, url) {
  const p = url.pathname;
  if (p === "/studio" || p === "/studio/") {
    return new Response(PAGE, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
  }
  if (p === "/studio.webmanifest") {
    return json({
      name: "Iqamly Studio", short_name: "Studio", start_url: "/studio", scope: "/studio", display: "standalone",
      background_color: "#eef7f5", theme_color: "#0f766e",
      icons: [{ src: "/assets/icon-192.png", sizes: "192x192", type: "image/png" }, { src: "/assets/icon-512.png", sizes: "512x512", type: "image/png" }],
    });
  }
  if (!p.startsWith("/api/studio/")) return null;
  if (!env.STUDIO_PASSWORD || env.STUDIO_PASSWORD.length < 10 || !env.GITHUB_TOKEN)
    return json({ ok: false, error: "setup" }, 503);
  if (request.method === "POST") {
    const origin = request.headers.get("origin");
    if (!origin || new URL(origin).host !== url.host) return json({ ok: false }, 403);
  }
  const route = p.slice("/api/studio/".length);
  try {
    if (route === "login" && request.method === "POST") return await login(request, env);
    if (!(await loggedIn(request, env))) return json({ ok: false, error: "login" }, 401);
    if (route === "logout") return json({ ok: true }, 200, { "set-cookie": "st=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict" });
    if (route === "jobs" && request.method === "GET") return json({ ok: true, jobs: await jobs(env) });
    if (route === "new" && request.method === "POST") return await newJob(env, await request.json());
    if (route === "upload" && request.method === "POST") return await upload(request, env, url);
    let m;
    if ((m = route.match(/^job\/(\d{1,6})$/)) && request.method === "GET") return json({ ok: true, job: await job(env, m[1]) });
    if ((m = route.match(/^job\/(\d{1,6})\/update$/)) && request.method === "POST") return await update(env, m[1], await request.json());
    if ((m = route.match(/^file\/(\d{1,12})$/)) && request.method === "GET") return await file(request, env, m[1], url);
  } catch (e) {
    return json({ ok: false, error: String(e.message || e).slice(0, 100) }, 502);
  }
  return json({ ok: false }, 404);
}
