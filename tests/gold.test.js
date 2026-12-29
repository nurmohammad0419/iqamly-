const test = require("node:test"), assert = require("node:assert");
const NOW = Date.parse("2026-12-29T05:00:00Z"), at = "2026-12-29T04:59:30Z";
const X = (p, o = {}) => ({ spot_usd_oz: p, price_as_of: at, stale: false, ...o }), G = (p, t = at) => ({ price: p, updatedAt: t });
const pick = async (...a) => (await import("../worker/gold.js")).pickGold(...a, NOW);

test("two sources agree: dollars per ounce become riyals per gram", async () => {
  const p = await pick(X(3602.36), G(3600), 0);
  // by hand: 3602.36 x 3.75 = 13508.85; / 31.1034768 = 434.32
  assert.strictEqual(p.g24.toFixed(2), "434.32"); assert.strictEqual(p.source, "xaus.com");
});
test("sources disagree: only the one near the day price counts", async () => {
  assert.strictEqual((await pick(X(5000), G(3600), 434)).source, "gold-api.com");
  assert.strictEqual(await pick(X(5000), G(3600), 0), null);
});
test("a stale, old or empty answer is never shown as live", async () => {
  assert.strictEqual(await pick(X(3600, { stale: true }), null, 434), null);
  assert.strictEqual(await pick(X(3600, { price_as_of: "2026-12-25T04:00:00Z" }), null, 434), null);
  assert.strictEqual(await pick({}, { price: 3600 }, 434), null);
  assert.strictEqual(await pick(null, null, 434), null);
});
test("one source down: the other is used when it is near the day price", async () => {
  assert.strictEqual((await pick(null, G(3600), 430)).source, "gold-api.com");
});
