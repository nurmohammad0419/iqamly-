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

// ---------- hourly prices, on a real SQLite database ----------
const { DatabaseSync } = require("node:sqlite");
const fakeEnv = () => {
  const db = new DatabaseSync(":memory:");
  const st = (q, a = []) => ({ bind: (...b) => st(q, b), run: async () => db.prepare(q).run(...a),
    first: async () => db.prepare(q).get(...a) ?? null, all: async () => ({ results: db.prepare(q).all(...a) }) });
  return { DB: { prepare: (q) => st(q) } };
};
test("each hour is written once, 8:00 to 22:00 Riyadh, and never from a closed market", async () => {
  const { saveHour, goldDay } = await import("../worker/gold.js"), env = fakeEnv();
  const today = new Date(Date.now() + 3 * 3600e3).toISOString().slice(0, 10);
  const ms = (t, day = today) => Date.parse(`${day}T${t}:00+03:00`);
  const save = (t, g, old = 0, day) => saveHour(env, ms(t, day), async () => g && { g24: g, at: new Date(ms(t, day) - old).toISOString() });
  const yest = new Date(ms("12:00") - 86400e3).toISOString().slice(0, 10);
  assert.strictEqual(await save("22:00", 430, 0, yest), "saved");
  assert.strictEqual(await save("07:55", 433), "closed hours"); assert.strictEqual(await save("23:00", 433), "closed hours");
  assert.strictEqual(await save("08:00", 0), "no fresh price");
  assert.strictEqual(await save("08:25", 434), "saved"); assert.strictEqual(await save("08:30", 500), "have it");
  assert.strictEqual(await save("09:05", 435.5), "saved");
  assert.strictEqual(await save("10:00", 436, 30 * 3600e3), "no fresh price");
  assert.deepStrictEqual(await (await goldDay(env)).json(),
    { ok: true, day: today, rows: [{ h: 8, m: 25, g24: 434 }, { h: 9, m: 0, g24: 435.5 }], before: 430 });
});
test("no prices yet: ok is false", async () => {
  const { goldDay } = await import("../worker/gold.js");
  assert.strictEqual((await (await goldDay(fakeEnv())).json()).ok, false);
});
