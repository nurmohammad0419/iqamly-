/* Iqamly driving computer-test simulator. Needs dtest-signs.js and dtest-q.js. Mounts on #dt. */
(function () {
  var root = document.getElementById("dt");
  // one engine for several tests: window.DTCFG picks the question bank, test size and texts
  var CFG = window.DTCFG || {}, BANK = window[CFG.bank || "DTQ"];
  if (!root || !BANK) return;
  var EXAM_N = CFG.n || 35, EXAM_MIN = CFG.min || 30, PASS_REPORTED = CFG.pass1 || 22, PASS_SAFE = CFG.pass2 || 26;
  var CATS = CFG.cats || [["sign", { bn: "শুধু ট্রাফিক সাইন", en: "Road signs only" }], ["rule", { bn: "শুধু নিয়ম", en: "Rules only" }]];
  var UI = {
    bn: {
      choose: "পরীক্ষার ভাষা বেছে নিন", practice: "অনুশীলন", practiceD: "প্রতিটা উত্তরের পর ঠিক-ভুল আর ব্যাখ্যা দেখুন",
      exam: "আসল পরীক্ষার মতো", examD: EXAM_N + "টা প্রশ্ন · " + EXAM_MIN + " মিনিট · শেষে ফলাফল",
      learn: "আগে শিখুন", learnD: "প্রতিটা প্রশ্ন সঠিক উত্তর আর ব্যাখ্যাসহ পড়ুন — তারপর অনুশীলন করুন",
      level: "লেভেল", lvAll: "সব লেভেল", lv1: "সহজ", lv2: "মাঝারি", lv3: "কঠিন", answer: "উত্তর:", learned: "শেখা শেষ! এবার অনুশীলন করুন।", practiceNow: "এবার অনুশীলন করুন",
      wrongs: "শুধু আগের ভুলগুলো", wrongsD: "যেগুলো ভুল করেছিলেন সেগুলো আবার", all: "সব প্রশ্ন", signs: "শুধু ট্রাফিক সাইন", rules: "শুধু নিয়ম",
      q: "প্রশ্ন", of: "/", next: "পরের প্রশ্ন →", prev: "← আগের", finish: "পরীক্ষা শেষ করুন", sure: "পরীক্ষা শেষ করবেন? উত্তর না দেওয়া প্রশ্ন ভুল ধরা হবে।",
      correct: "সঠিক!", wrong: "ভুল", right: "সঠিক উত্তর:", result: "ফলাফল", score: "সঠিক উত্তর", time: "সময় বাকি",
      ready: "দারুণ! আপনি আসল পরীক্ষার জন্য প্রস্তুত।", almost: "প্রায় হয়ে গেছে — ভুলগুলো আরেকবার দেখে নিন।", notyet: "আরও অনুশীলন দরকার। ভুলগুলো দেখে আবার চেষ্টা করুন।",
      passNote: "আসল পরীক্ষায় সাধারণত " + EXAM_N + "টার মধ্যে প্রায় " + PASS_REPORTED + "টা ঠিক লাগে বলে জানা যায় (স্কুলভেদে আলাদা হতে পারে)। নিরাপদ থাকতে " + PASS_SAFE + "+ লক্ষ্য রাখুন।",
      review: "ভুল উত্তরগুলো", again: "আবার পরীক্ষা দিন", home: "শুরুতে ফিরুন", done: "সব প্রশ্ন শেষ!", noWrong: "কোনো ভুল জমা নেই — আগে অনুশীলন বা পরীক্ষা দিন।",
      unanswered: "উত্তর দেননি", yours: "আপনার উত্তর:", timeup: "সময় শেষ!", lang: "English", progress: "অনুশীলন করা হয়েছে",
      note: "এই প্রশ্নগুলো সৌদি ট্রাফিক নিয়ম আর সাইন দেখে Iqamly নিজে লিখেছে — এগুলো আসল পরীক্ষার প্রশ্নব্যাংক নয়।"
    },
    en: {
      choose: "Choose the test language", practice: "Practice", practiceD: "See right or wrong and an explanation after each answer",
      exam: "Real test mode", examD: EXAM_N + " questions · " + EXAM_MIN + " minutes · result at the end",
      learn: "Learn first", learnD: "Read every question with its right answer and explanation — then practise",
      level: "Level", lvAll: "All levels", lv1: "Easy", lv2: "Medium", lv3: "Hard", answer: "Answer:", learned: "Done! Now practise.", practiceNow: "Practise now",
      wrongs: "My wrong answers only", wrongsD: "Try again the questions you got wrong", all: "All questions", signs: "Road signs only", rules: "Rules only",
      q: "Question", of: "of", next: "Next question →", prev: "← Back", finish: "Finish test", sure: "Finish the test? Unanswered questions count as wrong.",
      correct: "Correct!", wrong: "Wrong", right: "Right answer:", result: "Result", score: "Correct answers", time: "Time left",
      ready: "Great! You are ready for the real test.", almost: "Nearly there — go over your mistakes once more.", notyet: "More practice needed. Check your mistakes and try again.",
      passNote: "The real test is reported to need about " + PASS_REPORTED + " of " + EXAM_N + " correct (it can differ by school). Aim for " + PASS_SAFE + "+ to be safe.",
      review: "Your wrong answers", again: "Take the test again", home: "Back to start", done: "All questions done!", noWrong: "No saved mistakes yet — practise or take a test first.",
      unanswered: "Not answered", yours: "Your answer:", timeup: "Time is up!", lang: "বাংলা", progress: "Practised",
      note: "These questions were written by Iqamly from Saudi traffic rules and signs — they are not the official question bank."
    }
  };
  // Bangla UI texts use Bangla digits
  Object.keys(UI.bn).forEach(function (k) { UI.bn[k] = UI.bn[k].replace(/\d/g, function (d) { return "০১২৩৪৫৬৭৮৯"[d]; }); });
  ["bn", "en"].forEach(function (l) { var o = (CFG.ui || {})[l] || {}; for (var k in o) UI[l][k] = o[k]; });
  var LETTERS = ["A", "B", "C", "D"];
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem((CFG.bank || "dt") + "_" + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem((CFG.bank || "dt") + "_" + k, JSON.stringify(v)); } catch (e) {} }
  };
  var lang = store.get("lang", document.documentElement.lang === "bn" ? "bn" : "en");
  var Q = BANK.map(function (r, i) { return { id: i, cat: r[0], sign: r[1], q: { bn: r[2], en: r[3] }, o: r[4].map(function (p) { return { bn: p[0], en: p[1] }; }), x: { bn: r[5], en: r[6] }, lv: r[7] || 2 }; });
  var st = null, timer = null;
  function t(k) { return UI[lang][k]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function num(n) { return lang === "bn" ? String(n).replace(/\d/g, function (d) { return "০১২৩৪৫৬৭৮৯"[d]; }) : String(n); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function wrongSet() { return store.get("wrong", []); }
  function markWrong(id, isWrong) {
    var w = wrongSet().filter(function (x) { return x !== id; }); if (isWrong) w.push(id); store.set("wrong", w);
    var seen = store.get("seen", []); if (seen.indexOf(id) < 0) { seen.push(id); store.set("seen", seen); }
  }
  function item(q) { return { q: q, order: shuffle([0, 1, 2, 3]), pick: null }; }

  function start() {
    clearInterval(timer); st = null;
    var seen = store.get("seen", []).length;
    root.innerHTML = '<div class="dt-card dt-start">' +
      '<div class="dt-top"><b>' + esc(t("choose")) + '</b></div>' +
      '<div class="dt-langs"><button data-l="bn" class="' + (lang === "bn" ? "on" : "") + '">বাংলা</button><button data-l="en" class="' + (lang === "en" ? "on" : "") + '">English</button></div>' +
      '<button class="dt-mode" data-m="learn"><span>📖</span><b>' + esc(t("learn")) + "</b><small>" + esc(t("learnD")) + "</small></button>" +
      '<button class="dt-mode" data-m="practice"><span>📝</span><b>' + esc(t("practice")) + "</b><small>" + esc(t("practiceD")) + "</small></button>" +
      '<div class="dt-filter"><label><input type="radio" name="cat" value="all" checked> ' + esc(t("all")) + '</label>' + CATS.map(function (c) { return '<label><input type="radio" name="cat" value="' + c[0] + '"> ' + esc(c[1][lang]) + "</label>"; }).join("") + "</div>" +
      '<div class="dt-filter dt-lv"><b>' + esc(t("level")) + ':</b><label><input type="radio" name="lv" value="0" checked> ' + esc(t("lvAll")) + '</label><label><input type="radio" name="lv" value="1"> 🟢 ' + esc(t("lv1")) + '</label><label><input type="radio" name="lv" value="2"> 🟡 ' + esc(t("lv2")) + '</label><label><input type="radio" name="lv" value="3"> 🔴 ' + esc(t("lv3")) + "</label></div>" +
      '<button class="dt-mode" data-m="exam"><span>⏱️</span><b>' + esc(t("exam")) + "</b><small>" + esc(t("examD")) + "</small></button>" +
      '<button class="dt-mode" data-m="wrong"><span>🔁</span><b>' + esc(t("wrongs")) + " (" + num(wrongSet().length) + ")</b><small>" + esc(t("wrongsD")) + "</small></button>" +
      '<p class="dt-meta">' + esc(t("progress")) + ": " + num(seen) + " / " + num(Q.length) + "</p>" +
      '<p class="dt-note">' + esc(t("note")) + "</p></div>";
    root.querySelectorAll("[data-l]").forEach(function (b) { b.onclick = function () { lang = b.dataset.l; store.set("lang", lang); start(); }; });
    root.querySelectorAll("[data-m]").forEach(function (b) {
      b.onclick = function () {
        var m = b.dataset.m, cat = (root.querySelector("input[name=cat]:checked") || {}).value || "all";
        var lv = +((root.querySelector("input[name=lv]:checked") || {}).value || 0);
        if (m === "exam") return exam(cat);
        var pool = Q.filter(function (q) { return (cat === "all" || q.cat === cat) && (!lv || q.lv === lv); });
        if (m === "learn") { st = { mode: "learn", items: pool.slice().sort(function (a, b) { return a.lv - b.lv; }).map(item), i: 0 }; return learn(); }
        if (m === "wrong") { var w = wrongSet(); pool = Q.filter(function (q) { return w.indexOf(q.id) >= 0; }); if (!pool.length) return alertBox(t("noWrong")); }
        st = { mode: "practice", items: shuffle(pool).map(item), i: 0 }; show();
      };
    });
  }
  function alertBox(msg) { var p = document.createElement("p"); p.className = "dt-warn"; p.textContent = msg; root.querySelector(".dt-start").appendChild(p); }

  function pic(q, sm) {
    if (!q.sign) return "";
    if (q.sign.slice(0, 2) === "p:") return window.DTPIC && window.DTPIC[q.sign.slice(2)] ? '<div class="dt-sign ' + (sm || "") + '">' + window.DTPIC[q.sign.slice(2)] + "</div>" : "";
    if (q.sign.slice(0, 2) === "e:") return '<div class="dt-emo ' + (sm || "") + '">' + esc(q.sign.slice(2)) + "</div>";
    return window.DTSIGN ? '<div class="dt-sign ' + (sm || "") + '">' + window.DTSIGN(q.sign) + "</div>" : "";
  }
  function badge(q) { return '<span class="dt-lvb l' + q.lv + '">' + esc(t("lv" + q.lv)) + "</span>"; }

  function learn() {
    var it = st.items[st.i], q = it.q, last = st.i === st.items.length - 1;
    root.innerHTML = '<div class="dt-card">' +
      '<div class="dt-head"><span>' + "📖 " + num(st.i + 1) + " / " + num(st.items.length) + "</span>" + badge(q) +
      '<button class="dt-lang">' + esc(t("lang")) + "</button></div>" +
      '<div class="dt-bar"><i style="width:' + ((st.i + 1) / st.items.length * 100) + '%"></i></div>' +
      pic(q) +
      '<div class="dt-q">' + esc(q.q[lang]) + "</div>" +
      '<div class="dt-opt ok"><b>✓</b><span>' + esc(q.o[0][lang]) + "</span></div>" +
      '<div class="dt-fb ok">' + esc(q.x[lang]) + "</div>" +
      '<div class="dt-nav"><button class="dt-btn ghost" data-go="-1"' + (st.i ? "" : " disabled") + ">" + esc(t("prev")) + "</button>" +
      (last ? '<button class="dt-btn" data-prac="1">' + esc(t("practiceNow")) + "</button>" : '<button class="dt-btn" data-go="1">' + esc(t("next")) + "</button>") + "</div>" +
      '<button class="dt-link" data-home="1">' + esc(t("home")) + "</button></div>";
    var seen = store.get("seen", []); if (seen.indexOf(q.id) < 0) { seen.push(q.id); store.set("seen", seen); }
    root.querySelector(".dt-lang").onclick = function () { lang = lang === "bn" ? "en" : "bn"; store.set("lang", lang); learn(); };
    root.querySelectorAll("[data-go]").forEach(function (b) { b.onclick = function () { st.i += +b.dataset.go; learn(); window.scrollTo(0, root.offsetTop - 70); }; });
    var pr = root.querySelector("[data-prac]"); if (pr) pr.onclick = function () { st = { mode: "practice", items: shuffle(st.items.map(function (x) { return x.q; })).map(item), i: 0 }; show(); };
    root.querySelector("[data-home]").onclick = start;
  }

  function exam(cat) {
    var picked;
    // trade tests: the chosen trade plus the questions every trade gets (e.g. safety)
    if (CFG.bank) picked = shuffle(Q.filter(function (q) { return !cat || cat === "all" || q.cat === cat || q.cat === CFG.common; })).slice(0, EXAM_N);
    else {
      var signs = shuffle(Q.filter(function (q) { return q.cat === "sign"; })), rules = shuffle(Q.filter(function (q) { return q.cat === "rule"; }));
      var ns = Math.min(signs.length, Math.round(EXAM_N * 0.4)); picked = signs.slice(0, ns).concat(rules.slice(0, EXAM_N - ns));
    }
    st = { mode: "exam", cat: cat, items: shuffle(picked).map(item), i: 0, end: Date.now() + EXAM_MIN * 60000 };
    timer = setInterval(tick, 1000); show();
  }
  function tick() {
    if (!st || st.mode !== "exam") return clearInterval(timer);
    var left = Math.max(0, Math.round((st.end - Date.now()) / 1000)), el = root.querySelector(".dt-timer");
    if (el) { el.textContent = num(Math.floor(left / 60)) + ":" + num(("0" + left % 60).slice(-2)); el.classList.toggle("low", left < 120); }
    if (!left) { clearInterval(timer); results(true); }
  }

  function show() {
    var it = st.items[st.i], q = it.q, ex = st.mode === "exam", answered = it.pick !== null;
    var h = '<div class="dt-card">' +
      '<div class="dt-head"><span>' + esc(t("q")) + " " + num(st.i + 1) + " " + esc(t("of")) + " " + num(st.items.length) + "</span>" +
      (ex ? '<span class="dt-timer" title="' + esc(t("time")) + '"></span>' : badge(q)) +
      '<button class="dt-lang">' + esc(t("lang")) + "</button></div>" +
      '<div class="dt-bar"><i style="width:' + ((st.i + 1) / st.items.length * 100) + '%"></i></div>' +
      pic(q) +
      '<div class="dt-q">' + esc(q.q[lang]) + "</div><div class=\"dt-opts\">";
    it.order.forEach(function (oi, k) {
      var cls = "";
      if (ex) { if (it.pick === oi) cls = "sel"; }
      else if (answered) { if (oi === 0) cls = "ok"; else if (it.pick === oi) cls = "bad"; }
      h += '<button class="dt-opt ' + cls + '" data-o="' + oi + '"' + (!ex && answered ? " disabled" : "") + "><b>" + LETTERS[k] + "</b><span>" + esc(q.o[oi][lang]) + "</span></button>";
    });
    h += "</div>";
    if (!ex && answered) h += '<div class="dt-fb ' + (it.pick === 0 ? "ok" : "bad") + '"><b>' + esc(it.pick === 0 ? t("correct") : t("wrong")) + "</b> " + esc(q.x[lang]) + "</div>";
    h += '<div class="dt-nav">';
    if (ex) {
      h += '<button class="dt-btn ghost" data-go="-1"' + (st.i ? "" : " disabled") + ">" + esc(t("prev")) + "</button>";
      h += st.i < st.items.length - 1 ? '<button class="dt-btn" data-go="1">' + esc(t("next")) + "</button>" : '<button class="dt-btn fin" data-fin="1">' + esc(t("finish")) + "</button>";
    } else if (answered) {
      h += st.i < st.items.length - 1 ? '<button class="dt-btn" data-go="1">' + esc(t("next")) + "</button>" : '<button class="dt-btn" data-home="1">' + esc(t("done")) + " " + esc(t("home")) + "</button>";
    }
    h += "</div>";
    if (ex) {
      h += '<div class="dt-grid">' + st.items.map(function (x, k) { return '<button data-j="' + k + '" class="' + (k === st.i ? "cur " : "") + (x.pick !== null ? "done" : "") + '">' + num(k + 1) + "</button>"; }).join("") + "</div>";
      h += '<button class="dt-btn fin wide" data-fin="1">' + esc(t("finish")) + "</button>";
    } else h += '<button class="dt-link" data-home="1">' + esc(t("home")) + "</button>";
    root.innerHTML = h + "</div>";
    if (ex) tick();
    root.querySelector(".dt-lang").onclick = function () { lang = lang === "bn" ? "en" : "bn"; store.set("lang", lang); show(); };
    root.querySelectorAll("[data-o]").forEach(function (b) {
      b.onclick = function () {
        it.pick = +b.dataset.o;
        if (!ex) markWrong(q.id, it.pick !== 0);
        show();
      };
    });
    root.querySelectorAll("[data-go]").forEach(function (b) { b.onclick = function () { st.i += +b.dataset.go; show(); window.scrollTo(0, root.offsetTop - 70); }; });
    root.querySelectorAll("[data-j]").forEach(function (b) { b.onclick = function () { st.i = +b.dataset.j; show(); }; });
    root.querySelectorAll("[data-fin]").forEach(function (b) { b.onclick = function () { if (confirmFinish()) results(false); }; });
    root.querySelectorAll("[data-home]").forEach(function (b) { b.onclick = start; });
  }
  function confirmFinish() {
    var left = st.items.filter(function (x) { return x.pick === null; }).length;
    return !left || window.confirm(t("sure"));
  }

  function results(timeUp) {
    clearInterval(timer);
    var items = st.items, score = 0;
    items.forEach(function (it) { var ok = it.pick === 0; if (ok) score++; markWrong(it.q.id, !ok); });
    var cls = score >= PASS_SAFE ? "ok" : score >= PASS_REPORTED ? "mid" : "bad";
    var h = '<div class="dt-card dt-res">' + (timeUp ? '<p class="dt-warn">' + esc(t("timeup")) + "</p>" : "") +
      '<div class="dt-score ' + cls + '"><b>' + num(score) + " / " + num(items.length) + "</b><span>" + esc(t("score")) + "</span></div>" +
      '<p class="dt-verdict ' + cls + '">' + esc(cls === "ok" ? t("ready") : cls === "mid" ? t("almost") : t("notyet")) + "</p>" +
      '<p class="dt-meta">' + esc(t("passNote")) + "</p>" +
      '<div class="dt-nav"><button class="dt-btn" data-again="1">' + esc(t("again")) + '</button><button class="dt-btn ghost" data-home="1">' + esc(t("home")) + "</button></div>";
    var wrong = items.filter(function (it) { return it.pick !== 0; });
    if (wrong.length) {
      h += "<h3>" + esc(t("review")) + " (" + num(wrong.length) + ")</h3>";
      wrong.forEach(function (it) {
        var q = it.q;
        h += '<div class="dt-rev">' + pic(q, "sm") +
          '<div><p class="dt-q sm">' + esc(q.q[lang]) + "</p>" +
          '<p class="bad">' + esc(t("yours")) + " " + esc(it.pick === null ? t("unanswered") : q.o[it.pick][lang]) + "</p>" +
          '<p class="ok">' + esc(t("right")) + " " + esc(q.o[0][lang]) + "</p><p class=\"dt-meta\">" + esc(q.x[lang]) + "</p></div></div>";
      });
    }
    root.innerHTML = h + "</div>";
    var lastCat = st.cat; root.querySelector("[data-again]").onclick = function () { exam(lastCat); };
    root.querySelectorAll("[data-home]").forEach(function (b) { b.onclick = start; });
    window.scrollTo(0, root.offsetTop - 70);
  }
  start();
})();
