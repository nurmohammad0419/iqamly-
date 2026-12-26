// Iqamly Studio: a private page (iqamly.com/studio) for the video bot.
// Start a video edit, watch its progress, play/download the results, change captions, send a voice file.
//
// Needs two Cloudflare secrets (Workers → iqamly-site → Settings → Variables and Secrets):
//   STUDIO_PASSWORD  the password for the page (at least 10 characters)
//   GITHUB_TOKEN     a fine-grained GitHub token for ONLY the iqamly-video-bot repo:
//                    Issues = Read and write, Contents = Read and write
//                    For news publishing the token also needs the iqamly- site repo: Contents = Read and write
// The token never reaches the browser. Optional: BOT_REPO, SITE_REPO (defaults below).

import PAGE from "./studio.html";
import { TAGS, rateText, withTopic } from "./tags.js";
import { latest } from "./rates.js";

const REPO_DEFAULT = "nurmohammad0419/iqamly-video-bot";
const SITE_DEFAULT = "nurmohammad0419/iqamly-";
const SITE_URL = "https://iqamly.com";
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
export async function loggedIn(request, env) {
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
  || i.title.replace(/^(ভিডিও|খবর|রেট):\s*/, "") || `ভিডিও #${i.number}`;
const isNews = (i) => /^খবর:/.test(i.title || "");
const isRate = (i) => /^রেট:/.test(i.title || "");   // daily rate videos (riyal rate + gold), made by the bot's rates.yml
const isNote = (c) => /^📢/.test((c.body || "").trim()); // "published" notes written by Studio itself
const isBot = (c) => c.user && c.user.type === "Bot";
// Shorts the bot makes from a guide (every day) or from a news post (only when asked here)
const autoOf = (i) => /guide-short:/.test(i.body || "") ? "guide" : /news-short:/.test(i.body || "") ? "news" : "";

// what the bot's last message says
function status(issue, comments) {
  const bot = comments.filter(isBot);
  const last = bot[bot.length - 1];
  const lastMine = [...comments].reverse().find((c) => !isBot(c) && !isNote(c));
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
    kind: isNews(i) ? "news" : isRate(i) ? "rate" : "video",
    auto: autoOf(i),
    week: /সাপ্তাহিক/.test(i.title || ""),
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
  const news = isNews(issue);
  const rel = releases
    .filter((r) => r.tag_name.startsWith(`${news ? "news" : "video"}-${n}-`))
    .sort((a, b) => Date.parse(b.created_at) - Date.parse(a.created_at))[0];
  const files = {};
  let captions = "", script = "", yt = null, post = null, postText = "";
  if (rel) {
    for (const a of rel.assets) files[a.name] = { id: a.id, size: a.size };
    const tasks = [];
    if (files["captions.txt"]) tasks.push(assetText(env, files["captions.txt"].id).then((t) => (captions = t)));
    if (files["voice-script.txt"]) tasks.push(assetText(env, files["voice-script.txt"].id).then((t) => (script = t)));
    if (files["post.txt"]) tasks.push(assetText(env, files["post.txt"].id).then((t) => (postText = t)));
    if (files["news.json"]) tasks.push(assetText(env, files["news.json"].id).then((t) => { try { post = JSON.parse(t); } catch {} }));
    if (files["youtube.json"]) tasks.push(assetText(env, files["youtube.json"].id).then((t) => { try { yt = JSON.parse(t); } catch {} }));
    await Promise.all(tasks);
  }
  const fail = [...comments].reverse().find((c) => isBot(c) && c.body.startsWith("❌"));
  const pub = [...comments].reverse().find(isNote);
  const pubUrl = pub && /প্রকাশিত/.test(pub.body) ? (pub.body.match(/https:\/\/iqamly\.com\S+/) || [""])[0] : "";
  return {
    n,
    kind: news ? "news" : isRate(issue) ? "rate" : "video",
    auto: autoOf(issue),
    news: post,
    post: postText.slice(0, 4000),
    noVoice: comments.some((c) => isBot(c) && Date.parse(c.created_at) >= Date.parse(rel ? rel.created_at : 0) - 600000 && /ভয়েস তৈরি হয়নি/.test(c.body)),
    published: pubUrl,
    title: titleOf(issue),
    status: status(issue, comments),
    made: rel ? rel.created_at : null,
    files,
    captions: captions.split("\n").filter((l) => /^\s*\d+\s*\|/.test(l)).join("\n"),
    script: script.split("\n").slice(2).join("\n").trim(),
    rateYt: isRate(issue) ? yt || rateText(postText, titleOf(issue), files) : null,
    youtube: yt && !isRate(issue) && { title: String(yt.title || ""), shorts_title: String(yt.shorts_title || ""), description: String(yt.description || ""), tags: withTopic(titleOf(issue), String(yt.tags || "")) },
    failLink: fail ? (fail.body.match(/https:\/\/github\.com\/\S+/) || [""])[0] : "",
    shorts: news ? await newsShorts(env, n) : [],
  };
}

// the Short jobs already made from news job n
async function newsShorts(env, n) {
  const all = await ghJson(env, "/issues?state=all&per_page=60&sort=created&direction=desc");
  return all.filter((i) => !i.pull_request && new RegExp(`news-short: ${n}(\\D|$)`).test(i.body || "")).map((i) => i.number);
}

// "🎬 এই খবরের Short বানান": only on Nur's command, never by itself (news-short.yml in the bot repo)
async function newsVideo(env, n) {
  const j = await job(env, n);
  if (j.kind !== "news" || !j.news || !j.news.bn) return json({ ok: false, error: "no news" }, 400);
  if (j.shorts.length) {   // made before → make that one again instead of a second job
    await ghJson(env, `/issues/${j.shorts[0]}/comments`, { method: "POST", body: JSON.stringify({ body: "আবার (again)" }) });
    return json({ ok: true, n: j.shorts[0] });
  }
  const t = clean(j.news.bn.title, 100);
  const body = `news-short: ${n}\nmode: short\n` + (j.published ? `link: ${j.published}\n` : "") + "\nIqamly Studio থেকে চাওয়া — খবর #" + n;
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `ভিডিও: ${t} (খবর Short)`, body }) });
  return json({ ok: true, n: i.number });
}

