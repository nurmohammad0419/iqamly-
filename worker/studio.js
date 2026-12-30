// Iqamly Studio: a private page (iqamly.com/studio) for the video bot.
// Start a video edit, watch its progress, play/download the results, change captions, send a voice file.
//
// Needs two Cloudflare secrets (Workers → iqamly-site → Settings → Variables and Secrets):
//   STUDIO_PASSWORD  the password for the page (at least 10 characters)
//   GITHUB_TOKEN     a fine-grained GitHub token for ONLY the iqamly-video-bot repo:
//                    Issues = Read and write, Contents = Read and write
//                    For news publishing the token also needs the iqamly- site repo: Contents = Read and write
// The token never reaches the browser. Optional: BOT_REPO, SITE_REPO (defaults below).

import HIUR_GUIDES from "./guides-hiur.gen.json";   // the guides translated to Hindi (and Urdu), also written by build.py
import GUIDES from "./guides.gen.json";   // Studio's guide Short list, written by build.py (same order as the bot picks)
import PAGE from "./studio.html";
// the page's version: a Studio left open on the phone sees a newer one in the job list's answer and loads itself again
const PAGE_V = [...PAGE].reduce((h, c) => (h * 31 + c.codePointAt(0)) >>> 0, 7).toString(36);
import { TAGS, rateText, withTopic } from "./tags.js";
import { latest } from "./rates.js";
import * as queue from "./queue.js";
import * as poster from "./poster.js";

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
// a guide Short's guide, and its name (a new job's own title was only "গাইড Short (তৈরি হচ্ছে)" until Dec 30 2026)
const guideOf = (i) => ((i.body || "").match(/^guide-short: ([a-z0-9-]+)/m) || [])[1] || "";
const guideName = (slug) => (GUIDES.find((g) => g.slug === slug) || {}).title || "";
const titleOf = (i) => (/গাইড Short \(তৈরি হচ্ছে\)/.test(i.title || "") && guideName(guideOf(i)) && `${guideName(guideOf(i))} (গাইড Short)`) || ((i.body || "").match(/^[ \t]*(?:title|টাইটেল|শিরোনাম)[ \t]*[:：][ \t]*(\S.*)$/im) || [])[1]?.trim()
  || i.title.replace(/^(ভিডিও|খবর|রেট):\s*/, "") || `ভিডিও #${i.number}`;
