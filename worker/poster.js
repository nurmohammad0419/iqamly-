// Posting a finished bot video to YouTube, a Facebook page and TikTok through Uplika (uplika.com).
// The same file is used by Iqamly Studio (iqamly- repo, worker/poster.js) and GoSpotGuide Studio
// (TouristsGuide repo, studio/poster.js): change both together.
//
// Two ways, chosen in Studio's 📤 tab:
//   ✋ Manual (the default): nothing goes out by itself. Under each finished video Studio shows the exact title,
//      description, tags and channels, and only Nur's press of “এখনই পোস্ট করুন” sends it.
//   ⚡ Auto: every 5 minutes the worker's timer looks for videos the bot made AFTER Auto was switched on and posts
//      each one once, with the same title, description and tags Studio shows. Older videos are never posted by it.
//
// Needs one secret in the worker (Workers → <worker> → Settings → Variables and Secrets):
//   UPLIKA_KEY   an Uplika API key (sk_…), limited to this brand's workspace, with posts:write, posts:read, accounts:read
// The key never reaches the browser. The switch and the list of what was posted are kept in the bot repo
// (branch studio-state, file posting.json), so they need no database. Bot workflows don't run on that branch.

const API = "https://api.uplika.com/v1";
const STATE_BRANCH = "studio-state";
const STATE_FILE = "posting.json";
const FB_MAX_SECONDS = 90;          // a Facebook reel runs 3–90 seconds; longer videos go to YouTube only
const TAGS_MAX = 480;               // YouTube allows 500 characters of tags, counted its way

export const DEFAULTS = {
  mode: "manual",                                   // "manual" | "auto"
  channels: { youtube: true, facebook: true, tiktok: true },
  tiktokPrivacy: "PUBLIC_TO_EVERYONE",
  kinds: {},                                        // which kinds of video Auto posts; filled from the Studio's KINDS
  wide: false,                                      // Auto also posts the long 16:9 version (YouTube only)
  autoSince: null,                                  // Auto only posts videos made after this time
  posted: {},                                       // "<job>:<key>" → what happened
  done: {},                                         // job → newest video Auto already looked at
};

// ---------- small helpers ----------
const enc = new TextEncoder();
const bytes = (s) => enc.encode(s).length;
function cutBytes(s, max) {            // YouTube counts the description in UTF-8 bytes (Bangla = 3 per letter)
  s = String(s || "");
  if (bytes(s) <= max) return s;
  let out = "";
  for (const ch of s) { if (bytes(out + ch) > max - 3) break; out += ch; }
  return out.replace(/\s+\S*$/, "") + "…";
}
const cutChars = (s, max) => { const a = [...String(s || "")]; return a.length <= max ? a.join("") : a.slice(0, max - 1).join("") + "…"; };
export const tagLength = (tags) => tags.reduce((n, t) => n + t.length + (/\s/.test(t) ? 2 : 0), 0) + Math.max(0, tags.length - 1);
const norm = (t) => String(t).toLowerCase().replace(/['’]s\b/g, "").replace(/[#|,()।:!?"'“”‘’\-–—]/g, " ").replace(/\s+/g, " ").trim();
const b64 = (s) => { const u = enc.encode(s); let x = ""; for (let i = 0; i < u.length; i += 0x8000) x += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(x); };
const unb64 = (s) => new TextDecoder().decode(Uint8Array.from(atob(String(s).replace(/\s/g, "")), (c) => c.charCodeAt(0)));
async function shortHash(s) {
  const d = await crypto.subtle.digest("SHA-256", enc.encode(s));
  return [...new Uint8Array(d)].slice(0, 6).map((b) => b.toString(16).padStart(2, "0")).join("");
}