const clean = (s, max) => String(s || "").replace(/[\r\n]+/g, " ").trim().slice(0, max);
const isLink = (s) => /^https:\/\/\S+$/.test(s) || /^gh:[\w.-]+\/[\w.-]+$/.test(s);

async function newJob(env, body) {
  const title = clean(body.title, 120), cut = clean(body.cut, 200);
  // one video, or up to 10 clips (space-separated) that the bot joins in this order
  const video = clean(body.video, 2000).split(/\s+/).filter(isLink).slice(0, 10).join(" ");
  const images = (Array.isArray(body.images) ? body.images : []).map((x) => clean(x, 200)).filter(isLink).slice(0, 40);
  if (!title || (!video && !images.length)) return json({ ok: false, error: "title and video or screenshots needed" }, 400);
  const mode = ["wide", "short", "both"].includes(body.mode) ? body.mode : "both";
  const text = (images.length ? `title: ${title}\nimages: ${images.join(" ")}\n` : `title: ${title}\nvideo: ${video}\ncut: ${cut}\n`) + `mode: ${mode}\n`;
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `ভিডিও: ${title}`, body: text }) });
  return json({ ok: true, n: i.number });
}

const BN_M = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"];
const bnNum = (x) => String(x).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[d]);
// The bank and app rates typed in /studio/rates, handed to the bot inside the issue or comment.
// GitHub's servers can't read iqamly.com itself (Cloudflare's bot protection stops them), so the rates travel with the job.
async function ratesBlock(env) {
  let rows = [];
  try { rows = env.DB ? (await latest(env)).filter((r) => r.currency === "BDT") : []; } catch { rows = []; }
  return "\n\n```iqamly-rates\n" + JSON.stringify(rows) + "\n```";
}

export async function newRateVideo(env) {
  const t = new Date(Date.now() + 3 * 3600e3);   // Riyadh date
  const title = `রেট: ${bnNum(t.getUTCDate())} ${BN_M[t.getUTCMonth()]} ${bnNum(t.getUTCFullYear())}`;
  const open = await ghJson(env, "/issues?state=all&per_page=40&sort=created&direction=desc");
  const today = open.find((i) => !i.pull_request && i.title === title);
  if (today) {
    await ghJson(env, `/issues/${today.number}/comments`, { method: "POST", body: JSON.stringify({ body: "আবার (again)" + (await ratesBlock(env)) }) });
    return json({ ok: true, n: today.number });
  }
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title, body: "আজকের রিয়াল রেট আর স্বর্ণের দামের ভিডিও (Iqamly Studio)" + (await ratesBlock(env)) }) });
  return json({ ok: true, n: i.number });
}

