// GET /api/gold   the world gold price of this moment, in riyals per gram of 24K (Dec 29 2026).
// currency-api, which the pages used alone before, changes only once a day. Same rule as the video bot's live_gold():
// two live sources must agree within 1%; one alone counts only when it is near the once-a-day price. Otherwise ok:false,
// and the page shows the once-a-day price with its date. Our server asks the sources (once per 10 minutes), not the reader.

export const SAR_USD = 3.75, OZ = 31.1034768;   // the riyal is fixed to the dollar; grams in a troy ounce
const KEEP = 600;                               // seconds

const live = (usd, at, stale, now, source) => {
  const t = Date.parse(at || "");
  // 72 hours: the world market is closed at weekends and the last price stays
  if (stale || !(usd > 0) || !(now - t > -300e3 && now - t < 72 * 3600e3)) return null;
  return { g24: usd * SAR_USD / OZ, at: new Date(Math.min(t, now)).toISOString(), source };
};
const near = (a, b, k) => Math.abs(a / b - 1) < k;

/** xaus / goldApi: their JSON or null. day: the once-a-day price (SAR per gram) or 0. now: ms. */
export function pickGold(xaus, goldApi, day, now) {
  const a = xaus && live(Number(xaus.spot_usd_oz), xaus.price_as_of, xaus.stale, now, "xaus.com");
  const b = goldApi && live(Number(goldApi.price), goldApi.updatedAt, false, now, "gold-api.com");
  if (a && b && near(a.g24, b.g24, .01)) return a;
  for (const x of [a, b]) if (x && day > 0 && near(x.g24, day, .06)) return x;
  return null;
}

async function getJson(url) {
  try {
    const r = await fetch(url, { headers: { accept: "application/json", "user-agent": "iqamly.com" }, signal: AbortSignal.timeout(5000) });
    return r.ok ? await r.json() : null;
  } catch { return null; }
}

export async function handleGold(request, ctx) {
  const key = new Request(new URL("/api/gold", request.url)), hit = await caches.default.match(key);
  if (hit) return hit;
  const [x, g, d] = await Promise.all([
    getJson("https://xaus.com/api/v1/spot"),
    getJson("https://api.gold-api.com/price/XAU"),
    getJson("https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/sar.json")]);
  const day = d?.sar?.xau > 0 ? 1 / d.sar.xau / OZ : 0, p = pickGold(x, g, day, Date.now());
  const res = new Response(JSON.stringify(p ? { ok: true, ...p, g24: Math.round(p.g24 * 1e4) / 1e4 } : { ok: false }),
    { headers: { "content-type": "application/json; charset=utf-8", "cache-control": `public, max-age=${p ? KEEP : 60}` } });
  ctx.waitUntil(caches.default.put(key, res.clone()));
  return res;
}
