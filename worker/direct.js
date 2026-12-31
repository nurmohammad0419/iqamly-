// Posting straight to Nur's own YouTube channel and Facebook page, without Uplika (TikTok still goes through Uplika,
// because TikTok only lets audited apps post publicly). Used by poster.js. Same file in Iqamly Studio
// (iqamly- repo, worker/direct.js) and GoSpotGuide Studio (TouristsGuide repo, studio/direct.js): change both together.
//
// YouTube: Nur's own Google Cloud project. Worker secrets GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET (an OAuth client of
//   type "Web application"). Studio's 📤 tab → “YouTube সংযোগ করুন” signs in once; YouTube gives each project
//   100 uploads a day (1 unit each) and 10,000 units for the rest (a cover picture costs 50).
// Facebook: Nur's own Meta app. Worker secrets META_APP_ID and META_APP_SECRET. “Facebook সংযোগ করুন” signs in once and
//   keeps the page's own token. A page takes 30 Reels a day through the API, each 3–90 seconds.
// The sign-ins are kept in the bot repo's posting.json, locked (AES-GCM) with a key made from the app's own secret,
// so they can't be read without the Cloudflare secret.

const enc = new TextEncoder(), dec = new TextDecoder();
export const FBV = "v25.0";
const G_AUTH = "https://accounts.google.com/o/oauth2/v2/auth", G_TOKEN = "https://oauth2.googleapis.com/token";
const G_SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly";
const FB_SCOPES = "pages_show_list,pages_read_engagement,pages_manage_posts";