const riyadhDay = () => { const t = new Date(Date.now() + 3 * 3600e3); return `${bnNum(t.getUTCDate())} ${BN_M[t.getUTCMonth()]} ${bnNum(t.getUTCFullYear())}`; };

// Friday: the weekly rate video, one per date (rates.yml makes the weekly kind when the title says সাপ্তাহিক)
export async function newWeekVideo(env) {
  const title = `রেট: সাপ্তাহিক — ${riyadhDay()}`;
  const all = await ghJson(env, "/issues?state=all&per_page=40&sort=created&direction=desc");
  if (all.some((i) => i.title === title)) return;
  await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title, body: "এই সপ্তাহের রিয়াল রেট আর স্বর্ণের দামের ভিডিও (প্রতি শুক্রবার)" }) });
}

// Every day: a Short from the next guide. guide-short.yml picks the guide and puts its real title on this issue.
export async function newGuideShort(env) {
  const all = await ghJson(env, "/issues?state=all&per_page=40&sort=created&direction=desc");
  const today = new Date().toISOString().slice(0, 10);
  if (all.some((i) => /guide-short:/.test(i.body || "") && String(i.created_at).startsWith(today))) return;
  await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: "ভিডিও: আজকের গাইড (গাইড Short)", body: "guide-short: auto\nmode: short" }) });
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
  const note = String(body.note || "").trim().slice(0, 1500);
  if (note) lines.push("আবার (again)", `note: ${note.replace(/\r?\n/g, " ")}`);
  if (body.fresh) lines.push("আবার নতুন (again)");
  else if (!lines.length) lines.push("আবার (again)");
  let extra = "";
  try { if (isRate(await ghJson(env, `/issues/${n}`))) extra = await ratesBlock(env); } catch { extra = ""; }
  await ghJson(env, `/issues/${n}/comments`, { method: "POST", body: JSON.stringify({ body: lines.join("\n") + extra }) });
  return json({ ok: true });
}

// a file the browser can play or save. GitHub gives a short-lived link with a generic type that
// iPhone will not play, so the bytes pass through here with the right type (and seeking still works).
const TYPES = { mp4: "video/mp4", jpg: "image/jpeg", png: "image/png", webp: "image/webp", srt: "text/plain; charset=utf-8", zip: "application/zip", txt: "text/plain; charset=utf-8", json: "application/json" };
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

// A public link to ONE finished bot video, so a posting service (Uplika) can fetch it:
//   /api/studio/v/<asset id>-<first 16+ hex of the file's sha256>.mp4
// No login. The link only works with the file's own checksum, which only someone who can read the
// private bot repo knows, so other videos cannot be guessed. Only .mp4 files of the bot repo's releases.
async function publicVideo(request, env, id, sha) {
  const meta = await gh(env, `/releases/assets/${id}`);
  if (!meta.ok) return new Response("Not found", { status: 404 });
  const a = await meta.json();
  if (!/\.mp4$/i.test(a.name || "") || !String(a.digest || "").startsWith("sha256:" + sha)) return new Response("Not found", { status: 404 });
  const r = await gh(env, `/releases/assets/${id}`, { headers: { accept: "application/octet-stream" }, redirect: "manual" });
  const loc = r.headers.get("location");
  if (!loc) return new Response("Not found", { status: 404 });
  const range = request.headers.get("range");
  const s = await fetch(loc, { headers: range ? { range } : {} });
  const h = new Headers({ "content-type": "video/mp4", "accept-ranges": "bytes", "cache-control": "public, max-age=3600", "x-robots-tag": "noindex" });
  for (const k of ["content-length", "content-range"]) if (s.headers.get(k)) h.set(k, s.headers.get(k));
  h.set("content-disposition", `inline; filename="${String(a.name).replace(/[^\w.-]/g, "")}"`);
  return new Response(request.method === "HEAD" ? null : s.body, { status: s.status, headers: h });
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

// ---------- news ----------
async function newNews(env, body) {
  const url = clean(body.url, 500), note = String(body.note || "").trim().slice(0, 4000);
  const images = (Array.isArray(body.images) ? body.images : []).map((x) => clean(x, 200)).filter((x) => /^gh:[\w.-]+\/[\w.-]+$/.test(x)).slice(0, 6);
  if (url && !/^https:\/\/\S+$/.test(url)) return json({ ok: false, error: "bad link" }, 400);
  if (!url && !images.length && note.length < 80) return json({ ok: false, error: "need source" }, 400);
  let label = "ছবি থেকে";
  if (url) { try { label = new URL(url).hostname.replace(/^www\./, ""); } catch {} }
  const text = [`title: ${label}`, url && `url: ${url}`, images.length && `news_images: ${images.join(" ")}`,
    `show_image: ${body.show_image === false ? "no" : "yes"}`, note && `note: ${note.replace(/\r?\n/g, " ")}`].filter(Boolean).join("\n");
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `খবর: ${label}`, body: text }) });
  return json({ ok: true, n: i.number });
}

