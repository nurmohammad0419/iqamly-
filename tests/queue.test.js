const test = require("node:test"), assert = require("node:assert");
const { DatabaseSync } = require("node:sqlite");
const fakeEnv = () => {
  const db = new DatabaseSync(":memory:");
  const st = (q, a = []) => ({ bind: (...b) => st(q, b), run: async () => db.prepare(q).run(...a),
    first: async () => db.prepare(q).get(...a) ?? null, all: async () => ({ results: db.prepare(q).all(...a) }) });
  return { DB: { prepare: (q) => st(q) } };
};
const Q = () => import("../worker/queue.js"), T = 1e12, MIN = 60e3, YT = { youtube: true };

test("the phone goes to sleep after the first video: the timer sends the rest, each once", async () => {
  const q = await Q(), env = fakeEnv();
  const ids = await q.add(env, [{ n: 41, key: "hiur", channels: YT }, { n: 40, key: "remit", channels: YT }, { n: 40, key: "gold", channels: YT }], T);
  assert.strictEqual((await q.claim(env, ids[0], T)).key, "hiur"); await q.finish(env, ids[0], "", T + 20e3);
  assert.strictEqual(await q.next(env, T + MIN), null);                       // the page may still be working
  const a = await q.next(env, T + 5 * MIN);
  assert.strictEqual(a.key, "remit"); assert.deepStrictEqual(a.channels, { youtube: true, facebook: false, tiktok: false });
  assert.strictEqual(await q.claim(env, ids[1], T + 5 * MIN), null);          // the page wakes up: already taken
  await q.finish(env, a.id, "", T + 6 * MIN);
  assert.strictEqual((await q.next(env, T + 10 * MIN)).key, "gold");
  assert.strictEqual(await q.next(env, T + 15 * MIN), null);
});
test("old, cancelled and failed videos", async () => {
  const q = await Q(), env = fakeEnv();
  const [a, b] = await q.add(env, [{ n: 1, key: "remit", channels: YT }, { n: 1, key: "gold", channels: YT }], T);
  assert.strictEqual(await q.next(env, T + 121 * MIN), null);                 // yesterday's rate is never posted late
  assert.deepStrictEqual((await q.list(env, T + 121 * MIN)).map((x) => x.state), ["old", "old"]);
  await q.claim(env, a, T); await q.finish(env, a, "YouTube: 403", T);
  await q.cancel(env); assert.strictEqual(await q.claim(env, b, T), null);
  assert.deepStrictEqual((await q.list(env, T)).map((x) => [x.state, x.err]), [["failed", "YouTube: 403"]]);
  await q.add(env, [{ n: 1, key: "remit", channels: YT }], T + 1);            // ticked again: the old failure goes away
  assert.deepStrictEqual((await q.list(env, T + 1)).map((x) => x.state), ["waiting"]);
  await assert.rejects(q.add(env, [{ n: "1/../2", key: "gold" }], T));
});