// ---------- small helpers ----------
const u8b64 = (u) => { let x = ""; for (let i = 0; i < u.length; i += 0x8000) x += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(x).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); };
const b64u8 = (s) => Uint8Array.from(atob(String(s).replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
async function aes(secret) {
  return crypto.subtle.importKey("raw", await crypto.subtle.digest("SHA-256", enc.encode("studio-sign-in:" + secret)), "AES-GCM", false, ["encrypt", "decrypt"]);
}
export async function seal(secret, obj) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const c = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await aes(secret), enc.encode(JSON.stringify(obj)));
  return u8b64(iv) + "." + u8b64(new Uint8Array(c));
}
export async function unseal(secret, s) {
  const [iv, c] = String(s || "").split(".");
  try { return JSON.parse(dec.decode(await crypto.subtle.decrypt({ name: "AES-GCM", iv: b64u8(iv) }, await aes(secret), b64u8(c)))); }
  catch { return null; }
}
async function hmac(key, msg) {
  const k = await crypto.subtle.importKey("raw", enc.encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return u8b64(new Uint8Array(await crypto.subtle.sign("HMAC", k, enc.encode(msg))));
}
// the sign-in's "state": who started it and when, signed with the Studio password (the callback comes back from
// Google or Facebook without the Studio cookie, so this is how it knows the sign-in was started from Studio)
export async function makeState(env, provider) {
  const body = `${provider}.${Date.now()}.${u8b64(crypto.getRandomValues(new Uint8Array(9)))}`;
  return body + "." + await hmac(env.STUDIO_PASSWORD, "oauth:" + body);
}
async function checkState(env, provider, state) {
  const p = String(state || "").split(".");
  if (p.length !== 4 || p[0] !== provider || Date.now() - Number(p[1]) > 15 * 60e3) return false;
  return (await hmac(env.STUDIO_PASSWORD, "oauth:" + p.slice(0, 3).join("."))) === p[3];
}
const FB_LOST = "Facebook অনুমতি তুলে নিয়েছে। 📤 পোস্ট ট্যাবে Facebook আবার সংযোগ করুন, দুটো Page-এই টিক রেখে";
async function jsonOf(r, what) {
  let j = null; try { j = await r.json(); } catch {}
  if (!r.ok || (j && j.error)) {
    const e = (j && j.error) || {};
    // Facebook took the permission back: usually a later sign-in to the same Meta app (GoSpotGuide Studio) without this Page ticked
    if (/^Facebook/.test(what) && (Number(e.code) === 190 || /impersonating a user's page|must be granted/i.test(e.message || ""))) throw new Error(FB_LOST);
    throw new Error(`${what} ${r.status} ${typeof e === "string" ? e : (e.message || e.status || "")}`.slice(0, 200).trim());
  }
  return j || {};
}
const form = (o) => new URLSearchParams(Object.entries(o).filter(([, v]) => v != null)).toString();
const FORM = { "content-type": "application/x-www-form-urlencoded" };

// cfg.tag (optional) keeps a second set of accounts apart from the first, e.g. "_hiur" (Iqamly Studio's Hindi-Urdu channel and Page).
// Page names compared without case, spaces or signs ("Go Spot Guide" = "GoSpotGuide")
const pageKey = (s) => String(s || "").toLowerCase().replace(/[^a-z0-9\u0980-\u09ff]+/g, "");
export const rightPage = (name, want) => !want || (pageKey(name) && (pageKey(name) === pageKey(want) || pageKey(name).includes(pageKey(want))));
// which direct channels are set up (secrets in Cloudflare) and connected (signed in).
// cfg.fbPage: this Studio's own Facebook Page. A different Page counts as not connected (Dec 27 2026: a GoSpotGuide
// video went to the Iqamly Page because only the Iqamly Page was shared at sign-in).
export function status(env, state, cfg = {}) {
  const d = state.direct || {};
  const fbWrong = !!(d.facebook && d.facebook.sealed && !rightPage(d.facebook.name, cfg.fbPage));
  return {
    youtube: { ready: !!(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET), connected: !!(d.youtube && d.youtube.sealed), name: d.youtube ? d.youtube.name : "", at: d.youtube ? d.youtube.at : null },
    facebook: { ready: !!(env.META_APP_ID && env.META_APP_SECRET), connected: !!(d.facebook && d.facebook.sealed) && !fbWrong, wrong: fbWrong, want: cfg.fbPage || "", name: d.facebook ? d.facebook.name : "", at: d.facebook ? d.facebook.at : null },
  };
}

// ---------- sign-in ----------
export async function startUrl(env, cfg, provider) {
  const state = await makeState(env, provider + (cfg.tag || ""));
  if (provider === "google") {
    if (!env.GOOGLE_CLIENT_ID) throw new Error("google-setup");
    return `${G_AUTH}?${form({ client_id: env.GOOGLE_CLIENT_ID, redirect_uri: cfg.callback("google"), response_type: "code", scope: G_SCOPES,
      access_type: "offline", prompt: cfg.tag ? "select_account consent" : "consent", include_granted_scopes: "true", state })}`;
  }
  if (!env.META_APP_ID) throw new Error("meta-setup");
  return `https://www.facebook.com/${FBV}/dialog/oauth?${form({ client_id: env.META_APP_ID, redirect_uri: cfg.callback("facebook"), scope: FB_SCOPES, response_type: "code", auth_type: "rerequest", state })}`;
}

// returns { key: "youtube"|"facebook", value: what to keep in state.direct[key] }
export async function finish(env, cfg, provider, url) {
  if (!(await checkState(env, provider + (cfg.tag || ""), url.searchParams.get("state")))) throw new Error("state");
  const code = url.searchParams.get("code");
  if (!code) throw new Error(url.searchParams.get("error_description") || url.searchParams.get("error") || "no code");
  if (provider === "google") {
    const t = await jsonOf(await fetch(G_TOKEN, { method: "POST", headers: FORM, body: form({ code, client_id: env.GOOGLE_CLIENT_ID,
      client_secret: env.GOOGLE_CLIENT_SECRET, redirect_uri: cfg.callback("google"), grant_type: "authorization_code" }) }), "Google");
    if (!t.refresh_token) throw new Error("Google gave no lasting sign-in (refresh token)");
    const ch = await jsonOf(await fetch("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", { headers: { authorization: `Bearer ${t.access_token}` } }), "YouTube");
    const c = (ch.items || [])[0];
    if (!c) throw new Error("this Google account has no YouTube channel");
    // cfg.ytId: the only channel this set may post to · cfg.ytNot: a channel that belongs to the other set
    if ((cfg.ytId && c.id !== cfg.ytId) || (cfg.ytNot && c.id === cfg.ytNot)) throw new Error(`ভুল চ্যানেল বাছা হয়েছে: ${c.snippet.title}। আবার সংযোগ চাপুন, Google-এর তালিকা থেকে ${cfg.ytName} বাছুন`);
    return { key: "youtube", value: { name: c.snippet.title, id: c.id, at: new Date().toISOString(), sealed: await seal(env.GOOGLE_CLIENT_SECRET, { refresh: t.refresh_token }) } };
  }
  const G = `https://graph.facebook.com/${FBV}`;
  const short = await jsonOf(await fetch(`${G}/oauth/access_token?${form({ client_id: env.META_APP_ID, client_secret: env.META_APP_SECRET, redirect_uri: cfg.callback("facebook"), code })}`), "Facebook");
  const long = await jsonOf(await fetch(`${G}/oauth/access_token?${form({ grant_type: "fb_exchange_token", client_id: env.META_APP_ID, client_secret: env.META_APP_SECRET, fb_exchange_token: short.access_token })}`), "Facebook");
  // every permission must really be granted, or posting fails later
  const perm = await jsonOf(await fetch(`${G}/me/permissions?${form({ access_token: long.access_token })}`), "Facebook");
  const has = (perm.data || []).filter((x) => x.status === "granted").map((x) => x.permission);
  const lack = FB_SCOPES.split(",").filter((x) => !has.includes(x));
  if (lack.length) throw new Error(`Facebook-এ সব অনুমতি দেওয়া হয়নি (${lack.join(", ")})। আবার “Facebook সংযোগ করুন” চেপে সবগুলো অনুমতি দিন`);
  // a page token made from a long-lived sign-in does not run out
  const pages = await jsonOf(await fetch(`${G}/me/accounts?${form({ fields: "id,name,access_token,tasks", limit: "100", access_token: long.access_token })}`), "Facebook");
  const list = (pages.data || []).filter((p) => p.access_token && !(cfg.fbNot && pageKey(p.name).includes(pageKey(cfg.fbNot))));   // fbNot: the other set's Page
  // only this Studio's own Page: never "the only Page that was shared" (that sent a GoSpotGuide video to the Iqamly Page)
  const page = list.find((p) => pageKey(p.name) === pageKey(cfg.fbPage)) || list.find((p) => rightPage(p.name, cfg.fbPage));
  if (!page) throw new Error(list.length ? `${cfg.fbPage} Page পাওয়া যায়নি, শুধু এগুলো দেওয়া হয়েছে: ${list.map((p) => p.name).join(", ")}। আবার “Facebook সংযোগ করুন” চাপুন, Facebook-এ “Edit access / Edit settings” থেকে ${cfg.fbPage} Page-এ টিক দিন` : "Facebook কোনো Page দেয়নি: আবার সংযোগ করে Page-এ টিক দিন");
  return { key: "facebook", value: { name: page.name, id: page.id, at: new Date().toISOString(), sealed: await seal(env.META_APP_SECRET, { token: page.access_token }) } };
}

// ---------- the bot's file, read from the private bot repo ----------
// keep: remembers the file's address between the parts of one upload (fewer requests; asked again if it stops working)
async function asset(gh, id, range, keep = {}) {
  if (!keep.loc) {
    const r = await gh(`/releases/assets/${id}`, { headers: { accept: "application/octet-stream" }, redirect: "manual" });
    keep.loc = r.headers.get("location");
    if (!keep.loc) throw new Error(`GitHub file ${r.status}`);
  }
  const s = await fetch(keep.loc, { headers: range ? { range } : {} });
  if (!s.ok) { keep.loc = ""; throw new Error(`GitHub file ${s.status}`); }
  return s;
}
// a body of exactly `size` bytes, streamed from GitHub without holding the video in memory
// range: only that part of the file (size = its length). The bytes must never pass through our own code (a TransformStream
// with a transform function, a reader): that costs CPU time for every MB, and Cloudflare stopped a 121 MB video halfway
// for it ("Worker exceeded CPU time limit", Dec 31 2026). So progress is told between the parts, not inside them.
async function body(gh, id, size, range, keep) {
  const s = await asset(gh, id, range, keep);
  if (range && s.status !== 206) throw new Error(`GitHub part ${s.status}`);
  const { readable, writable } = new FixedLengthStream(size);
  s.body.pipeTo(writable).catch(() => {});
  return readable;
}
// the video's length in seconds, from the mp4 header (first 256 KB, or the last 1 MB when the header is at the end)
export async function seconds(gh, id, size) {
  const find = (u) => {
    for (let i = 4; i + 32 < u.length; i++) {
      if (u[i] === 0x6d && u[i + 1] === 0x76 && u[i + 2] === 0x68 && u[i + 3] === 0x64) {   // "mvhd"
        const v = new DataView(u.buffer, u.byteOffset + i + 4);
        if (v.getUint8(0) === 1) { const ts = v.getUint32(20), d = Number(v.getBigUint64(24)); return ts ? d / ts : null; }
        const ts = v.getUint32(12), d = v.getUint32(16); return ts ? d / ts : null;
      }
    }
    return null;
  };
  try {
    const a = new Uint8Array(await (await asset(gh, id, "bytes=0-262143")).arrayBuffer());
    const s1 = find(a); if (s1) return s1;
    if (size > 262144) { const b = new Uint8Array(await (await asset(gh, id, `bytes=${Math.max(0, size - 1048576)}-${size - 1}`)).arrayBuffer()); return find(b); }
  } catch {}
  return null;
}

// ---------- YouTube ----------
async function googleToken(env, d) {
  const t = await unseal(env.GOOGLE_CLIENT_SECRET, d.sealed);
  if (!t) throw new Error("YouTube: sign in again (📤 tab)");
  const r = await fetch(G_TOKEN, { method: "POST", headers: FORM, body: form({ client_id: env.GOOGLE_CLIENT_ID, client_secret: env.GOOGLE_CLIENT_SECRET, refresh_token: t.refresh, grant_type: "refresh_token" }) });
  if (r.status === 400 || r.status === 401) throw new Error("YouTube: sign in again (📤 tab)");
  return (await jsonOf(r, "Google")).access_token;
}
// Cloudflare lets a Worker send at most 100 MB in one request (more gives 413), so the video goes in parts
// of 16 MB (bigger for very long videos, so that it stays about 10 parts: the free plan allows 50 requests per run).
// YouTube answers 308 after each part, with how much it has, and the finished video after the last one.
const MB16 = 16 * 1024 * 1024;       // must be a multiple of 256 KB
const partSize = (size) => Math.min(96 * 1024 * 1024, MB16 * Math.max(1, Math.ceil(size / (10 * MB16))));
async function sendParts(gh, loc, at, { id, size }, on) {
  const auth = { authorization: `Bearer ${at}` }, part = partSize(size), keep = {};
  const say = (n) => { if (on) try { on(n, size); } catch {} };
  let from = 0, bad = 0;
  say(0);
  for (;;) {
    let r = null;
    try {
      const to = Math.min(size, from + part), n = to - from;
      r = await fetch(loc, { method: "PUT", redirect: "manual", headers: { ...auth, "content-type": "video/mp4", "content-length": String(n), "content-range": `bytes ${from}-${to - 1}/${size}` },
        body: await body(gh, id, n, `bytes=${from}-${to - 1}`, keep) });
    } catch (e) { if (++bad > 4) throw e; }
    if (r && r.status !== 308 && r.status < 500) return r;       // finished, or refused
    if (!r || r.status >= 500) {                                 // broken off: ask how much arrived, go on from there
      if (r && ++bad > 4) return r;
      await new Promise((ok) => setTimeout(ok, 1500 * bad));
      r = await fetch(loc, { method: "PUT", redirect: "manual", headers: { ...auth, "content-length": "0", "content-range": `bytes */${size}` } }).catch(() => null);
      if (!r || r.status >= 500) continue;
      if (r.status !== 308) return r;
    }
    const got = (r.headers.get("range") || "").match(/-(\d+)$/);
    const next = got ? Number(got[1]) + 1 : 0;
    if (next <= from && ++bad > 4) throw new Error("YouTube upload stopped");
    from = next; say(from);
  }
}
// meta = { title, description, tags[] }, video = { asset:{id,size}, wide, thumb? }
export async function youtube(env, gh, state, video, meta, on) {
  const at = await googleToken(env, state.direct.youtube);
  const snippet = { title: meta.title, description: meta.description, tags: meta.tags, categoryId: meta.categoryId || "22" };
  if (meta.language) snippet.defaultLanguage = snippet.defaultAudioLanguage = meta.language;
  const init = await fetch("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", {
    method: "POST",
    headers: { authorization: `Bearer ${at}`, "content-type": "application/json; charset=UTF-8", "x-upload-content-length": String(video.asset.size), "x-upload-content-type": "video/mp4" },
    body: JSON.stringify({ snippet, status: { privacyStatus: "public", embeddable: true } }),
  });
  if (!init.ok) await jsonOf(init, "YouTube");
  const loc = init.headers.get("location");
  if (!loc) throw new Error("YouTube gave no upload address");
  const v = await jsonOf(await sendParts(gh, loc, at, video.asset, on), "YouTube upload");
  const out = { p: "youtube", s: "published", via: "direct", url: video.wide ? `https://www.youtube.com/watch?v=${v.id}` : `https://www.youtube.com/shorts/${v.id}`, err: "" };
  // a cover picture: long videos only (YouTube takes none on Shorts) and only on a verified channel
  if (video.wide && video.thumb && video.thumb.size && video.thumb.size < 2e6) {
    const t = await fetch(`https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=${v.id}&uploadType=media`, {
      method: "POST", headers: { authorization: `Bearer ${at}`, "content-type": /\.png$/i.test(video.thumb.name) ? "image/png" : "image/jpeg", "content-length": String(video.thumb.size) },
      body: await body(gh, video.thumb.id, video.thumb.size) });
    if (!t.ok) out.err = "কভার ছবি বসেনি (চ্যানেল ভেরিফাই করা না থাকলে YouTube নেয় না)";
  }
  return out;
}

// ---------- Facebook page Reel ----------
// Does the kept Page sign-in still work? Only a clear "no permission" from Facebook counts as lost.
export async function fbLost(env, state) {
  const f = state.direct && state.direct.facebook;
  if (!f || !f.sealed || !env.META_APP_SECRET) return false;
  const d = await unseal(env.META_APP_SECRET, f.sealed);
  if (!d) return true;
  try { await jsonOf(await fetch(`https://graph.facebook.com/${FBV}/${f.id}?${form({ fields: "id,name", access_token: d.token })}`, { signal: AbortSignal.timeout(5000) }), "Facebook"); return false; }
  catch (e) { return e.message === FB_LOST; }
}
export async function facebook(env, gh, state, video, meta, on, want) {
  if (want && !rightPage(state.direct.facebook.name, want)) throw new Error(`Facebook: ভুল Page সংযুক্ত (${state.direct.facebook.name}), ${want} Page দিয়ে আবার সংযোগ করুন`);
  const d = await unseal(env.META_APP_SECRET, state.direct.facebook.sealed);
  if (!d) throw new Error("Facebook: sign in again (📤 tab)");
  const G = `https://graph.facebook.com/${FBV}`, page = state.direct.facebook.id, token = d.token;
  const start = await jsonOf(await fetch(`${G}/${page}/video_reels`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ upload_phase: "start", access_token: token }) }), "Facebook");
  if (!start.video_id) throw new Error("Facebook gave no video id");
  if (on) on(0, video.asset.size);
  const up = await fetch(start.upload_url || `https://rupload.facebook.com/video-upload/${FBV}/${start.video_id}`, {
    method: "POST", headers: { authorization: `OAuth ${token}`, offset: "0", file_size: String(video.asset.size), "content-type": "application/octet-stream", "content-length": String(video.asset.size) },
    body: await body(gh, video.asset.id, video.asset.size) });
  await jsonOf(up, "Facebook upload");
  await jsonOf(await fetch(`${G}/${page}/video_reels`, { method: "POST", headers: FORM,
    body: form({ access_token: token, video_id: start.video_id, upload_phase: "finish", video_state: "PUBLISHED", description: meta.description, title: meta.title }) }), "Facebook publish");
  return { p: "facebook", s: "published", via: "direct", url: `https://www.facebook.com/reel/${start.video_id}`, err: "" };
}