const isNews = (i) => /^খবর:/.test(i.title || "");
const isRate = (i) => /^রেট:/.test(i.title || "");   // rate videos (riyal rate + gold, or weekly), made by the bot's rates.yml
const isNote = (c) => /^📢/.test((c.body || "").trim()); // "published" notes written by Studio itself
const isBot = (c) => c.user && c.user.type === "Bot";
// Shorts the bot makes from a guide (every day) or from a news post (only when asked here)
// "hiurfull" = the full video in Hindi-Urdu (body "lang: hiur", and "from: 33" when it is made from job 33)
const isFullHiur = (i) => /^lang: hiur\b/m.test(i.body || "");
const autoOf = (i) => isFullHiur(i) ? "hiurfull" : /guide-short:/.test(i.body || "") ? "guide" : /guide-hiur:/.test(i.body || "") ? "hiur" : /news-short:/.test(i.body || "") ? "news" : "";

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
    title: titleOf(i) + (isFullHiur(i) ? " (হিন্দি-উর্দু)" : ""),
    created: i.created_at,
    status: status(i, byIssue[i.number] || []),
    kind: isNews(i) ? "news" : isRate(i) ? "rate" : "video",
    auto: autoOf(i),
    week: /সাপ্তাহিক/.test(i.title || ""),
    hiur: /হিন্দি/.test(i.title || ""),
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
    .sort((a, b) => Date.parse(b.published_at || b.created_at) - Date.parse(a.published_at || a.created_at))[0];   // created_at is the bot commit's date, the same for every video since
  const relAt = rel ? rel.published_at || rel.created_at : null;
  const files = {};
  let captions = "", script = "", yt = null, post = null, postText = "";
  if (rel) {
    for (const a of rel.assets) files[a.name] = { id: a.id, size: a.size, sha: String(a.digest || "").slice(7, 23), at: a.created_at };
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
    canHiur: !!guideOf(issue) && HIUR_GUIDES.some((g) => g.slug === guideOf(issue)),
    news: post,
    post: postText.slice(0, 4000),
    noVoice: comments.some((c) => isBot(c) && Date.parse(c.created_at) >= Date.parse(relAt || 0) - 600000 && /ভয়েস তৈরি হয়নি/.test(c.body)),
    published: pubUrl,
    title: titleOf(issue) + (isFullHiur(issue) ? " (হিন্দি-উর্দু)" : ""),
    why: (/❌ কারণ: ([^\n]+)/.exec(fail?.body || "") || [])[1] || "",
    unused: (/⚠️ ব্যবহার হয়নি: (.+)/.exec([...comments].reverse().find((c) => isBot(c) && c.body.startsWith("✅"))?.body || "") || [])[1] || "",
    status: status(issue, comments),
    made: relAt,
    files,
    captions: captions.split("\n").filter((l) => /^\s*\d+\s*\|/.test(l)).join("\n"),
    script: script.split("\n").slice(2).join("\n").trim(),
    rateYt: isRate(issue) || /^hiur/.test(autoOf(issue)) ? yt || rateText(postText, titleOf(issue), files) : null,
    youtube: yt && !isRate(issue) && !/^hiur/.test(autoOf(issue)) && { title: String(yt.title || ""), shorts_title: String(yt.shorts_title || ""), description: String(yt.description || ""), tags: withTopic(titleOf(issue), String(yt.tags || "")) },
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
  // one video, or up to 40 recordings and screenshots (space-separated) that the bot joins in this order (recbot/join.py)
  const video = clean(body.video, 6000).split(/\s+/).filter(isLink).slice(0, 40).join(" ");
  const images = (Array.isArray(body.images) ? body.images : []).map((x) => clean(x, 200)).filter(isLink).slice(0, 40);
  if (!title || (!video && !images.length)) return json({ ok: false, error: "title and video or screenshots needed" }, 400);
  const mode = ["wide", "short", "both"].includes(body.mode) ? body.mode : "wide";   // Dec 27 2026: only the full (vertical) video by default
  const text = (images.length ? `title: ${title}\nimages: ${images.join(" ")}\n` : `title: ${title}\nvideo: ${video}\ncut: ${cut}\n`) + `mode: ${mode}\n`
    + (body.lang === "hiur" || body.lang === "both" ? `lang: ${body.lang}\n` : "");   // no line: Bangla only
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `ভিডিও: ${title}${body.lang === "hiur" ? " (হিন্দি-উর্দু)" : ""}`, body: text }) });
  return json({ ok: true, n: i.number });
}
// The Hindi-Urdu version of a finished Bangla video: same pictures, steps and cuts, so only the Hindi voice is made.
// Asked again (the Bangla one was changed), the same Hindi-Urdu job is made anew from it.
const fromOf = (i) => isFullHiur(i) ? ((i.body || "").match(/^from: (\d+)/m) || [])[1] : "";
async function hiurJobOf(env, n) {
  return (await ghJson(env, "/issues?state=all&per_page=100&sort=created&direction=desc")).find((i) => !i.pull_request && fromOf(i) === String(n));
}
async function newFullHiur(env, n) {
  const src = await ghJson(env, `/issues/${n}`);
  if (guideOf(src)) return await newGuideHiur(env, guideOf(src));   // a guide Short: the Hindi-Urdu Short of the same guide
  if (isNews(src) || isRate(src) || autoOf(src)) return json({ ok: false, error: "এটা থেকে হিন্দি-উর্দু হয় না" }, 400);
  const old = await hiurJobOf(env, n);
  if (old) {
    await ghJson(env, `/issues/${old.number}/comments`, { method: "POST", body: JSON.stringify({ body: "আবার নতুন (again)" }) });
    return json({ ok: true, n: old.number });
  }
  const keep = String(src.body || "").split("\n").filter((l) => /^\s*(title|video|images|cut|টাইটেল|শিরোনাম|ভিডিও|ছবি|কাটুন|বাদ)\s*[:：]/i.test(l)).map((l) => l.trim());
  if (!keep.some((l) => /^(title|টাইটেল|শিরোনাম)/i.test(l))) keep.unshift(`title: ${titleOf(src)}`);
  if (!keep.some((l) => /^(video|images|ভিডিও|ছবি)\s*[:：]\s*\S/i.test(l))) return json({ ok: false, error: "এই ভিডিওর ছবি বা রেকর্ডিং পাওয়া যায়নি" }, 400);
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `ভিডিও: ${titleOf(src)} (হিন্দি-উর্দু)`, body: `${keep.join("\n")}\nmode: wide\nlang: hiur\nfrom: ${n}\n` }) });
  return json({ ok: true, n: i.number });
}

const BN_M = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"];
const bnNum = (x) => String(x).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[d]);
// The bank and app rates typed in /studio/rates, handed to the bot inside the issue or comment.
// GitHub's servers can't read iqamly.com itself (Cloudflare's bot protection stops them), so the rates travel with the job.
async function ratesBlock(env) {
  let rows = [];
  try { rows = env.DB ? await latest(env) : []; } catch { rows = []; }
  return "\n\n```iqamly-rates\n" + JSON.stringify(rows) + "\n```";
}

async function newRateVideo(env) {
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

// The weekly rate video, from Studio's button; one job per date (rates.yml makes the weekly kind when the title says সাপ্তাহিক)
async function newWeekVideo(env, hiur) {
  const title = `রেট: সাপ্তাহিক ${hiur ? "হিন্দি-উর্দু " : ""}— ${riyadhDay()}`;
  const all = await ghJson(env, "/issues?state=all&per_page=40&sort=created&direction=desc");
  const same = all.find((i) => !i.pull_request && i.title === title);
  if (same) {
    await ghJson(env, `/issues/${same.number}/comments`, { method: "POST", body: JSON.stringify({ body: "আবার (again)" }) });
    return json({ ok: true, n: same.number });
  }
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title, body: "গত ৭ দিনের রিয়াল রেট আর স্বর্ণের দামের ভিডিও (Iqamly Studio)" }) });
  return json({ ok: true, n: i.number });
}

