/* In the Iqamly Android app (a WebView, see app/), printing and saving a file made in the page
   go through the app's IqamlyAndroid bridge, because a plain WebView ignores both. */
(function () {
  var N = window.IqamlyAndroid;
  if (!N) return;
  window.print = function () { N.print(); };
  var blobs = {}, make = URL.createObjectURL;
  URL.createObjectURL = function (o) { var u = make.call(URL, o); if (o instanceof Blob) blobs[u] = o; return u; };
  function save(a) {
    var href = a.getAttribute("href") || "", blob = blobs[a.href], name = a.getAttribute("download") || "iqamly-file";
    if (blob) {
      var fr = new FileReader();
      fr.onload = function () { N.saveFile(name, blob.type || "application/octet-stream", String(fr.result).split(",")[1] || ""); };
      fr.readAsDataURL(blob);
      return true;
    }
    var m = href.match(/^data:([^;,]*)(;base64)?,(.*)$/);
    if (!m) return false;
    var b64 = m[2] ? m[3] : btoa(unescape(encodeURIComponent(decodeURIComponent(m[3]))));
    N.saveFile(name, m[1] || "application/octet-stream", b64);
    return true;
  }
  var click = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () {
    if (this.hasAttribute("download") && save(this)) return;
    return click.apply(this, arguments);
  };
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[download]");
    if (a && save(a)) ev.preventDefault();
  }, true);
})();

