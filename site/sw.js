// Iqamly offline support: keeps the pages and pictures you open, so they work without internet.
var V = "iqamly-v2";
var BASE = self.location.pathname.replace(/sw\.js$/, "");
var CORE = ["", "en/", "bn/", "offline.html", "assets/style.css", "assets/app.js", "assets/logo.svg"].map(function (p) { return BASE + p; });

self.addEventListener("install", function (ev) {
  ev.waitUntil(caches.open(V).then(function (c) { return c.addAll(CORE); }).catch(function () {}));
  self.skipWaiting();
});

self.addEventListener("activate", function (ev) {
  ev.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== V; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener("fetch", function (ev) {
  var req = ev.request;
  var u = new URL(req.url);
  if (req.method !== "GET" || u.origin !== self.location.origin || u.pathname.indexOf(BASE + "api/") === 0) return;
  // always try the internet first (fresh info); use the saved copy only when offline
  var isPage = req.mode === "navigate";
  ev.respondWith(fetch(req).then(function (res) {
    if (res.ok) { var copy = res.clone(); caches.open(V).then(function (c) { c.put(req, copy); }); }
    return res;
  }).catch(function () {
    return caches.match(req).then(function (hit) { return hit || (isPage ? caches.match(BASE + "offline.html") : Response.error()); });
  }));
});
