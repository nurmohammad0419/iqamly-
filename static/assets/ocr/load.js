// Gets the text reader (tesseract.js) for /studio/rates in 35 small pieces made by tools/pack_ocr.py.
// Every finished piece is kept on the phone, so a lost connection, or closing the page, never starts again from zero.
(function (root) {
  var PACK = "p1", SIZE = 4475258, PIECES = 35, CODE = 1522385, MAIN = 62961;
  var STALL = 20000;   // no data for this long = this try is dead, start the piece again
  var BASE = new URL("./", document.currentScript.src).href + PACK + "/", STORE = "iqamly-ocr-" + PACK;

  function wait(ms) {  // also ends at once when the internet comes back
    return new Promise(function (ok) { var t = setTimeout(end, ms); function end() { clearTimeout(t); root.removeEventListener("online", end); ok(); } root.addEventListener("online", end); });
  }
  function size(i) { return i < PIECES - 1 ? 131072 : SIZE - 131072 * (PIECES - 1); }

  async function once(i, got) {
    var stop = new AbortController(), timer, alive = function () { clearTimeout(timer); timer = setTimeout(function () { stop.abort(); }, STALL); };
    alive();
    try {
      var r = await fetch(BASE + i + ".bin", { signal: stop.signal });
      if (!r.ok) throw Error("http " + r.status);
      var rd = r.body.getReader(), parts = [], n = 0, x;
      while (!(x = await rd.read()).done) { alive(); parts.push(x.value); n += x.value.length; got(Math.min(n, size(i))); }
      if (n !== size(i)) throw Error("short");
      return new Uint8Array(await new Blob(parts).arrayBuffer());
    } finally { clearTimeout(timer); }
  }

  // progress({done, total, offline}) is called as bytes arrive; offline = the last try failed and it is trying again
  async function files(progress) {
    var store = null; try { store = await caches.open(STORE); } catch (e) {}
    var have = new Array(PIECES).fill(0), data = [], offline = false, next = 0;
    function tell() { progress({ done: have.reduce(function (a, b) { return a + b; }, 0), total: SIZE, offline: offline }); }
    for (var i = 0; i < PIECES; i++) {
      var hit = store && await store.match(BASE + i + ".bin"), b = hit && new Uint8Array(await hit.arrayBuffer());
      if (b && b.length === size(i)) { data[i] = b; have[i] = b.length; }
    }
    tell();
    async function line() {
      while (next < PIECES) {
        var i = next++; if (data[i]) continue;
        for (var tries = 0; !data[i]; tries++) {
          try {
            var b = await once(i, function (n) { have[i] = n; offline = false; tell(); });
            data[i] = b; have[i] = b.length; offline = false; tell();
            if (store) await store.put(BASE + i + ".bin", new Response(b)).catch(function () {});
          } catch (e) { have[i] = 0; offline = true; tell(); await wait(Math.min(8000, 1000 * (tries + 1))); }
        }
      }
    }
    await Promise.all([line(), line(), line()]);
    try { (await caches.keys()).forEach(function (k) { if (/^iqamly-ocr-/.test(k) && k !== STORE) caches.delete(k); }); } catch (e) {}
    return new Blob(data);
  }

  function script(url) { return new Promise(function (ok, no) { var e = document.createElement("script"); e.src = url; e.onload = ok; e.onerror = no; document.head.appendChild(e); }); }

  async function start(progress, reading) {
    var all = await files(progress);
    var code = await new Response(all.slice(0, CODE).stream().pipeThrough(new DecompressionStream("gzip"))).blob();
    var js = function (b) { return URL.createObjectURL(new Blob(b, { type: "application/javascript" })); };
    var lang = URL.createObjectURL(all.slice(CODE));
    await script(js([code.slice(0, MAIN)]));
    // the engine and the worker are one file here; its request for the language file is answered from this phone
    var work = js(["var F=self.fetch.bind(self);self.fetch=function(u,o){return /traineddata/.test(String(u))?F('" + lang + "'):F(u,o)};\n", code.slice(MAIN)]);
    var w = await root.Tesseract.createWorker("eng", 1, { workerPath: work, workerBlobURL: false, langPath: location.origin, gzip: true, cacheMethod: "none",
      logger: function (m) { if (m.status === "recognizing text") reading(m.progress); } });
    await w.setParameters({ tessedit_pageseg_mode: "3" });
    return w;
  }
  root.RateOcr = { start: start };
})(self);