// The Hindi-Urdu riyal rate (India, Pakistan, Nepal) and gold videos, Dec 29 2026; one job per date (rates.yml knows it by হিন্দি in the title).
// They go only to the Hindi-Urdu channel and Page (HIUR_CFG), by hand; videosOf() leaves them out, so Auto never posts them.
// The daily and the weekly button: the Bangla job and the Hindi-Urdu job. When only one of them exists today, only the missing one is
// made (its voice requests are few a day); when both exist, both are made again. One failing leaves the other running.
const newRateBoth = (env) => bothLanguages(env, `রেট: ${riyadhDay()}`, newRateVideo, `রেট: হিন্দি-উর্দু — ${riyadhDay()}`, newHiurVideo);
const newWeekBoth = (env) => bothLanguages(env, `রেট: সাপ্তাহিক — ${riyadhDay()}`, newWeekVideo, `রেট: সাপ্তাহিক হিন্দি-উর্দু — ${riyadhDay()}`, (e) => newWeekVideo(e, true));
async function bothLanguages(env, bnTitle, makeBn, hiTitle, makeHi) {
  const all = await ghJson(env, "/issues?state=all&per_page=40&sort=created&direction=desc");
  const has = (title) => all.some((i) => !i.pull_request && i.title === title), bn = has(bnTitle), hi = has(hiTitle);
  const todo = [["বাংলা", makeBn, bn], ["হিন্দি-উর্দু", makeHi, hi]].filter(([, , made]) => !made || bn === hi);
  let n = 0, made = 0, failed = "";
  for (const [name, make] of todo) {
    try { const d = await (await make(env)).json(); n = n || d.n; made++; }
    catch (e) { console.log("rate video", name, String(e)); failed = name; }
  }
  if (!made) throw new Error("rate videos not started");
  return json({ ok: true, n, made, failed });
}
async function newHiurVideo(env) {
  const title = `রেট: হিন্দি-উর্দু — ${riyadhDay()}`;
  const all = await ghJson(env, "/issues?state=all&per_page=40&sort=created&direction=desc");
  const same = all.find((i) => !i.pull_request && i.title === title);
  if (same) {
    await ghJson(env, `/issues/${same.number}/comments`, { method: "POST", body: JSON.stringify({ body: "আবার (again)" + (await ratesBlock(env)) }) });
    return json({ ok: true, n: same.number });
  }
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title, body: "আজকের রিয়াল রেট আর স্বর্ণের দামের হিন্দি-উর্দু ভিডিও (Iqamly Studio)" + (await ratesBlock(env)) }) });
  return json({ ok: true, n: i.number });
}