// ---------- the switch and the posted list (a file in the bot repo) ----------
export async function loadState(gh) {
  const r = await gh(`/contents/${STATE_FILE}?ref=${STATE_BRANCH}`);
  if (r.status === 404) return { state: structuredClone(DEFAULTS), sha: null };
  if (!r.ok) throw new Error(`GitHub ${r.status}`);
  const f = await r.json();
  let s = {};
  try { s = JSON.parse(unb64(f.content)); } catch { s = {}; }
  return { state: { ...structuredClone(DEFAULTS), ...s, channels: { ...DEFAULTS.channels, ...(s.channels || {}) } }, sha: f.sha };
}
export async function saveState(gh, state, sha, message) {
  // keep the list short: the newest 300 posts are plenty to never post one twice
  const keys = Object.keys(state.posted || {}).sort((a, b) => String(state.posted[b].at).localeCompare(String(state.posted[a].at)));
  for (const k of keys.slice(300)) delete state.posted[k];
  const body = { message, content: b64(JSON.stringify(state, null, 1) + "\n"), branch: STATE_BRANCH };
  if (sha) body.sha = sha;
  let r = await gh(`/contents/${STATE_FILE}`, { method: "PUT", body: JSON.stringify(body) });
  if (r.status === 404 || r.status === 422) {       // the branch is not there yet: start it from main's newest commit
    const main = await gh("/git/ref/heads/main");
    if (!main.ok) throw new Error(`GitHub ${main.status}`);
    const mk = await gh("/git/refs", { method: "POST", body: JSON.stringify({ ref: `refs/heads/${STATE_BRANCH}`, sha: (await main.json()).object.sha }) });
    if (!mk.ok && mk.status !== 422) throw new Error(`GitHub ${mk.status}`);
    r = await gh(`/contents/${STATE_FILE}`, { method: "PUT", body: JSON.stringify(body) });
  }
  if (r.status === 409) throw new Error("busy");      // changed at the same moment: the page asks to try again
  if (!r.ok) throw new Error(`GitHub ${r.status}`);
  return (await r.json()).content.sha;
}

// ---------- tags from what people really type on YouTube ----------
// YouTube's own search suggestions (free, no key): the words people type, most searched first.
async function suggest(q, hl, gl) {
  const urls = [
    `https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=${hl}&gl=${gl}&q=${encodeURIComponent(q)}`,
    `https://suggestqueries-clients6.youtube.com/complete/search?client=youtube&ds=yt&hl=${hl}&gl=${gl}&q=${encodeURIComponent(q)}`,
  ];
  for (const u of urls) {
    try {
      const r = await fetch(u, { headers: { "user-agent": "Mozilla/5.0" }, cf: { cacheTtl: 21600 } });
      if (!r.ok) continue;
      const t = await r.text();
      const j = JSON.parse(t.startsWith("[") ? t : (t.match(/\(([\s\S]*)\)\s*;?\s*$/) || [])[1] || "null");
      const list = (j && j[1]) || [];
      const out = list.map((x) => String(Array.isArray(x) ? x[0] : x).trim()).filter(Boolean);
      if (out.length) return out;
    } catch {}
  }
  return [];
}

// base: the bot's tags (already the words from Nur's YouTube Studio search reports), best first.
// Adds the search suggestions that are about the same video, and fits YouTube's 500 characters.
// A suggestion counts only when it has every word of the phrase it came from (a short phrase also needs one more word
// of the video's own topic), is not about an earlier year, and doesn't ask for another language or something unrelated.
// Returns { tags, fresh } where fresh = the tags that came from today's search suggestions.
const LANGS = { bn: ["bangla", "bengali", "বাংলা"], en: ["english"], ar: ["arabic", "عربي"], hi: ["hindi"], ur: ["urdu"] };
const OTHER = ["urdu", "hindi", "tamil", "malayalam", "telugu", "tagalog", "bangla", "bengali", "english", "arabic", "kannada", "marathi", "nepali",
  "indonesia", "বাংলা", "हिंदी", "اردو", "countryballs", "movie", "song", "status", "cartoon", "funny", "prank", "game"];
const STOP = new Set(["the", "and", "for", "how", "what", "in", "of", "to", "a", "is", "from", "on", "with", "kivabe", "korbo", "dekhbo", "kaise", "kare",
  "কি", "কত", "কিভাবে", "করার", "করব", "নিয়ম", "দেখার", "দেখুন", "আজকের", "আজকে", "আজ", "today", "video", "new", "shorts"]);