const site = (env, path) => `https://api.github.com/repos/${env.SITE_REPO || SITE_DEFAULT}${path}`;
async function assetBytes(env, id) {
  const r = await gh(env, `/releases/assets/${id}`, { headers: { accept: "application/octet-stream" }, redirect: "manual" });
  const loc = r.headers.get("location");
  const r2 = loc ? await fetch(loc) : r;
  if (!r2.ok) throw new Error("asset");
  return new Uint8Array(await r2.arrayBuffer());
}
function b64(bytes) {
  let s = "";
  for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  return btoa(s);
}
// one commit to the site repo: files = [{path, text}|{path, bytes}|{path, remove:true}]
async function commitSite(env, files, message) {
  try { await commitSite1(env, files, message); }
  catch (e) { throw new Error(/GitHub (403|404)/.test(e.message) ? "token-site" : e.message); }
}
async function commitSite1(env, files, message) {
  const ref = await gh(env, site(env, "/git/ref/heads/main"));
  if (ref.status === 403 || ref.status === 404) throw new Error("token-site");
  if (!ref.ok) throw new Error(`GitHub ${ref.status}`);
  const head = (await ref.json()).object.sha;
  const base = await ghJson(env, site(env, `/git/commits/${head}`));
  const tree = [];
  for (const f of files) {
    if (f.remove) { tree.push({ path: f.path, mode: "100644", type: "blob", sha: null }); continue; }
    const blob = await ghJson(env, site(env, "/git/blobs"), { method: "POST",
      body: JSON.stringify(f.bytes ? { content: b64(f.bytes), encoding: "base64" } : { content: f.text, encoding: "utf-8" }) });
    tree.push({ path: f.path, mode: "100644", type: "blob", sha: blob.sha });
  }
  const t = await ghJson(env, site(env, "/git/trees"), { method: "POST", body: JSON.stringify({ base_tree: base.tree.sha, tree }) });
  const c = await ghJson(env, site(env, "/git/commits"), { method: "POST", body: JSON.stringify({ message, tree: t.sha, parents: [head] }) });
  const up = await gh(env, site(env, "/git/refs/heads/main"), { method: "PATCH", body: JSON.stringify({ sha: c.sha }) });
  if (up.status === 403 || up.status === 404) throw new Error("token-site");
  if (!up.ok) throw new Error(`GitHub ${up.status}`);
}

async function publish(env, n) {
  const j = await job(env, n);
  if (j.kind !== "news" || !j.news) return json({ ok: false, error: "no news" }, 400);
  const p = j.news;
  let slug = String(p.slug || "").replace(/[^a-z0-9-]/g, "").slice(0, 60) || `news-${n}`;
  // a different news post already uses this address → add the job number
  const ex = await gh(env, site(env, `/contents/src/news/bn/${slug}.json?ref=main`));
  if (ex.ok) {
    let old = {};
    try { const b = Uint8Array.from(atob((await ex.json()).content.replace(/\s/g, "")), (c) => c.charCodeAt(0)); old = JSON.parse(new TextDecoder().decode(b)); } catch {}
    if (String(old.issue) !== String(n)) slug = `${slug}-${n}`;
  } else if (ex.status === 403) throw new Error("token-site");
  const files = [];
  const img = j.files["image.webp"], og = j.files["og.jpg"];
  if (img) files.push({ path: `static/news/${slug}.webp`, bytes: await assetBytes(env, img.id) });
  if (og) files.push({ path: `static/news/${slug}-og.jpg`, bytes: await assetBytes(env, og.id) });
  for (const lang of ["bn", "en"]) {
    const L = p[lang];
    if (!L) continue;
    const out = { slug, date: L.date || p.date, title: L.title, summary: L.summary, blocks: L.blocks, sources: L.sources || [], issue: Number(n) };
    if (img) { out.image = `/news/${slug}.webp`; out.og = og ? `/news/${slug}-og.jpg` : out.image; }
    files.push({ path: `src/news/${lang}/${slug}.json`, text: JSON.stringify(out, null, 2) + "\n" });
  }
  await commitSite(env, files, `News: ${p.en ? p.en.title : slug} (from Iqamly Studio #${n})`);
  const link = `${SITE_URL}/bn/news/${slug}/`;
  await ghJson(env, `/issues/${n}/comments`, { method: "POST", body: JSON.stringify({ body: `📢 প্রকাশিত: ${link}\nslug: ${slug}` }) });
  return json({ ok: true, url: link });
}

