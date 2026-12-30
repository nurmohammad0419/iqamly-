// The videos ticked in Studio's 📤 tab, kept in D1. The open page sends them one by one; when the phone sleeps or loses the net in
// the middle, the 5-minute timer sends what is left (Dec 30 2026: the two Bangla videos were never sent, because only the page knew
// the list). claim() is one atomic step, so the page and the timer can never send the same video twice.
const FRESH = 2 * 3600e3;     // a waiting video older than this is not sent any more: a rate is about today
const QUIET = 2 * 60e3;       // the timer starts only when the page has done nothing for this long

async function table(env) {
  await env.DB.prepare("CREATE TABLE IF NOT EXISTS post_queue (id INTEGER PRIMARY KEY AUTOINCREMENT, job TEXT NOT NULL, key TEXT NOT NULL, channels TEXT NOT NULL, added INTEGER NOT NULL, taken INTEGER, done INTEGER, err TEXT)").run();
}
export async function add(env, items, now = Date.now()) {
  await table(env);
  await env.DB.prepare("DELETE FROM post_queue WHERE added < ?").bind(now - 3 * 86400e3).run();
  const out = [];
  for (const x of items.slice(0, 20)) {
    const job = String(x.n), key = String(x.key);
    if (!/^\d{1,6}$/.test(job) || !/^\w{1,20}$/.test(key)) throw new Error("bad item");
    const ch = Object.fromEntries(["youtube", "facebook", "tiktok"].map((k) => [k, !!(x.channels || {})[k]]));
    await env.DB.prepare("DELETE FROM post_queue WHERE job = ? AND key = ? AND (taken IS NULL OR done IS NOT NULL)").bind(job, key).run();   // ticked again
    const r = await env.DB.prepare("INSERT INTO post_queue (job, key, channels, added) VALUES (?, ?, ?, ?) RETURNING id").bind(job, key, JSON.stringify(ch), now).first();
    out.push(r.id);
  }
  return out;
}
// takes a waiting video for sending; null when it was already taken, cancelled or is too old
export async function claim(env, id, now = Date.now()) {
  const r = await env.DB.prepare("UPDATE post_queue SET taken = ? WHERE id = ? AND taken IS NULL AND added > ? RETURNING id, job, key, channels").bind(now, id, now - FRESH).first();
  return r && { ...r, channels: JSON.parse(r.channels) };
}
export async function finish(env, id, err = "", now = Date.now()) {
  await env.DB.prepare("UPDATE post_queue SET done = ?, err = ? WHERE id = ?").bind(now, String(err || "").slice(0, 300), id).run();
}
// the timer's next video, already claimed; null while the page is still busy or nothing waits
export async function next(env, now = Date.now()) {
  await table(env);
  const last = await env.DB.prepare("SELECT MAX(MAX(added, COALESCE(taken, 0), COALESCE(done, 0))) AS t FROM post_queue").first();
  if (!last || !last.t || now - last.t < QUIET) return null;
  const r = await env.DB.prepare("SELECT id FROM post_queue WHERE taken IS NULL AND added > ? ORDER BY id LIMIT 1").bind(now - FRESH).first();
  return r ? claim(env, r.id, now) : null;
}
export async function cancel(env) { await table(env); await env.DB.prepare("DELETE FROM post_queue WHERE taken IS NULL").run(); }
// what the page shows: waiting, being sent, and today's failures (a sent one shows as posted in the list itself)
export async function list(env, now = Date.now()) {
  await table(env);
  const { results } = await env.DB.prepare("SELECT id, job, key, added, taken, done, err FROM post_queue WHERE added > ? ORDER BY id").bind(now - 12 * 3600e3).all();
  return results.map((r) => ({ n: Number(r.job), key: r.key, err: r.err || "",
    state: r.done ? (r.err ? "failed" : "ok") : r.taken ? (now - r.taken > 15 * 60e3 ? "unknown" : "sending") : now - r.added > FRESH ? "old" : "waiting" })).filter((r) => r.state !== "ok");
}
