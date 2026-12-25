// Daily money-transfer rates from Saudi apps, typed in by hand every morning.
//
//   GET  /api/rates            public: the latest rate of each app for BDT, INR, PKR, NPR (last 3 days only)
//   GET  /studio/rates         private page to type today's rates (same password as Iqamly Studio)
//   POST /api/studio/rates     saves the typed rates (needs the Studio login)
//
// Rates are saved in the same D1 database as feedback. Nothing about visitors is stored.

import { loggedIn } from "./studio.js";
import PAGE from "./rates.html";

// apps and banks that send money abroad online from Saudi Arabia (each checked on its own site or app listing, Dec 2026);
// more can be added from the entry page at any time
export const PROVIDERS = ["STC Bank", "urpay", "Al Rajhi Tahweel", "Enjaz", "Barq", "Mobily Pay", "Friendi Pay", "tiqmo",
  "SNB QuickPay", "Telemoney (ANB)", "Fawri (AlJazira)", "SAB", "Alinma Express", "Riyad Bank", "D360", "Western Union",
  "Ur Pay Transfast", "Moneygram"];
export const CURRENCIES = ["BDT", "INR", "PKR", "NPR"];

const SCHEMA = `CREATE TABLE IF NOT EXISTS remit_rates (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  provider TEXT NOT NULL,
  currency TEXT NOT NULL,
  rate REAL NOT NULL,
  fee REAL,
  checked_at TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
)`;

function json(data, status = 200, extra = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", ...extra },
  });
}

export async function latest(env) {
  await env.DB.prepare(SCHEMA).run();
  // newest row for each app + currency, only if checked in the last 3 days
  const r = await env.DB.prepare(
    `SELECT provider, currency, rate, fee, checked_at FROM remit_rates r
     WHERE id = (SELECT MAX(id) FROM remit_rates x WHERE x.provider = r.provider AND x.currency = r.currency)
       AND checked_at >= datetime('now', '-3 days')
     ORDER BY currency, rate DESC`).all();
  return r.results;
}

async function save(request, env) {
  const text = await request.text();
  if (text.length > 20000) return json({ ok: false }, 413);
  let body;
  try { body = JSON.parse(text); } catch { return json({ ok: false, error: "bad" }, 400); }
  const rows = Array.isArray(body.rows) ? body.rows.slice(0, 100) : [];
  // the time the rates were seen in the apps (Riyadh time from the form), stored as UTC
  let when = new Date(String(body.checked_at || ""));
  if (isNaN(when) || when > new Date(Date.now() + 3600e3) || when < new Date(Date.now() - 7 * 86400e3)) when = new Date();
  const checked = when.toISOString().slice(0, 19).replace("T", " ");
  const ok = [];
  for (const r of rows) {
    const provider = String(r.provider || "").trim().slice(0, 40);
    const currency = String(r.currency || "");
    const rate = Number(r.rate);
    const fee = r.fee === "" || r.fee == null ? null : Number(r.fee);
    if (!provider || !CURRENCIES.includes(currency) || !(rate > 0 && rate < 100000)) continue;
    if (fee !== null && !(fee >= 0 && fee < 1000)) continue;
    ok.push(env.DB.prepare("INSERT INTO remit_rates (provider, currency, rate, fee, checked_at) VALUES (?, ?, ?, ?, ?)")
      .bind(provider, currency, rate, fee, checked));
  }
  if (!ok.length) return json({ ok: false, error: "empty" }, 400);
  await env.DB.prepare(SCHEMA).run();
  await env.DB.batch(ok);
  return json({ ok: true, saved: ok.length, checked_at: checked });
}

export async function handleRates(request, env, url) {
  const p = url.pathname;
  if (p === "/api/rates" && request.method === "GET") {
    if (!env.DB) return json({ ok: false, rates: [] }, 503);
    try {
      return json({ ok: true, rates: await latest(env) }, 200, { "cache-control": "public, max-age=300", "access-control-allow-origin": "*" });
    } catch { return json({ ok: false, rates: [] }, 500); }
  }
  if (p === "/studio/rates" || p === "/studio/rates/") {
    return new Response(PAGE, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
  }
  if (p === "/api/studio/rates") {
    if (!env.STUDIO_PASSWORD || env.STUDIO_PASSWORD.length < 10 || !env.DB) return json({ ok: false, error: "setup" }, 503);
    if (!(await loggedIn(request, env))) return json({ ok: false, error: "login" }, 401);
    if (request.method === "GET") {
      return json({ ok: true, providers: PROVIDERS, currencies: CURRENCIES, rates: await latest(env) }, 200, { "cache-control": "no-store" });
    }
    if (request.method === "POST") {
      const origin = request.headers.get("origin");
      if (!origin || new URL(origin).host !== url.host) return json({ ok: false }, 403);
      try { return await save(request, env); } catch (e) { return json({ ok: false, error: "db" }, 500); }
    }
  }
  return null;
}
