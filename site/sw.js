// Iqamly speed + offline support.
// - CSS, JS, pictures: shown at once from the phone's saved copy (their links change when the file changes).
// - Pages: the newest version from the internet; if the internet is slow (over 2.5 s) the saved copy is shown
//   at once and quietly refreshed for next time. With no internet the saved copy (or the offline page) is shown.
var V = "iqamly-v7";
var BASE = self.location.pathname.replace(/sw\.js$/, "");
var CORE = ["", "en/", "bn/", "offline.html", "assets/logo.svg"].map(function (p) { return BASE + p; });
var SLOW = 2500;
var fresh = {}; // pages fetched just now (when a finger touched a link): open them straight from the saved copy

self.addEventListener("install", function (ev) {
  ev.waitUntil(caches.open(V).then(function (c) { return c.addAll(CORE); }).catch(function () {}));
  self.skipWaiting();
});

self.addEventListener("activate", function (ev) {
  ev.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== V; }).map(function (k) { return caches.delete(k); }));
  }).then(function () {
    return self.registration.navigationPreload ? self.registration.navigationPreload.enable() : null;
  }).then(function () { return self.clients.claim(); }));
});

function save(req, res) {
  if (res && res.ok && res.type === "basic") {
    var copy = res.clone();
    caches.open(V).then(function (c) { c.put(req, copy); });
  }
  return res;
}

function isStatic(u) {
  return /^\/(assets|guides|news|og)\//.test(u.pathname.slice(BASE.length - 1)) && /\.(css|js|svg|png|jpe?g|webp|gif|ico|woff2?)$/i.test(u.pathname);
}

self.addEventListener("fetch", function (ev) {
  var req = ev.request;
  var u = new URL(req.url);
  if (req.method !== "GET" || u.origin !== self.location.origin || u.pathname.indexOf(BASE + "api/") === 0 ||
      u.pathname.indexOf(BASE + "studio") === 0 || u.pathname.indexOf(BASE + "assets/ocr/") === 0) return;

  if (isStatic(u)) {
    // saved copy first; fetch only what we don't have yet
    ev.respondWith(caches.match(req).then(function (hit) {
      return hit || fetch(req).then(function (res) { return save(req, res); });
    }));
    return;
  }

  var isPage = req.mode === "navigate";
  if (req.headers.get("x-prefetch")) {
    ev.respondWith(fetch(req.url).then(function (res) { if (res.ok) fresh[u.pathname] = Date.now(); return save(new Request(req.url), res); }));
    return;
  }
  if (isPage && fresh[u.pathname] && Date.now() - fresh[u.pathname] < 60000) {
    delete fresh[u.pathname];
    ev.respondWith(caches.match(req.url).then(function (hit) { return hit || fetch(req); }));
    return;
  }
  var net = Promise.resolve(ev.preloadResponse).then(function (pre) { return pre || fetch(req); })
    .then(function (res) { return save(req, res); });
  ev.waitUntil(net.catch(function () {}));
  ev.respondWith(new Promise(function (resolve) {
    var done = false;
    var finish = function (r) { if (!done && r) { done = true; resolve(r); } };
    var fallback = function () {
      return caches.match(req).then(function (hit) {
        return hit || (isPage ? caches.match(BASE + "offline.html") : null);
      });
    };
    // slow internet: show the saved copy if there is one
    setTimeout(function () { caches.match(req).then(finish); }, SLOW);
    net.then(finish, function () { fallback().then(function (r) { finish(r || Response.error()); }); });
  }));
});
