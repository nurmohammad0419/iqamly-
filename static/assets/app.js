// Iqamly — small helpers: guide search and "did this help" buttons.
(function () {
  var lang = document.documentElement.lang || "en";
  // site root, worked out from where this script lives (works on any host or sub-folder)
  var me = document.currentScript && document.currentScript.src;
  var root = me ? me.replace(/assets\/app\.js.*$/, "") : "/";

  // Search on the home page
  var box = document.getElementById("search");
  var list = document.getElementById("results");
  if (box && list) {
    var guides = [];
    fetch(root + lang + "/guides.json").then(function (r) { return r.json(); }).then(function (d) { guides = d; });
    box.addEventListener("input", function () {
      var q = box.value.trim().toLowerCase();
      list.innerHTML = "";
      if (q.length < 2) return;
      var hits = guides.filter(function (g) {
        return (g.title + " " + g.summary + " " + g.where).toLowerCase().indexOf(q) !== -1;
      }).slice(0, 6);
      if (!hits.length) {
        var li = document.createElement("li");
        var s = document.createElement("span");
        s.textContent = box.dataset.empty;
        li.appendChild(s);
        list.appendChild(li);
        return;
      }
      hits.forEach(function (g) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = root + g.url.replace(/^\//, "") + (root === "/" ? "" : "index.html");
        a.textContent = g.icon + "  " + g.title;
        li.appendChild(a);
        list.appendChild(li);
      });
    });
  }

  // Enter in search opens the first result
  if (box && list) {
    box.addEventListener("keydown", function (ev) {
      if (ev.key === "Enter") { var a = list.querySelector("a"); if (a) { ev.preventDefault(); location.href = a.href; } }
    });
    var btn = document.getElementById("searchbtn");
    if (btn) btn.addEventListener("click", function () {
      var a = list.querySelector("a");
      if (a) location.href = a.href; else { box.focus(); box.dispatchEvent(new Event("input")); }
    });
  }

  // Night / day mode
  var tb = document.querySelector(".themebtn");
  if (tb) tb.addEventListener("click", function () {
    var d = document.documentElement;
    var cur = d.dataset.theme || (window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    var next = cur === "dark" ? "light" : "dark";
    d.dataset.theme = next;
    try { localStorage.setItem("iq-theme", next); } catch (_) {}
  });

  // Back-to-top button
  var up = document.querySelector(".totop");
  if (up) {
    window.addEventListener("scroll", function () { up.classList.toggle("show", window.scrollY > 600); }, { passive: true });
    up.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
  }

  // Read the steps aloud (uses the phone's own voice — nothing is sent anywhere)
  var bar = document.querySelector(".actbar");
  var synth = window.speechSynthesis;
  if (bar && synth && window.SpeechSynthesisUtterance) {
    var want = bar.dataset.lang === "bn" ? "bn" : "en";
    var allBtn = bar.querySelector(".tts-all"), msg = document.querySelector(".ttsmsg");
    var steps = Array.prototype.slice.call(document.querySelectorAll("ol.steps > li"));
    var playing = false, active = null;
    function voice() {
      var vs = synth.getVoices();
      return vs.filter(function (v) { return v.lang.toLowerCase().indexOf(want) === 0; })[0] || null;
    }
    function textOf(li) {
      var c = li.cloneNode(true);
      c.querySelectorAll("button,img").forEach(function (x) { x.remove(); });
      return c.textContent.replace(/\s+/g, " ").trim();
    }
    function stop() {
      synth.cancel(); playing = false;
      allBtn.textContent = bar.dataset.all;
      if (active) active.classList.remove("speaking"); active = null;
    }
    function say(list) {
      var v = voice();
      if (!v) { msg.textContent = bar.dataset.novoice; msg.hidden = false; return; }
      synth.cancel(); playing = true; allBtn.textContent = bar.dataset.stop;
      list.forEach(function (li, i) {
        var u = new SpeechSynthesisUtterance(textOf(li));
        u.voice = v; u.lang = v.lang; u.rate = 0.9;
        u.onstart = function () { if (active) active.classList.remove("speaking"); active = li; li.classList.add("speaking"); };
        if (i === list.length - 1) u.onend = stop;
        synth.speak(u);
      });
    }
    allBtn.hidden = false;
    allBtn.addEventListener("click", function () { if (playing) stop(); else say(steps); });
    steps.forEach(function (li) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "tts-one"; b.textContent = "🔊";
      b.setAttribute("aria-label", bar.dataset.step); b.title = bar.dataset.step;
      b.addEventListener("click", function () { say([li]); });
      li.insertBefore(b, li.firstChild);
    });
    if (synth.getVoices().length === 0 && "onvoiceschanged" in synth) synth.onvoiceschanged = function () {};
  }

  // Phone's own share menu (WhatsApp, Messenger, IMO…)
  var ns = document.querySelector(".nshare");
  if (ns && navigator.share) {
    ns.hidden = false;
    ns.addEventListener("click", function () {
      navigator.share({ title: ns.dataset.title, url: ns.dataset.url }).catch(function () {});
    });
  }

  // Works offline + "install as app"
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    try { navigator.serviceWorker.register(root + "sw.js").catch(function () {}); } catch (_) {}
  }
  var pwa = document.querySelector(".pwa");
  if (pwa) {
    var standalone = (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone;
    var ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
    var pbtn = pwa.querySelector(".pwa-btn"), deferred = null;
    if (!standalone && ios) { pwa.hidden = false; pwa.querySelector(".pwa-ios").hidden = false; }
    window.addEventListener("beforeinstallprompt", function (ev) {
      ev.preventDefault(); deferred = ev; pwa.hidden = false; pbtn.hidden = false;
    });
    pbtn.addEventListener("click", function () {
      if (!deferred) return;
      deferred.prompt();
      deferred.userChoice.then(function (c) { if (c.outcome === "accepted") { pbtn.textContent = pbtn.dataset.done; pbtn.disabled = true; } deferred = null; });
    });
  }

  // "Did this guide help you?" — thanks the reader (no data is sent anywhere yet)
  document.querySelectorAll("[data-helpful]").forEach(function (b) {
    b.addEventListener("click", function () {
      var wrap = b.closest(".feedback");
      if (wrap) wrap.innerHTML = "<strong>" + wrap.dataset.thanks + "</strong>";
    });
  });
})();
