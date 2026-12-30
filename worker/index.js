// Iqamly server: serves the website from site/, and keeps the "Did this guide help you?" answers.
//
//   POST /api/feedback   saves one answer (guide, language, yes/no, optional short note)
//   POST /api/request    saves a search that found nothing, when the visitor presses "I want a guide on this"
//   GET  /api/stats?key=YOUR_ADMIN_KEY   shows the answers per guide and the asked-for guides (only for you)
//
//   /studio and /api/studio/...   the private video-bot page (see studio.js)
//   /api/rates, /studio/rates      daily money-transfer rates typed in by hand (see rates.js)
//   GET  /api/gold       the live gold price, SAR per gram (see gold.js)
//   GET  /api/gold/day   the price of every hour of the day, written by the 5-minute timer
//
// Everything else is the normal website (site/).
// No names, iqama numbers, phone numbers or IP addresses are stored.

import { handleStudio, autoPost, postWaiting } from "./studio.js";
import { handleRates } from "./rates.js";
import { handleGold, goldDay, saveHour } from "./gold.js";

const SLUG = /^[a-z0-9-]{1,80}$/;
const LANG = /^[a-z]{2}$/;

const SCHEMA = `CREATE TABLE IF NOT EXISTS feedback (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  guide TEXT NOT NULL,
  lang TEXT NOT NULL,
  helpful INTEGER NOT NULL,
  note TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
)`;

const SCHEMA_REQ = `CREATE TABLE IF NOT EXISTS guide_requests (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  q TEXT NOT NULL,
  lang TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
)`;

let ready = false;
async function setup(db) {
  if (!ready) {
    await db.prepare(SCHEMA).run();
    await db.prepare(SCHEMA_REQ).run();
    ready = true;
  }
}

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

async function saveFeedback(request, env) {
  if (!env.DB) return json({ ok: false, error: "no database" }, 503);
  const origin = request.headers.get("origin");
  if (origin && new URL(origin).host !== new URL(request.url).host) return json({ ok: false }, 403);
  const text = await request.text();
  if (text.length > 2000) return json({ ok: false }, 413);
  let body;
  try { body = JSON.parse(text); } catch { return json({ ok: false }, 400); }
  const guide = String(body.guide || "");
  const lang = String(body.lang || "");
  const helpful = body.helpful === "yes" ? 1 : body.helpful === "no" ? 0 : -1;
  if (!SLUG.test(guide) || !LANG.test(lang) || helpful < 0) return json({ ok: false }, 400);
  // the optional note: plain text, short; long digit runs (iqama, phone, card numbers) are removed
  let note = typeof body.note === "string" ? body.note.trim().slice(0, 500) : "";
  note = note.replace(/\d[\d\s-]{6,}\d/g, "[number removed]");
  await setup(env.DB);
  await env.DB.prepare("INSERT INTO feedback (guide, lang, helpful, note) VALUES (?, ?, ?, ?)")
    .bind(guide, lang, helpful, note || null).run();
  return json({ ok: true });
}

async function saveRequest(request, env) {
  if (!env.DB) return json({ ok: false, error: "no database" }, 503);
  const origin = request.headers.get("origin");
  if (origin && new URL(origin).host !== new URL(request.url).host) return json({ ok: false }, 403);
  const text = await request.text();
  if (text.length > 1000) return json({ ok: false }, 413);
  let body;
  try { body = JSON.parse(text); } catch { return json({ ok: false }, 400); }
  const lang = String(body.lang || "");
  // only the search words; long digit runs (iqama, phone, card numbers) are removed
  let q = typeof body.q === "string" ? body.q.replace(/\s+/g, " ").trim().slice(0, 120) : "";
  q = q.replace(/[\d০-৯٠-٩۰-۹०-९](?:[\s-]?[\d০-৯٠-٩۰-۹०-९]){5,}/g, "[number removed]").trim();
  if (q.length < 2 || !LANG.test(lang)) return json({ ok: false }, 400);
  await setup(env.DB);
  await env.DB.prepare("INSERT INTO guide_requests (q, lang) VALUES (?, ?)").bind(q, lang).run();
  return json({ ok: true });
}

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