// "🎬 এই গাইডের Short বানান": a Short from one guide, only on Nur's command (Dec 27 2026: no more daily Short by itself).
// guide-short.yml in the bot repo makes it and puts the guide's real title on this issue. slug "" = the next guide.
async function guideShortsDone(env) {
  const all = await ghJson(env, "/issues?state=all&per_page=100&sort=created&direction=desc");
  const done = new Set(), hiur = new Set();
  for (const i of all) for (const m of String(i.body || "").matchAll(/guide-short: ([a-z0-9-]+)/g)) done.add(m[1]);
  for (const i of all) for (const m of String(i.body || "").matchAll(/guide-hiur: ([a-z0-9-]+)/g)) hiur.add(m[1]);
  return { all, done, hiur };
}
async function guideList(env) {
  const { done, hiur } = await guideShortsDone(env), guides = GUIDES;
  return json({ ok: true, hiur: HIUR_GUIDES.map((g) => ({ ...g, made: hiur.has(g.slug) })), guides: guides.filter((g) => !done.has(g.slug)), made: guides.length - guides.filter((g) => !done.has(g.slug)).length });
}
// The Hindi-Urdu Short of a guide (guide-hiur.yml in the bot repo): from its own list, or together with the Bangla one
async function newGuideHiur(env, slug) {
  const g = HIUR_GUIDES.find((x) => x.slug === slug);
  if (!g) return json({ ok: false, error: "এই গাইডের হিন্দি লেখা এখনো নেই" }, 400);
  const { all } = await guideShortsDone(env);
  const same = all.find((i) => !i.pull_request && new RegExp(`guide-hiur: ${slug}(?![a-z0-9-])`).test(i.body || ""));
  if (same) {
    await ghJson(env, `/issues/${same.number}/comments`, { method: "POST", body: JSON.stringify({ body: "আবার (again)" }) });
    return json({ ok: true, n: same.number });
  }
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `ভিডিও: ${g.title} (হিন্দি-উর্দু Short)`, body: `guide-hiur: ${slug}\n\nIqamly Studio থেকে চাওয়া` }) });
  return json({ ok: true, n: i.number });
}
async function newGuideShort(env, body) {
  const slug = /^[a-z0-9-]{2,80}$/.test(String(body.slug || "")) ? body.slug : "auto";
  const { all } = await guideShortsDone(env);
  const busy = all.find((i) => i.state === "open" && /guide-short:/.test(i.body || "") && Date.now() - Date.parse(i.created_at) < 20 * 60000 && !(i.comments > 1));
  if (busy) return json({ ok: false, error: "একটা গাইড Short এখন তৈরি হচ্ছে, শেষ হলে আবার চাপুন।", n: busy.number }, 409);
  const i = await ghJson(env, "/issues", { method: "POST", body: JSON.stringify({ title: `ভিডিও: ${guideName(slug) ? `${guideName(slug)} (গাইড Short)` : "গাইড Short (তৈরি হচ্ছে)"}`, body: `guide-short: ${slug}\nmode: short\n\nIqamly Studio থেকে চাওয়া` }) });
  const both = body.hiur && slug !== "auto" ? await newGuideHiur(env, slug).then((r) => r.ok).catch(() => false) : null;   // null: not asked
  return json({ ok: true, n: i.number, hiur: both });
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
// private bot repo knows, so other videos cannot be guessed. Only the .mp4 videos and .jpg/.png covers of the bot repo's releases.
async function publicVideo(request, env, id, sha, want = "mp4") {
  const meta = await gh(env, `/releases/assets/${id}`);
  if (!meta.ok) return new Response("Not found", { status: 404 });
  const a = await meta.json();
  const ext = (String(a.name || "").match(/\.(mp4|jpg|png)$/i) || [])[1];
  if (!ext || ext.toLowerCase() !== want || !String(a.digest || "").startsWith("sha256:" + sha)) return new Response("Not found", { status: 404 });
  const r = await gh(env, `/releases/assets/${id}`, { headers: { accept: "application/octet-stream" }, redirect: "manual" });
  const loc = r.headers.get("location");
  if (!loc) return new Response("Not found", { status: 404 });
  const range = request.headers.get("range");
  const s = await fetch(loc, { headers: range ? { range } : {} });
  const h = new Headers({ "content-type": TYPES[want], "accept-ranges": "bytes", "cache-control": "public, max-age=3600", "x-robots-tag": "noindex" });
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

// ---------- 📤 posting to YouTube, Facebook and TikTok (poster.js) ----------
// block: search suggestions with these words are for other countries' viewers, not Iqamly's (Bangladeshis in Saudi Arabia)
const POST_CFG = { brand: "Iqamly", hl: "bn", gl: "SA", publicBase: `${SITE_URL}/api/studio`, fbPage: "Iqamly", fbNot: "hindi",
  ytName: "Iqamly — Saudi e-services guide", ytNot: "UC6vnNB3BZNbHYXNl2QGK4Ig",
  callback: (provider) => `${SITE_URL}/api/studio/oauth/${provider}/callback`,
  block: ["india", "indian", "pakistan", "pakistani", "rupee", "rupees", "inr", "pkr", "nepal", "philippines", "ka", "kaise", "tarika"] };
// The Hindi-Urdu channel and Page (opened Dec 29 2026) are a second, separate set: their own sign-ins and posted list
// (posting-hiur.json), only for videos whose key starts with "hiur", only by hand (Auto never sees them), never through Uplika
// (Uplika's accounts are the Bangla ones). The channel is checked by its id, the Page by its name, so neither set can post to the other.
const HIUR_CFG = { ...POST_CFG, tag: "_hiur", hl: "hi", fbPage: "Iqamly Hindi Urdu", fbNot: "", ytName: "iqamly Hindi & Urdu", ytId: "UC6vnNB3BZNbHYXNl2QGK4Ig", ytNot: "",
  block: ["bangladesh", "bangla", "taka", "bdt", "philippines", "peso"] };
const isHiur = (key) => /^hiur/.test(String(key || ""));
const setOf = (env, hiur) => hiur
  ? { env: Object.create(env, { UPLIKA_KEY: { value: "" } }), cfg: HIUR_CFG, g: (path, opts) => gh(env, path.replace("/contents/posting.json", "/contents/posting-hiur.json"), opts) }
  : { env, cfg: POST_CFG, g: ghp(env) };
// what Auto may post, and whether it is on at first (edited recordings often get a voice or new captions afterwards)
export const KINDS = { remit: true, gold: true, week: true, guide: true, newsShort: true, video: false };
const ghp = (env) => (path, opts) => gh(env, path, opts);
const asList = (t) => (Array.isArray(t) ? t : String(t || "").split(",")).map((x) => String(x).trim()).filter(Boolean);
const fileOf = (f, name) => f && f.sha && { id: f.id, size: f.size, sha: f.sha, name, at: f.at };

// The bot's long video (iqamly-wide.mp4) is vertical 1080x1920 since Dec 26 2026 (first one 09:40 UTC); older ones are 16:9.
const TALL_SINCE = "2026-12-26T09:30:00Z";
const isTall = (at) => String(at || "") >= TALL_SINCE;
// the videos of one job that can be posted, with their title, description and tags from the bot
export function videosOf(j) {
  const f = j.files || {}, out = [];
  if (j.kind === "rate") {
    for (const [key, label] of [["remit", "💸 রিয়াল রেট"], ["gold", "🪙 স্বর্ণের দাম"], ["week", "📈 সাপ্তাহিক রেট"]]) {
      const v = fileOf(f[`rate-${key}.mp4`], `rate-${key}.mp4`), m = (j.rateYt || {})[key];
      if (v && m) out.push({ key, label, kind: key, asset: v, wide: false,
        meta: { title: m.title, description: m.description, tags: asList(m.tags) } });
    }
    return out;
  }
  if (j.kind !== "video" || !j.youtube) return out;
  const kind = j.auto === "guide" ? "guide" : j.auto === "news" ? "newsShort" : "video";
  const y = j.youtube, v = fileOf(f["iqamly-vertical.mp4"], "iqamly-vertical.mp4"), w = fileOf(f["iqamly-wide.mp4"], "iqamly-wide.mp4");
  if (v) out.push({ key: "short", label: "📱 Short", kind, asset: v, wide: false,
    meta: { title: y.shorts_title || y.title, description: y.description, tags: asList(y.tags) } });
  const tall = w && isTall(w.at);
  if (w) out.push({ key: "wide", label: tall ? "📺 পুরো ভিডিও (খাড়া)" : "🖥️ YouTube ভিডিও", kind, asset: w, wide: !tall, long: true, thumb: fileOf(f["thumbnail.png"], "thumbnail.png"),
    meta: { title: y.title, description: y.description, tags: asList(y.tags) } });
  return out;
}

// the Hindi-Urdu videos of a job: kept out of videosOf(), which is what Auto posts from
function hiurOf(j) {
  if (j.kind !== "rate" && !/^hiur/.test(j.auto)) return [];
  return [["hiurfull", "🌏 হিন্দি-উর্দু পুরো ভিডিও"], ["hiurguide", "🌏 হিন্দি-উর্দু গাইড Short"], ["hiur", "🌏 হিন্দি-উর্দু রিয়াল রেট"], ["hiurgold", "🌏 হিন্দি-উর্দু স্বর্ণের দাম"], ["hiurweek", "🌏 হিন্দি-উর্দু সাপ্তাহিক রেট"]].flatMap(([key, label]) => {
    const v = fileOf((j.files || {})[`rate-${key}.mp4`], `rate-${key}.mp4`), m = (j.rateYt || {})[key];
    return v && m ? [{ key, label, kind: key, asset: v, wide: false, long: key === "hiurfull", meta: { title: m.title, description: m.description, tags: asList(m.tags) } }] : [];
  });
}

async function postingGet(env) {
  const { state } = await poster.loadState(ghp(env));
  const ch = await poster.channels(env, state).catch((e) => ({ ok: false, error: e.message, list: [] }));
  const direct = poster.direct.status(env, state, POST_CFG);
  if (direct.facebook.connected && await poster.direct.fbLost(env, state)) direct.facebook.lost = true;   // the 📤 tab then asks to connect again
  const H = setOf(env, true), hs = (await poster.loadState(H.g)).state, hiur = poster.direct.status(H.env, hs, H.cfg);
  if (hiur.facebook.connected && await poster.direct.fbLost(env, hs)) hiur.facebook.lost = true;
  const recent = Object.entries({ ...state.posted, ...hs.posted }).sort((a, b) => String(b[1].at).localeCompare(String(a[1].at))).slice(0, 15).map(([k, r]) => ({ k, ...r }));
  return json({ ok: true, mode: state.mode, channels: state.channels, tiktokPrivacy: state.tiktokPrivacy, wide: !!state.wide,
    kinds: { ...KINDS, ...state.kinds }, autoSince: state.autoSince, accounts: ch.list, keyMissing: !env.UPLIKA_KEY, channelError: ch.ok ? "" : ch.error, recent,
    direct, hiur, callbacks: { google: POST_CFG.callback("google"), facebook: POST_CFG.callback("facebook") } });
}
async function postingSave(env, body) {
  const g = ghp(env);
  for (let i = 0; i < 3; i++) {
    const { state, sha } = await poster.loadState(g);
    const mode = body.mode === "auto" ? "auto" : "manual";
    if (mode === "auto" && state.mode !== "auto") state.autoSince = new Date().toISOString();   // only videos made from now on
    if (mode === "manual") state.autoSince = null;
    state.mode = mode;
    for (const k of ["youtube", "facebook", "tiktok"]) if (body.channels && k in body.channels) state.channels[k] = !!body.channels[k];
    if (["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR", "SELF_ONLY"].includes(body.tiktokPrivacy)) state.tiktokPrivacy = body.tiktokPrivacy;
    if ("wide" in body) state.wide = !!body.wide;
    if (body.kinds) for (const k of Object.keys(KINDS)) if (k in body.kinds) state.kinds[k] = !!body.kinds[k];
    try { await poster.saveState(g, state, sha, `Studio: posting ${mode}`); return json({ ok: true, mode, autoSince: state.autoSince }); }
    catch (e) { if (e.message !== "busy") throw e; }
  }
  return json({ ok: false, error: "busy" }, 409);
}
async function pickVideo(env, n, key) {
  const j = await job(env, n), v = [...videosOf(j), ...hiurOf(j)].find((x) => x.key === key);
  if (!v) throw new Error("no video");
  return v;
}
const editsOf = (b) => ({
  title: b.title == null ? null : String(b.title).slice(0, 100), description: b.description == null ? null : String(b.description).slice(0, 5000),
  tags: Array.isArray(b.tags) ? b.tags.map((t) => String(t).slice(0, 100)).slice(0, 60) : null,
  channels: b.channels && typeof b.channels === "object" ? Object.fromEntries(["youtube", "facebook", "tiktok"].filter((k) => k in b.channels).map((k) => [k, !!b.channels[k]])) : null,
});
async function postPreview(env, n, body) {
  const v = await pickVideo(env, n, String(body.key || ""));
  const s = setOf(env, isHiur(v.key)), { state } = await poster.loadState(s.g);
  const p = await poster.preview(s.env, s.cfg, state, v, editsOf(body));
  return json({ ok: true, preview: { ...p, body: undefined }, posted: state.posted[`${n}:${v.key}`] || null });
}
const FAIL_NAMES = { youtube: "YouTube", facebook: "Facebook", tiktok: "TikTok" };
const failText = (rec) => (rec.targets || []).filter((t) => t.s === "failed").map((t) => `${FAIL_NAMES[t.p] || t.p}: ${t.err || "যায়নি"}`).join(" · ");
// one video of the 📤 list, already claimed from the queue: sends it and writes down how it went
async function postQueued(env, it, say) {
  try {
    const v = await pickVideo(env, it.job, it.key), s = setOf(env, isHiur(v.key));
    const rec = await poster.send(s.env, s.cfg, s.g, `${it.job}:${v.key}`, v, { channels: it.channels }, "manual", say);
    await queue.finish(env, it.id, failText(rec));
    return rec;
  } catch (e) { await queue.finish(env, it.id, String(e.message || e)).catch(() => {}); throw e; }
}
// the 5-minute timer: one waiting video a run (a post takes ~35 of the 50 requests a free Worker run may make)
export async function postWaiting(env) {
  if (!env.DB) return "";
  const it = await queue.next(env);
  if (!it) return "";
  await postQueued(env, it, () => {});
  return `${it.job}:${it.key}`;
}
async function postNow(env, n, body, ctx) {
  if (body.q) {
    const it = await queue.claim(env, Number(body.q));
    if (!it) return json({ ok: false, error: "taken" }, 409);
    return progressStream(ctx, (say) => postQueued(env, it, say));
  }
  const v = await pickVideo(env, n, String(body.key || ""));
  const s = setOf(env, isHiur(v.key));
  if (!body.progress) return json({ ok: true, posted: await poster.send(s.env, s.cfg, s.g, `${n}:${v.key}`, v, editsOf(body), "manual") });
  return progressStream(ctx, (say) => poster.send(s.env, s.cfg, s.g, `${n}:${v.key}`, v, editsOf(body), "manual", say));
}
// the 📤 tab's progress bars: one line of JSON per step while the video goes out. The upload runs on Cloudflare,
// not on the phone, and keeps going (ctx.waitUntil) if the phone's connection drops.
function progressStream(ctx, run) {
  const { readable, writable } = new TransformStream();
  const w = writable.getWriter(), te = new TextEncoder();
  let open = true;
  const say = (m) => { if (open) w.write(te.encode(JSON.stringify(m) + "\n")).catch(() => { open = false; }); };
  const work = run(say)
    .then((rec) => say({ t: "done", posted: rec }), (e) => say({ t: "error", error: String(e.message || e).slice(0, 140) }))
    .finally(() => { if (open) w.close().catch(() => {}); });
  if (ctx && ctx.waitUntil) ctx.waitUntil(work);
  return new Response(readable, { headers: { "content-type": "application/x-ndjson; charset=utf-8", "cache-control": "no-store, no-transform" } });
}
// the 📤 tab's "post from here" list: every finished video of the 8 newest jobs, newest first, and where each can go
const FILE_KEYS = [[/^rate-remit\.mp4$/, "remit", "💸 রিয়াল রেট"], [/^rate-gold\.mp4$/, "gold", "🪙 স্বর্ণের দাম"], [/^rate-week\.mp4$/, "week", "📈 সাপ্তাহিক রেট"],
  [/^iqamly-vertical\.mp4$/, "short", "📱 Short"], [/^iqamly-wide\.mp4$/, "wide", "🖥️ YouTube ভিডিও", { tall: isTall, tallLabel: "📺 পুরো ভিডিও (খাড়া)" }]];
const HIUR_KEYS = [[/^rate-hiurfull\.mp4$/, "hiurfull", "🌏 হিন্দি-উর্দু পুরো ভিডিও", { long: true }], [/^rate-hiurguide\.mp4$/, "hiurguide", "🌏 হিন্দি-উর্দু গাইড Short"], [/^rate-hiur\.mp4$/, "hiur", "🌏 হিন্দি-উর্দু রিয়াল রেট"], [/^rate-hiurgold\.mp4$/, "hiurgold", "🌏 হিন্দি-উর্দু স্বর্ণের দাম"], [/^rate-hiurweek\.mp4$/, "hiurweek", "🌏 হিন্দি-উর্দু সাপ্তাহিক রেট"]];
async function postingVideos(env) {
  const [rel, issues, { state }] = await Promise.all([ghJson(env, "/releases?per_page=40"), ghJson(env, "/issues?state=all&per_page=50&sort=created&direction=desc"), poster.loadState(ghp(env))]);
  const ch = await poster.channels(env, state).catch(() => ({ list: [] }));
  const H = setOf(env, true), hs = (await poster.loadState(H.g)).state, titles = new Map(issues.map((i) => [String(i.number), titleOf(i)]));
  const videos = [...poster.postable({ env, cfg: POST_CFG, state, ch, releases: rel.filter((r) => !r.assets.some((a) => /^rate-hiur/.test(a.name))), titles, fileKeys: FILE_KEYS }),
    ...poster.postable({ env: H.env, cfg: H.cfg, state: hs, ch: { list: [] }, releases: rel.filter((r) => r.assets.some((a) => /^rate-hiur/.test(a.name))), titles, fileKeys: HIUR_KEYS, jobs: 5 })];
  for (const v of videos) if (isHiur(v.key)) v.platforms.tiktok = { ok: false, why: "হিন্দি-উর্দু TikTok নেই" };
  const waiting = env.DB ? await queue.list(env).catch(() => []) : [];
  return json({ ok: true, videos: videos.sort((a, b) => String(b.made).localeCompare(String(a.made))), waiting });
}
async function postCheck(env, n, body) {
  const v = body.retry ? await pickVideo(env, n, String(body.key || "")).catch(() => null) : null;
  const s = setOf(env, isHiur(body.key));
  const rec = await poster.refresh(s.env, s.cfg, s.g, `${n}:${String(body.key || "")}`, !!body.retry, v);
  return json({ ok: true, posted: rec });
}
// ⚡ Auto, every 5 minutes from the worker's timer
export async function autoPost(env) {
  const g = ghp(env);
  const recent = async () => {
    const rel = await ghJson(env, "/releases?per_page=20");
    const ns = [];
    for (const r of rel.sort((a, b) => Date.parse(b.published_at || b.created_at) - Date.parse(a.published_at || a.created_at))) {
      const m = r.tag_name.match(/^video-(\d+)-/);
      const mp4 = r.assets.filter((a) => /\.mp4$/.test(a.name)).map((a) => a.created_at).sort();
      if (m && mp4.length && !ns.some((x) => x.n === m[1])) ns.push({ n: m[1], newest: mp4[mp4.length - 1] });
    }
    return ns.slice(0, 6);
  };
  return poster.autoRun(env, POST_CFG, g, recent, async (n) => videosOf(await job(env, n)));
}

// signing in to YouTube (Google) and the Facebook page, once, from the 📤 tab
const SIGNIN_PAGE = (ok, text) => new Response(`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Iqamly Studio</title><body style="font-family:system-ui,sans-serif;max-width:480px;margin:40px auto;padding:0 18px;line-height:1.6">
<h2>${ok ? "✅" : "❌"} ${text.replace(/[<>&]/g, "")}</h2><p><a href="/studio#/posting" style="font-size:18px">Studio-তে ফিরুন</a></p></body>`,
  { status: ok ? 200 : 400, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
async function signInDone(env, provider, url) {
  const what = provider === "google" ? "YouTube" : "Facebook", hiur = /^\w+_hiur\./.test(url.searchParams.get("state") || ""), s = setOf(env, hiur);
  try {
    let text = `${what} সংযোগ হয়েছে: ${await poster.connect(s.env, s.cfg, s.g, provider, url)}`;
    // one Meta app serves every Page: a Page left unticked at this sign-in loses its permission, so look at the other set's Page at once
    if (provider === "facebook") {
      const other = setOf(env, !hiur), st = (await poster.loadState(other.g)).state;
      if (await poster.direct.fbLost(env, st).catch(() => false)) text += `। ⚠️ কিন্তু ${st.direct.facebook.name} Page-এর টিক উঠে গেছে, সেখানে এখন পোস্ট যাবে না। আবার সংযোগ করুন, এবার সব Page-এ টিক রাখুন`;
    }
    return SIGNIN_PAGE(true, text);
  }
  catch (e) { return SIGNIN_PAGE(false, `${what} সংযোগ হয়নি (${String(e.message || e).slice(0, 140)})`); }
}

// ---------- router ----------
export async function handleStudio(request, env, url, ctx) {
  const p = url.pathname;
  if (p === "/studio" || p === "/studio/") {
    return new Response(PAGE.replace("[/*TAGS*/]", () => JSON.stringify(TAGS)).replace("/*V*/", PAGE_V), { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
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
    if ((v = route.match(/^v\/(\d{1,12})-([0-9a-f]{16,64})\.(mp4|jpg|png)$/)) && (request.method === "GET" || request.method === "HEAD"))
      return await publicVideo(request, env, v[1], v[2], v[3]);
    if ((v = route.match(/^oauth\/(google|facebook)\/callback$/)) && request.method === "GET") return await signInDone(env, v[1], url);
    if (route === "login" && request.method === "POST") return await login(request, env);
    if (!(await loggedIn(request, env))) return json({ ok: false, error: "login" }, 401);
    if (route === "logout") return json({ ok: true }, 200, { "set-cookie": "st=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict" });
    if (route === "jobs" && request.method === "GET") return json({ ok: true, jobs: await jobs(env), v: PAGE_V });
    if (route === "new" && request.method === "POST") return await newJob(env, await request.json());
    if (route === "upload" && request.method === "POST") return await upload(request, env, url);
    if (route === "news/new" && request.method === "POST") return await newNews(env, await request.json());
    if (route === "rates-video/new" && request.method === "POST") return await newRateBoth(env);
    if (route === "rates-video/week" && request.method === "POST") return await newWeekBoth(env);
    if (route === "guide-short/list" && request.method === "GET") return await guideList(env);
    if (route === "guide-hiur/new" && request.method === "POST") return await newGuideHiur(env, String((await request.json()).slug || ""));
    if (route === "guide-short/new" && request.method === "POST") return await newGuideShort(env, await request.json());
    let m;
    if ((m = route.match(/^job\/(\d{1,6})$/)) && request.method === "GET") return json({ ok: true, job: await job(env, m[1]) });
    if ((m = route.match(/^job\/(\d{1,6})\/hiur$/)) && request.method === "POST") return await newFullHiur(env, m[1]);
    if ((m = route.match(/^job\/(\d{1,6})\/update$/)) && request.method === "POST") return await update(env, m[1], await request.json());
    if ((m = route.match(/^job\/(\d{1,6})\/publish$/)) && request.method === "POST") return await publish(env, m[1]);
    if ((m = route.match(/^job\/(\d{1,6})\/unpublish$/)) && request.method === "POST") return await unpublish(env, m[1]);
    if ((m = route.match(/^job\/(\d{1,6})\/news-video$/)) && request.method === "POST") return await newsVideo(env, m[1]);
    if ((m = route.match(/^file\/(\d{1,12})$/)) && request.method === "GET") return await file(request, env, m[1], url);
    if (route === "posting" && request.method === "GET") return await postingGet(env);
    if (route === "posting/videos" && request.method === "GET") return await postingVideos(env);
    if (route === "posting/queue" && request.method === "POST") return json({ ok: true, ids: await queue.add(env, (await request.json()).items || []) });
    if (route === "posting/queue/cancel" && request.method === "POST") { await queue.cancel(env); return json({ ok: true }); }
    if (route === "posting" && request.method === "POST") return await postingSave(env, await request.json());
    if ((m = route.match(/^oauth\/(google|facebook)\/start$/)) && request.method === "GET") {
      try { return Response.redirect(await poster.direct.startUrl(env, url.searchParams.get("set") === "hiur" ? HIUR_CFG : POST_CFG, m[1]), 302); }
      catch { return SIGNIN_PAGE(false, `${m[1] === "google" ? "Google" : "Meta"}-এর key এখনো Cloudflare-এ বসানো হয়নি`); }
    }
    if (route === "posting/disconnect" && request.method === "POST") {
      const { key: k, set } = await request.json();
      if (!["youtube", "facebook"].includes(k)) return json({ ok: false }, 400);
      await poster.disconnect(setOf(env, set === "hiur").g, k); return json({ ok: true });
    }
    if ((m = route.match(/^job\/(\d{1,6})\/post-preview$/)) && request.method === "POST") return await postPreview(env, m[1], await request.json());
    if ((m = route.match(/^job\/(\d{1,6})\/post$/)) && request.method === "POST") return await postNow(env, m[1], await request.json(), ctx);
    if ((m = route.match(/^job\/(\d{1,6})\/post-check$/)) && request.method === "POST") return await postCheck(env, m[1], await request.json());
  } catch (e) {
    return json({ ok: false, error: String(e.message || e).slice(0, 100) }, 502);
  }
  return json({ ok: false }, 404);
}
