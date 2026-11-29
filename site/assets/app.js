// Iqamly — small helpers: guide search and "did this help" buttons.
(function () {
  var lang = document.documentElement.lang || "en";

  // Search on the home page
  var box = document.getElementById("search");
  var list = document.getElementById("results");
  if (box && list) {
    var guides = [];
    fetch("/" + lang + "/guides.json").then(function (r) { return r.json(); }).then(function (d) { guides = d; });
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
        a.href = g.url;
        a.textContent = g.icon + "  " + g.title;
        li.appendChild(a);
        list.appendChild(li);
      });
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