export async function pickTags({ base, title, hl = "bn", gl = "SA", brand = "", block = [] }) {
  base = [...new Set((Array.isArray(base) ? base : String(base || "").split(",")).map((t) => t.trim()).filter(Boolean))];
  const words = (s) => norm(s).split(" ").filter((w) => w.length >= 3 && !STOP.has(w) && !/^[0-9০-৯]+$/.test(w));
  const core = norm(String(title || "").split(/[|(#:]/)[0]);
  const own = LANGS[hl] || [];
  const topic = new Set([...words(title), ...base.flatMap(words), ...own]);
  const latin = base.find((t) => /^[\x00-\x7f]+$/.test(t)) || "";
  const short = (s) => words(s).slice(0, 2).join(" ");
  const shorts = hl === "en" ? [] : [short(latin), short(base[0] || "")];   // two-word phrases bring more suggestions in Bangla
  const seeds = [...new Set([core, ...base.slice(0, 3).map(norm), ...shorts].filter((s) => s && s.length >= 4 && s.length <= 60))].slice(0, 6);
  const year = new Date().getUTCFullYear();
  const oldYear = (s) => (s.replace(/[০-৯]/g, (d) => "০১২৩৪৫৬৭৮৯".indexOf(d)).match(/(?:^|\D)(20\d\d)(?!\d)/g) || []).some((y) => Number(y.slice(-4)) < year);
  const blocked = (s) => norm(s).split(" ").some((w) => (OTHER.includes(w) && !own.includes(w)) || block.includes(w));
  const seen = new Map();
  const lists = await Promise.all(seeds.map((q) => suggest(q, hl, gl)));
  lists.forEach((list, si) => {
    const need = words(seeds[si]);
    list.slice(0, 10).forEach((s, i) => {
      if (s.length > 60 || oldYear(s) || blocked(s) || /^#/.test(s)) return;
      const w = words(s);
      if (!need.every((x) => w.includes(x))) return;                    // not the same thing people were typing
      const extra = w.filter((x) => !need.includes(x) && topic.has(x)).length;
      if (need.length < 3 && !extra && w.length > need.length) return;  // a short phrase must stay on this video's topic
      seen.set(s, (seen.get(s) || 0) + 10 - i + extra * 3);
    });
  });
  const have = new Set(base.map(norm));
  const fresh = [...seen.entries()].filter(([s]) => !have.has(norm(s))).sort((a, b) => b[1] - a[1]).map(([s]) => s).slice(0, 8);
  // the bot's 5 best first, then today's searches, then the rest of the bot's list, brand last
  const order = [...base.slice(0, 5), ...fresh, ...base.slice(5).filter((t) => norm(t) !== norm(brand))];
  if (brand) order.push(brand);
  const tags = [];
  for (const t of order) {
    if (tags.some((x) => norm(x) === norm(t))) continue;
    if (tagLength([...tags, t]) > TAGS_MAX) continue;
    tags.push(t);
  }
  return { tags, fresh: fresh.filter((t) => tags.includes(t)) };
}

// ---------- Uplika ----------
async function up(env, path, opts = {}) {
  const r = await fetch(API + path, {
    ...opts,
    headers: {
      authorization: `Bearer ${env.UPLIKA_KEY}`, "content-type": "application/json",
      ...(env.UPLIKA_WORKSPACE ? { "x-uplika-workspace": env.UPLIKA_WORKSPACE } : {}), ...(opts.headers || {}),
    },
  });
  let j = null;
  try { j = await r.json(); } catch {}
  if (!r.ok) {
    const e = (j && (j.error || j)) || {};
    throw new Error(`Uplika ${r.status} ${e.code || ""} ${String(e.message || "").slice(0, 160)}`.trim());
  }
  return j && j.data !== undefined ? j.data : j;
}

// the connected channels this brand posts to, as Studio's switch allows
export async function channels(env, state) {
  if (!env.UPLIKA_KEY) return { ok: false, error: "key", list: [] };
  const list = await up(env, "/accounts");
  return { ok: true, list: (Array.isArray(list) ? list : []).filter((a) => ["youtube", "facebook", "tiktok"].includes(a.platform))
    .map((a) => ({ id: a.id, platform: a.platform, handle: a.handle || a.displayName || "", active: a.status === "active" && (!a.health || a.health === "ok"),
      on: !!(state.channels || {})[a.platform] })) };
}

// video = { key, label, asset:{id, sha, name, at}, seconds?, wide, thumb?:{id, sha, name}, meta:{title, description, tags[]} }
// Returns exactly what would be sent, without sending anything.
export async function preview(env, cfg, state, video, edits = {}) {
  const meta = { ...video.meta, ...Object.fromEntries(Object.entries(edits).filter(([, v]) => v != null && v !== "")) };
  const title = cutChars(String(meta.title || "").replace(/[<>]/g, ""), 100);
  const description = String(meta.description || "").replace(/[<>]/g, "");
  let tags, fresh = [];
  if (Array.isArray(edits.tags) && edits.tags.length) tags = edits.tags.map((t) => String(t).trim()).filter(Boolean);
  else ({ tags, fresh } = await pickTags({ base: meta.tags, title, hl: cfg.hl, gl: cfg.gl, brand: cfg.brand, block: cfg.block || [] }));
  const want = { ...state.channels, ...(edits.channels || {}) };
  const ch = await channels(env, state).catch((e) => ({ ok: false, error: e.message, list: [] }));
  const targets = [];
  for (const a of ch.list || []) {
    if (!want[a.platform] || !a.active) continue;
    if (video.wide && a.platform !== "youtube") continue;                       // long 16:9 videos: YouTube only
    if (a.platform === "facebook" && video.seconds && video.seconds > FB_MAX_SECONDS) continue;
    targets.push({ id: a.id, platform: a.platform, handle: a.handle });
  }
  const link = (f) => `${cfg.publicBase}/v/${f.id}-${f.sha}.${(f.name.split(".").pop() || "mp4").toLowerCase()}`;
  const social = cutChars(`${title}\n\n${description}`, 2200);
  const options = {};
  if (targets.some((t) => t.platform === "youtube")) {
    options.youtube = { title, content: cutBytes(description, 4990), tags, privacyStatus: "public" };
    if (cfg.categoryId) options.youtube.categoryId = cfg.categoryId;
  }
  if (targets.some((t) => t.platform === "facebook")) options.facebook = { contentType: "reel", title: cutChars(title, 255), content: social };
  if (targets.some((t) => t.platform === "tiktok")) options.tiktok = { privacyLevel: state.tiktokPrivacy || DEFAULTS.tiktokPrivacy, content: social };
  return {
    key: video.key, label: video.label, wide: !!video.wide, tiktokPrivacy: state.tiktokPrivacy || DEFAULTS.tiktokPrivacy,
    video: link(video.asset), thumbnail: video.wide && video.thumb ? link(video.thumb) : null,
    title, description, tags, fresh, tagChars: tagLength(tags),
    targets, skipped: (ch.list || []).filter((a) => !targets.some((t) => t.id === a.id)).map((a) => a.platform),
    keyMissing: !env.UPLIKA_KEY, channelError: ch.ok ? "" : ch.error,
    body: { content: description, accountIds: targets.map((t) => t.id), options, wait: true },
  };
}

// Sends one video. jobKey = "<job>:<key>". Returns the record that Studio shows.
export async function send(env, cfg, gh, jobKey, video, edits = {}, by = "manual") {
  if (!env.UPLIKA_KEY) throw new Error("key");
  const { state } = await loadState(gh);
  const p = await preview(env, cfg, state, video, edits);
  if (!p.targets.length) throw new Error("no channel");
  // TikTok: the privacy level must be one this account may use today
  for (const t of p.targets.filter((t) => t.platform === "tiktok")) {
    const o = await up(env, `/channels/publish-options?accountId=${encodeURIComponent(t.id)}`).catch(() => null);
    if (o && Array.isArray(o.privacyLevelOptions) && !o.privacyLevelOptions.includes(p.body.options.tiktok.privacyLevel))
      throw new Error(`TikTok privacy ${p.body.options.tiktok.privacyLevel} not allowed now`);
    if (o && o.canPost === false) throw new Error("TikTok can't post now");
  }
  const media = await up(env, "/media/from-url", { method: "POST", body: JSON.stringify({ url: p.video }) });
  const body = { ...p.body, mediaIds: [media.id], options: { ...p.body.options } };
  const skipped = [];
  if (Number(media.durationMs) > FB_MAX_SECONDS * 1000 && body.options.facebook) {   // too long for a Facebook reel
    const fb = p.targets.filter((t) => t.platform === "facebook").map((t) => t.id);
    body.accountIds = body.accountIds.filter((id) => !fb.includes(id));
    delete body.options.facebook; skipped.push({ p: "facebook", s: "skipped", url: "", err: "ভিডিও ৯০ সেকেন্ডের বেশি, Facebook Reel নেয় না" });
  }
  if (!body.accountIds.length) throw new Error("no channel");
  if (p.thumbnail && body.options.youtube) {
    const th = await up(env, "/media/from-url", { method: "POST", body: JSON.stringify({ url: p.thumbnail }) }).catch(() => null);
    if (th && th.id) body.options.youtube.thumbnailMediaId = th.id;
  }
  const idem = `${cfg.brand}-${video.asset.id}-${await shortHash(JSON.stringify(p.body))}`;
  const post = await up(env, "/posts", { method: "POST", body: JSON.stringify(body), headers: { "Idempotency-Key": idem } });
  const rec = record(post, video, p, by);
  rec.targets.push(...skipped);
  await remember(gh, jobKey, rec);
  return rec;
}

function record(post, video, p, by) {
  const targets = (post && (post.targets || [])) || [];
  return {
    at: new Date().toISOString(), by, asset: video.asset.id, post: post && post.id, title: p.title, tags: p.tags.length,
    status: post && post.status,
    targets: targets.map((t) => ({ p: t.platform, s: t.status, url: t.permalink || t.url || "", err: String(t.error || "").slice(0, 160) })),
  };
}
async function remember(gh, jobKey, rec) {
  for (let i = 0; i < 3; i++) {
    const { state, sha } = await loadState(gh);
    state.posted[jobKey] = rec;
    try { await saveState(gh, state, sha, `Studio: posted ${jobKey}`); return; } catch (e) { if (e.message !== "busy") throw e; }
  }
}

// a post whose channels were still being sent, or failed (e.g. Uplika's shared YouTube upload budget ran out):
// read it again and, once, ask Uplika to send the failed channels again
export async function refresh(env, gh, jobKey, retry) {
  const { state, sha } = await loadState(gh);
  const rec = state.posted[jobKey];
  if (!rec || !rec.post) throw new Error("not posted");
  if (retry) await up(env, `/posts/${rec.post}/retry`, { method: "POST", body: "{}" });
  const post = await up(env, `/posts/${rec.post}`);
  rec.status = post.status;
  rec.targets = (post.targets || []).map((t) => ({ p: t.platform, s: t.status, url: t.permalink || t.url || "", err: String(t.error || "").slice(0, 160) }));
  if (retry) rec.retried = (rec.retried || 0) + 1;
  state.posted[jobKey] = rec;
  await saveState(gh, state, sha, `Studio: checked ${jobKey}`);
  return rec;
}

// ---------- ⚡ Auto: run by the worker's 5-minute timer ----------
// recent() → [{ n, newest }] of jobs with a finished video (newest = upload time of its newest .mp4); videosOf(n) → that job's videos (see preview()).
// Posts at most one video per run (Cloudflare's free plan allows 50 requests per run); the next run takes the next one.
export async function autoRun(env, cfg, gh, recent, videosOf) {
  if (!env.UPLIKA_KEY) return "no key";
  const { state } = await loadState(gh);
  if (state.mode !== "auto" || !state.autoSince) return "manual";
  const since = Date.parse(state.autoSince);
  state.done = state.done || {};
  let changed = false;
  for (const r of await recent()) {
    // r.newest = when the newest video of that job was made; skip jobs already looked at (saves requests)
    if (r.newest && (!(Date.parse(r.newest) > since) || state.done[r.n] === r.newest)) continue;
    for (const v of await videosOf(r.n)) {
      const k = `${r.n}:${v.key}`;
      if (state.posted[k]) continue;                                   // once per video, also when the bot makes it again
      if (!(Date.parse(v.asset.at) > since)) continue;                 // made before Auto was switched on: never
      if (v.wide && !state.wide) continue;
      if (state.kinds && state.kinds[v.kind] === false) continue;
      try { await send(env, cfg, gh, k, v, {}, "auto"); return `posted ${k}`; }
      catch (e) { await remember(gh, k, { at: new Date().toISOString(), by: "auto", asset: v.asset.id, status: "failed", error: e.message.slice(0, 200), targets: [] }); return `failed ${k}: ${e.message}`; }
    }
    if (r.newest) { state.done[r.n] = r.newest; changed = true; }
  }
  if (changed) {
    const cur = await loadState(gh);
    cur.state.done = { ...(cur.state.done || {}), ...state.done };
    const keep = Object.keys(cur.state.done).sort((a, b) => Number(b) - Number(a)).slice(0, 40);
    cur.state.done = Object.fromEntries(keep.map((k) => [k, cur.state.done[k]]));
    await saveState(gh, cur.state, cur.sha, "Studio: auto looked").catch(() => null);
  }
  // look again, once, at a post where a channel failed more than an hour ago (Uplika keeps the video 7 days)
  for (const [k, rec] of Object.entries(state.posted)) {
    if (rec.by !== "auto" || !rec.post || (rec.retried || 0) >= 1) continue;
    if (!rec.targets.some((t) => t.s === "failed") || Date.now() - Date.parse(rec.at) < 3600e3) continue;
    await refresh(env, gh, k, true).catch(() => null);
    return `retried ${k}`;
  }
  return "nothing new";
}