async function unpublish(env, n) {
  const comments = await ghJson(env, `/issues/${n}/comments?per_page=100`);
  const pub = [...comments].reverse().find(isNote);
  const slug = pub && /প্রকাশিত/.test(pub.body) ? ((pub.body.match(/^slug:\s*([a-z0-9-]+)/m) || [])[1]) : "";
  if (!slug) return json({ ok: false, error: "not published" }, 400);
  const files = ["bn", "en"].map((l) => ({ path: `src/news/${l}/${slug}.json`, remove: true }));
  const tree = await ghJson(env, site(env, "/git/trees/main?recursive=1"));
  for (const f of [`static/news/${slug}.webp`, `static/news/${slug}-og.jpg`])
    if (tree.tree.some((t) => t.path === f)) files.push({ path: f, remove: true });
  await commitSite(env, files, `News: remove ${slug} (from Iqamly Studio #${n})`);
  await ghJson(env, `/issues/${n}/comments`, { method: "POST", body: JSON.stringify({ body: `📢 সরানো হয়েছে: ${slug}` }) });
  return json({ ok: true });
}

// ---------- router ----------
export async function handleStudio(request, env, url) {
  const p = url.pathname;
  if (p === "/studio" || p === "/studio/") {
    return new Response(PAGE.replace("[/*TAGS*/]", () => JSON.stringify(TAGS)), { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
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
    let v;
    if ((v = route.match(/^v\/(\d{1,12})-([0-9a-f]{16,64})\.mp4$/)) && (request.method === "GET" || request.method === "HEAD"))
      return await publicVideo(request, env, v[1], v[2]);
    if (route === "login" && request.method === "POST") return await login(request, env);
    if (!(await loggedIn(request, env))) return json({ ok: false, error: "login" }, 401);
    if (route === "logout") return json({ ok: true }, 200, { "set-cookie": "st=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict" });
    if (route === "jobs" && request.method === "GET") return json({ ok: true, jobs: await jobs(env) });
    if (route === "new" && request.method === "POST") return await newJob(env, await request.json());
    if (route === "upload" && request.method === "POST") return await upload(request, env, url);
    if (route === "news/new" && request.method === "POST") return await newNews(env, await request.json());
    if (route === "rates-video/new" && request.method === "POST") return await newRateVideo(env);
    let m;
    if ((m = route.match(/^job\/(\d{1,6})$/)) && request.method === "GET") return json({ ok: true, job: await job(env, m[1]) });
    if ((m = route.match(/^job\/(\d{1,6})\/update$/)) && request.method === "POST") return await update(env, m[1], await request.json());
    if ((m = route.match(/^job\/(\d{1,6})\/publish$/)) && request.method === "POST") return await publish(env, m[1]);
    if ((m = route.match(/^job\/(\d{1,6})\/unpublish$/)) && request.method === "POST") return await unpublish(env, m[1]);
    if ((m = route.match(/^job\/(\d{1,6})\/news-video$/)) && request.method === "POST") return await newsVideo(env, m[1]);
    if ((m = route.match(/^file\/(\d{1,12})$/)) && request.method === "GET") return await file(request, env, m[1], url);
  } catch (e) {
    return json({ ok: false, error: String(e.message || e).slice(0, 100) }, 502);
  }
  return json({ ok: false }, 404);
}