// Iqamly — small helpers: guide search and "did this help" buttons.
(function () {
  var lang = document.documentElement.lang || "en";
  // site root, worked out from where this script lives (works on any host or sub-folder)
  var me = document.currentScript && document.currentScript.src;
  var root = me ? me.replace(/assets\/app\.js.*$/, "") : "/";

  // Smarter search: understands common spellings (আকামা = ইকামা, হুরুপ = হুরুব, অ্যাবশার = Absher),
  // ignores small words (কীভাবে, না, আমার) and ranks guides by how many words match.
  var SYN = [["ইকামা", "আকামা", "একামা", "ইক্বামা", "iqama", "akama", "ikama"], ["হুরুব", "হুরুপ", "হুরূব", "হুরোব", "huroob", "huroub", "horob"],
    ["absher", "অ্যাবশার", "আবশার", "আবশির", "এবশার", "আবশের", "আবশেয়ার"], ["qiwa", "কিওয়া", "কিউয়া", "কিবা", "কিয়া"], ["nafath", "নাফাদ", "নাফাত", "নাফাথ", "নফাদ"],
    ["ইন্স্যুরেন্স", "ইন্সুরেন্স", "ইনসুরেন্স", "ইন্সুরান্স", "বীমা", "insurance"], ["কাফালা", "কফিল", "স্পন্সর", "kafala", "sponsor", "ট্রান্সফার", "transfer"],
    ["বেতন", "স্যালারি", "সেলারি", "মজুরি", "salary"], ["ছুটি", "ভ্যাকেশন", "vacation", "রি-এন্ট্রি", "রিএন্ট্রি", "reentry"], ["জরিমানা", "মুখালাফা", "fine", "violation"],
    ["tawakkalna", "তাওয়াক্কালনা", "তাওয়াকালনা", "তাওকালনা"], ["জাওয়াজাত", "জাওয়াজাত", "jawazat"], ["সিম", "sim", "নম্বর"], ["লাইসেন্স", "লাইসেন্স", "license", "licence"],
    ["রেট", "rate", "টাকা পাঠা", "রেমিট্যান্স", "remit"], ["দেশে যা", "দেশে ফের", "এক্সিট", "exit"], ["হিসাব", "hisab", "খরচ"], ["ভিসা", "visa", "viza", "वीज़ा", "वीज़ा", "वीजा", "ویزا"]];
  var STOP = " না নাই নেই কি কী কিভাবে কীভাবে কেমনে কেমন আমার আমি আমাকে করব করবো করতে করে করি পাচ্ছি পাই পাইনি হবে হয় কোথায় দিয়ে জন্য এর ও আর চাই লাগবে দেখব দেখবো দেখতে যাব যাবো একটা কোন কোনো দেব দেবো দিব নেব নেবো নিব how to do i my the a of for in is can what ";
  function alts(w) {
    for (var i = 0; i < SYN.length; i++) for (var j = 0; j < SYN[i].length; j++) if (w.indexOf(SYN[i][j]) !== -1 || (w.length > 2 && SYN[i][j].indexOf(w) === 0)) return SYN[i];
    return [w];
  }
  function rank(list, q) {
    var words = q.split(/[\s,?।!.]+/).filter(function (w) { return w && STOP.indexOf(" " + w + " ") === -1; });
    if (!words.length) words = [q];
    var groups = words.map(alts);
    return list.map(function (g, i) {
      var title = g.title.toLowerCase(), all = (g.title + " " + g.summary + " " + g.where + " " + (g.k || "")).toLowerCase(), sc = 0;
      groups.forEach(function (al) {
        if (al.some(function (a) { return title.indexOf(a) !== -1; })) sc += 3;
        else if (al.some(function (a) { return all.indexOf(a) !== -1; })) sc += 1;
      });
      // the main page for a word (g.p) comes first when the search is only about it: "visa" → visa check
      if (g.p && groups.every(function (al) { return al.some(function (a) { return g.p.indexOf(a) !== -1; }); })) sc += 0.5;
      return { g: g, sc: sc, i: i };
    }).filter(function (x) { return x.sc > 0; })
      .sort(function (a, b) { return b.sc - a.sc || a.i - b.i; })
      .slice(0, 20).map(function (x) { return x.g; });
  }

  // Help page: a link like /bn/help/#help_salary opens that situation
  var sit = location.hash && document.getElementById(location.hash.slice(1));
  if (sit && sit.tagName === "DETAILS") sit.open = true;

  // Search on the home page
  var box = document.getElementById("search");
  var list = document.getElementById("results");
  if (box && list) {
    var guides = [];
    fetch(root + lang + "/guides.json").then(function (r) { return r.json(); }).then(function (d) {
      guides = d;
      // ?q=... in the address (from Google's search box) fills the search and shows results
      var q0 = new URLSearchParams(location.search).get("q");
      if (q0) { box.value = q0; box.dispatchEvent(new Event("input")); }
    });
    box.addEventListener("input", function () {
      var q = box.value.trim().toLowerCase();
      list.innerHTML = "";
      if (q.length < 2) return;
      var hits = rank(guides, q);
      if (!hits.length) {
        var li = document.createElement("li");
        var s = document.createElement("span");
        s.textContent = box.dataset.empty;
        li.appendChild(s);
        list.appendChild(li);
        // "I want a guide on this": sends only the search words, so we know which guide to write next
        if (box.dataset.req) {
          var li2 = document.createElement("li"), rb = document.createElement("button"), rq = box.value.trim().slice(0, 120);
          var rkey = "iq-req-" + lang + "-" + rq.toLowerCase(), done = false;
          try { done = !!localStorage.getItem(rkey); } catch (_) {}
          rb.type = "button"; rb.className = "btn btn-soft reqbtn";
          rb.textContent = done ? box.dataset.reqdone : "📝 " + box.dataset.req;
          rb.disabled = done;
          rb.addEventListener("click", function () {
            rb.disabled = true;
            fetch(root + "api/request", { method: "POST", headers: { "content-type": "application/json" },
              body: JSON.stringify({ q: rq, lang: lang }) }).catch(function () {});
            try { localStorage.setItem(rkey, "1"); } catch (_) {}
            rb.textContent = box.dataset.reqdone;
          });
          li2.className = "reqli"; li2.appendChild(rb); list.appendChild(li2);
        }
        return;
      }
      hits.forEach(function (g) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        var u = g.url.replace(/^\//, "");
        a.href = root + u + (root === "/" || u.indexOf("#") > -1 ? "" : "index.html");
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

  // close the header language menu when tapping elsewhere
  document.addEventListener("click", function (ev) {
    var m = document.querySelector(".langmenu[open]");
    if (m && !m.contains(ev.target)) m.removeAttribute("open");
  });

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
    var want = ["bn", "hi", "ur"].indexOf(bar.dataset.lang) > -1 ? bar.dataset.lang : "en";
    var allBtn = bar.querySelector(".tts-all"), msg = document.querySelector(".ttsmsg");
    var steps = Array.prototype.slice.call(document.querySelectorAll("ol.steps > li"));
    var playing = false, active = null;
    function voice() {
      // best voice for the language: Bangladesh first, then "enhanced/premium" quality
      var vs = synth.getVoices().filter(function (v) { return v.lang.toLowerCase().replace("_", "-").indexOf(want) === 0; });
      function score(v) {
        var n = (v.name + " " + v.lang).toLowerCase(), sc = 0;
        if (/bd/.test(v.lang.toLowerCase())) sc += 4;
        if (/premium|enhanced|natural|neural|online/.test(n)) sc += 3;
        if (v.localService === false) sc += 1;
        return sc;
      }
      vs.sort(function (a, b) { return score(b) - score(a); });
      return vs[0] || null;
    }
    // words a Bangla voice cannot read well: say them in Bangla letters
    var BN = { "Absher": "আবশের", "Qiwa": "কিওয়া", "Nafath": "নাফাজ", "Najiz": "নাজিজ", "Nusuk": "নুসুক", "Tawakkalna": "তাওয়াক্কালনা",
      "GOSI": "গোসি", "Muqeem": "মুকিম", "Jawazat": "জাওয়াজাত", "WhatsApp": "হোয়াটসঅ্যাপ", "iPhone": "আইফোন", "Android": "অ্যান্ড্রয়েড",
      "App Store": "অ্যাপ স্টোর", "Google Play": "গুগল প্লে", "Login": "লগইন", "login": "লগইন", "Log in": "লগইন", "Settings": "সেটিংস",
      "Services": "সার্ভিসেস", "My Services": "মাই সার্ভিসেস", "Continue": "কন্টিনিউ", "Search": "সার্চ", "Submit": "সাবমিট",
      "Individual account": "ইন্ডিভিজুয়াল অ্যাকাউন্ট", "Individuals": "ইন্ডিভিজুয়ালস", "Iqama": "ইকামা", "iqama": "ইকামা",
      "SEP": "এস ই পি", "PDF": "পি ডি এফ", "QR": "কিউ আর", "OTP": "ও টি পি", "SMS": "এস এম এস", "SAR": "রিয়াল", "PRO": "পি আর ও", "HR": "এইচ আর",
      "Hurub": "হুরুব", "Iqama Expire": "ইকামা এক্সপায়ার", "Fahas": "ফাহাস", "Ejar": "ইজার", "Mudad": "মুদাদ", "Saudi": "সৌদি", "Embassy": "এমব্যাসি", "Passports": "পাসপোর্টস", "Passport": "পাসপোর্ট", "passport": "পাসপোর্ট", "Update": "আপডেট", "information": "ইনফরমেশন", "Appointment": "অ্যাপয়েন্টমেন্ট", "Accept the Request": "অ্যাকসেপ্ট দ্য রিকোয়েস্ট", "Transfer Request": "ট্রান্সফার রিকোয়েস্ট", "Employee Transfer": "এমপ্লয়ি ট্রান্সফার", "Employment Certificates": "এমপ্লয়মেন্ট সার্টিফিকেটস", "Umrah": "ওমরাহ", "Rawdah": "রওজা" };
    var BNKEYS = Object.keys(BN).sort(function (a, b) { return b.length - a.length; });
    function speakable(t) {
      t = t.replace(/https?:\/\/\S+/g, " ")                      // web addresses
           .replace(/\b[\w.-]+\.(sa|com|org|gov|bd|net)(\/\S*)?/gi, " ") // site names like najiz.sa
           .replace(want === "ur" ? /(?!)/g : /[\u0600-\u06FF]+/g, " ")   // Arabic words (shown on screen, not read); Urdu uses the same letters
           .replace(/[→›»]/g, ", ").replace(/[“”"«»]/g, " ").replace(/\(\s*\)/g, " ")
           .replace(/—|–/g, ", ").replace(/…/g, ". ");
      if (want === "bn") t = t.replace(/SAR\s*([\d.,]+)/g, "$1 রিয়াল");
      if (want === "bn") BNKEYS.forEach(function (k) { t = t.split(k).join(BN[k]); });
      return t.replace(/\s*,\s*(,\s*)+/g, ", ").replace(/\s+/g, " ").trim();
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
        var u = new SpeechSynthesisUtterance(speakable(textOf(li)));
        u.voice = v; u.lang = v.lang; u.rate = want === "bn" ? 0.85 : 0.9;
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
  // load a page the moment a finger touches its link, so it opens instantly
  var warmed = {};
  function warm(e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || a.target === "_blank" || !navigator.serviceWorker || !navigator.serviceWorker.controller) return;
    var url = new URL(a.href, location.href);
    if (url.origin !== location.origin || url.pathname === location.pathname || /^\/(api|studio)/.test(url.pathname) || warmed[url.pathname]) return;
    if (/\.[a-z0-9]{2,5}$/i.test(url.pathname) && !/\.html$/i.test(url.pathname)) return;
    warmed[url.pathname] = 1;
    fetch(url.pathname, { headers: { "x-prefetch": "1" }, credentials: "same-origin" }).catch(function () {});
  }
  document.addEventListener("touchstart", warm, { passive: true });
  document.addEventListener("mouseover", warm, { passive: true });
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

  // Guide video: load YouTube only after a tap (faster pages, more privacy)
  document.querySelectorAll(".ytlite").forEach(function (b) {
    b.addEventListener("click", function () {
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + b.dataset.id + "?autoplay=1&rel=0";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen"; f.allowFullscreen = true;
      f.title = b.getAttribute("aria-label") || "video";
      b.innerHTML = ""; b.appendChild(f);
    }, { once: true });
  });

  // "Did this guide help you?" — sends the answer (guide, language, yes/no, optional note) to /api/feedback.
  // Nothing personal is sent. One answer per guide per browser.
  document.querySelectorAll(".feedback[data-guide]").forEach(function (wrap) {
    var key = "iq-fb-" + wrap.dataset.lang + "-" + wrap.dataset.guide, sent = false;
    function thanks() { wrap.innerHTML = "<strong></strong>"; wrap.firstChild.textContent = wrap.dataset.thanks; }
    function send(helpful, note, beacon) {
      if (sent) return; sent = true;
      try { localStorage.setItem(key, helpful); } catch (_) {}
      var data = JSON.stringify({ guide: wrap.dataset.guide, lang: wrap.dataset.lang, helpful: helpful, note: note || "" });
      if (beacon && navigator.sendBeacon) { navigator.sendBeacon("/api/feedback", new Blob([data], { type: "application/json" })); return; }
      fetch("/api/feedback", { method: "POST", headers: { "content-type": "application/json" }, body: data, keepalive: true }).catch(function () {});
    }
    try { if (localStorage.getItem(key)) { thanks(); return; } } catch (_) {}
    wrap.querySelectorAll("[data-helpful]").forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.dataset.helpful === "yes") { send("yes"); thanks(); return; }
        // "No": ask what was missing; the answer is sent with the note, or when the page is closed
        wrap.innerHTML = "";
        var q = document.createElement("strong"); q.textContent = wrap.dataset.noq;
        var ta = document.createElement("textarea"); ta.className = "fbnote"; ta.maxLength = 500; ta.rows = 3;
        var warn = document.createElement("small"); warn.className = "fbwarn"; warn.textContent = "🔒 " + wrap.dataset.warn;
        var btn = document.createElement("button"); btn.type = "button"; btn.className = "btn btn-main"; btn.textContent = wrap.dataset.send;
        btn.addEventListener("click", function () { send("no", ta.value); thanks(); });
        [q, ta, warn, btn].forEach(function (el) { wrap.appendChild(el); });
        ta.focus();
        window.addEventListener("pagehide", function () { send("no", ta.value, true); });
      });
    });
  });
})();