async function stats(request, env) {
  const key = new URL(request.url).searchParams.get("key") || "";
  if (!env.ADMIN_KEY || key !== env.ADMIN_KEY) return new Response("Not found", { status: 404 });
  if (!env.DB) return new Response("No database connected", { status: 503 });
  await setup(env.DB);
  const totals = await env.DB.prepare(
    `SELECT guide, lang, SUM(helpful) AS yes, COUNT(*) - SUM(helpful) AS no, COUNT(*) AS total
     FROM feedback GROUP BY guide, lang ORDER BY total DESC`).all();
  const notes = await env.DB.prepare(
    `SELECT guide, lang, note, created_at FROM feedback WHERE note IS NOT NULL
     ORDER BY id DESC LIMIT 100`).all();
  const rows = totals.results.map((r) => {
    const pct = r.total ? Math.round((r.yes / r.total) * 100) : 0;
    return `<tr><td>${esc(r.guide)}</td><td>${esc(r.lang)}</td><td>${r.yes}</td><td>${r.no}</td><td>${r.total}</td><td>${pct}%</td></tr>`;
  }).join("");
  const noteRows = notes.results.map((n) =>
    `<tr><td>${esc(n.created_at)}</td><td>${esc(n.guide)}</td><td>${esc(n.lang)}</td><td>${esc(n.note)}</td></tr>`).join("");
  const asked = await env.DB.prepare(
    `SELECT lower(q) AS q, lang, COUNT(*) AS n, MAX(created_at) AS last FROM guide_requests
     GROUP BY lower(q), lang ORDER BY n DESC, last DESC LIMIT 200`).all();
  const askRows = asked.results.map((r) =>
    `<tr><td>${esc(r.q)}</td><td>${esc(r.lang)}</td><td>${r.n}</td><td>${esc(r.last)}</td></tr>`).join("");
  const all = totals.results.reduce((a, r) => a + r.total, 0);
  const html = `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Iqamly feedback</title>
<style>body{font-family:system-ui,sans-serif;margin:16px;color:#0b1220}table{border-collapse:collapse;width:100%;margin-bottom:28px}
td,th{border-bottom:1px solid #e3e8ef;padding:8px;text-align:left;font-size:14px}th{background:#f4f7f9}</style></head><body>
<h1>Iqamly feedback</h1><p>${all} answers in total. "No" answers with a note show what to fix first.</p>
<h2>Per guide</h2><table><tr><th>Guide</th><th>Lang</th><th>Yes</th><th>No</th><th>Total</th><th>Helpful</th></tr>${rows}</table>
<h2>Guides people asked for (search found nothing)</h2><table><tr><th>Searched for</th><th>Lang</th><th>Times</th><th>Last (UTC)</th></tr>${askRows}</table>
<h2>Latest notes</h2><table><tr><th>When (UTC)</th><th>Guide</th><th>Lang</th><th>Note</th></tr>${noteRows}</table>
</body></html>`;
  return new Response(html, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/feedback" && request.method === "POST") {
      try { return await saveFeedback(request, env); } catch { return json({ ok: false }, 500); }
    }
    if (url.pathname === "/api/request" && request.method === "POST") {
      try { return await saveRequest(request, env); } catch { return json({ ok: false }, 500); }
    }
    if (url.pathname === "/api/stats" && request.method === "GET") {
      return stats(request, env);
    }
    if (url.pathname === "/api/gold" && request.method === "GET") {
      try { return await handleGold(request, ctx); } catch { return json({ ok: false }, 500); }
    }
    if (url.pathname === "/api/gold/day" && request.method === "GET") {
      try { return await goldDay(env); } catch { return json({ ok: false }, 500); }
    }
    if (url.pathname === "/api/rates" || url.pathname.startsWith("/studio/rates") || url.pathname === "/api/studio/rates") {
      const r = await handleRates(request, env, url);
      if (r) return r;
    }
    if (url.pathname.startsWith("/studio") || url.pathname.startsWith("/api/studio/")) {
      const r = await handleStudio(request, env, url, ctx);
      if (r) return r;
    }
    if (url.pathname.startsWith("/api/")) return json({ ok: false }, 404);
    return env.ASSETS.fetch(request);
  },
  // One timer every 5 minutes (see "triggers" in wrangler): Studio's ⚡ Auto posting of new bot videos (does nothing while
  // the 📤 switch is on Manual). No video is made by a timer: guide Shorts (since Dec 27 2026) and the daily and weekly
  // rate videos (since Dec 28 2026) start only from Studio's buttons.
  async scheduled(event, env, ctx) {
    ctx.waitUntil(saveHour(env).then((r) => console.log("gold hour:", r)).catch((e) => console.log("gold hour:", e.message)));   // the site's hourly gold price
    if (!env.GITHUB_TOKEN) return;
    // first what Nur ticked in the 📤 tab and his phone did not finish; ⚡ Auto only when nothing of that waits
    ctx.waitUntil(postWaiting(env).then((r) => r ? "queue " + r : autoPost(env)).then((r) => console.log("post:", r)).catch((e) => console.log("post:", e.message)));
  },
};
