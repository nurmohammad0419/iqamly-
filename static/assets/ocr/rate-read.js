// Finds the company, currency, rate and fee in the text of a money-app screenshot (used on the private /studio/rates page).
// A number counts as a rate only if it is close to today's market rate, so clock times, balances and phone numbers are ignored.
// Pure functions, tested in tests/rate-read.test.js.
(function (root) {
  var NEAR = 0.08;   // app rates sit within a few percent of the market rate
  var MAX_FEE = 100;
  var ALIASES = [
    ["Western Union", /western\s*union|\bwu\b/i], ["Moneygram", /money\s*gram/i],
    ["STC Bank", /\bstc\b/i], ["Al Rajhi Tahweel", /tahweel|rajhi/i], ["urpay", /\bur\s*pay\b/i], ["Enjaz", /enjaz|albilad/i],
    ["Barq", /\bbarq\b/i], ["Mobily Pay", /mobily/i], ["Friendi Pay", /friendi/i], ["tiqmo", /tiqmo/i],
    ["SNB QuickPay", /quick\s*pay|\bsnb\b|alahli/i], ["Telemoney (ANB)", /tele\s*money|\banb\b/i], ["Fawri (AlJazira)", /fawri|jazira/i],
    ["Alinma Express", /alinma/i], ["Riyad Bank", /riyad\s*bank/i], ["D360", /\bd\s?360\b/i], ["SAB", /\bsab\b/i]
  ];
  var CODES = { BDT: /BDT|taka|bangla/i, INR: /INR|india|rupee/i, PKR: /PKR|pakistan/i, NPR: /NPR|nepal/i };

  function clean(s) {
    return String(s || "")
      .replace(/[٠-٩]/g, function (c) { return c.charCodeAt(0) - 0x660; }).replace(/٫/g, ".").replace(/٬/g, ",");
  }

  // every number on a line, but not clock times, dates or percentages
  function numbers(line) {
    var out = [], re = /\d[\d,]*(?:\.\d+)?/g, m;
    while ((m = re.exec(line))) {
      var before = line.charAt(m.index - 1), after = line.charAt(m.index + m[0].length);
      if (/[:\/\d.]/.test(before) || /[:\/%]/.test(after)) continue;
      var raw = m[0].replace(/,+$/, "");
      if (/^\d{1,2},\d{2,4}$/.test(raw) && !/^\d{1,2},\d{3}$/.test(raw)) raw = raw.replace(",", ".");   // 33,07 = 33.07
      out.push({ v: parseFloat(raw.replace(/,/g, "")), dec: (raw.split(".")[1] || "").length });
    }
    return out;
  }

  function named(text) { var a = ALIASES.filter(function (x) { return x[1].test(text); })[0]; return a ? a[0] : ""; }

  // the site shows the fee with VAT: add a VAT line that stands on its own ("Fees: 15" + "VAT: 2.25" = 17.25).
  // VAT is 15% of the fee; a number that does not fit was misread (the riyal sign can look like a digit), so the fee stays empty
  function withVat(fee, lines) {
    var v = fee > 0 && lines.filter(function (l) { return /^\W*VAT\b/i.test(l); })[0];
    if (!v) return fee;
    return numbers(v).some(function (n) { return Math.abs(n.v - fee * 0.15) < 0.02; }) ? Math.round(fee * 115) / 100 : null;
  }

  // One screenshot with a list of companies (urpay: "Select Service Provider"): one result per card, top to bottom.
  // lines: [{text, bbox:{x0,y0,x1,y1}}]; colour(box) gives {hue, share} of the logo left of the text, for logos without a name.
  // Returns [] when the picture is not such a list. A company that is not certain is left empty for the person to choose.
  function readList(lines, market, colour) {
    lines = lines.map(function (l) { return { text: clean(l.text).trim(), bbox: l.bbox }; }).sort(function (a, b) { return a.bbox.y0 - b.bbox.y0; });
    var urpay = lines.some(function (l) { return /select service provider/i.test(l.text); }), cards = [];
    lines.forEach(function (l, i) {
      var m = l.text.match(/1\s*=\s*(\d[\d.,]*)/), n = m && numbers(m[1])[0];
      if (!n) return;
      var c = Object.keys(CODES).filter(function (k) { return market && market[k] > 0 && n.dec && Math.abs(n.v / market[k] - 1) <= NEAR; })[0];
      if (c) cards.push({ at: i, currency: c, rate: n.v });
    });
    if (cards.length < 2) return [];
    return cards.map(function (k, j) {
      var line = lines[k.at], h = line.bbox.y1 - line.bbox.y0;
      var above = lines.slice(j ? cards[j - 1].at + 1 : 0, k.at).filter(function (l) { return line.bbox.y0 - l.bbox.y0 < h * 5; });
      var below = lines.slice(k.at + 1, j + 1 < cards.length ? cards[j + 1].at : lines.length).filter(function (l) { return l.bbox.y1 - line.bbox.y1 < h * 4; });
      var sum = above.filter(function (l) { return CODES[k.currency].test(l.text) && numbers(l.text).length; }).pop();
      var total = sum ? numbers(sum.text).pop().v : 0, sent = total / k.rate;
      var top = sum ? sum.bbox.y0 : line.bbox.y0 - h * 3, bottom = below.length ? below[below.length - 1].bbox.y1 : line.bbox.y1;
      var who = named(above.concat(below).map(function (l) { return l.text; }).join("\n"));
      if (!who && urpay && colour) {
        var col = colour({ x0: line.bbox.x0 * 0.4, y0: top - h * 0.5, x1: line.bbox.x0 - 6, y1: line.bbox.y0 + h * 0.5 });
        if (col && col.share > 0.2) who = col.hue >= 40 && col.hue <= 65 ? "Western Union" : col.hue >= 345 || col.hue <= 12 ? "Moneygram"
          : col.hue >= 190 && col.hue <= 220 ? "Ur Pay Transfast" : "";
      }
      var fl = below.filter(function (l) { return /\b(fees?|charges?)\b/i.test(l.text); })[0], fee = null;
      if (fl) fee = /\bfree\b/i.test(fl.text) ? 0 : (numbers(fl.text).filter(function (n) { return n.v < MAX_FEE; })[0] || { v: null }).v;
      return {
        provider: who, currency: k.currency, rate: k.rate, fee: withVat(fee, below.map(function (l) { return l.text; })),
        // the amount received divided by the rate must be a whole number of riyals; if not, a digit was misread
        unsure: !(total > 0) || Math.abs(sent - Math.round(sent)) > 0.02,
        box: { y0: top - h, y1: bottom + h }
      };
    });
  }

  function read(text, market) {
    var lines = clean(text).split(/\n+/).map(function (l) { return l.trim(); }).filter(Boolean), all = lines.join("\n");
    var found = [];
    lines.forEach(function (line, i) {
      var near = line + " " + (lines[i - 1] || "");
      numbers(line).forEach(function (n) {
        Object.keys(CODES).forEach(function (c) {
          if (!(market && market[c] > 0) || !n.dec || Math.abs(n.v / market[c] - 1) > NEAR) return;
          var s = Math.min(n.dec, 4);
          if (/\b1(\.0+)?\s*(SAR|riyal|﷼)/i.test(line)) s += 6;
          if (/rate|exchange|fx/i.test(near)) s += 4;
          if (CODES[c].test(line)) s += 3; else if (CODES[c].test(all)) s += 1;
          if (/fee|charge|vat|total|balance/i.test(line)) s -= 5;
          found.push({ currency: c, rate: n.v, score: s });
        });
      });
    });
    found.sort(function (a, b) { return b.score - a.score; });
    var best = found[0] || null, fee = null;
    for (var i = 0; i < lines.length && fee === null; i++) {
      if (!/\b(fees?|charges?)\b/i.test(lines[i])) continue;
      if (/\bfree\b|no fee|zero fee/i.test(lines[i]) || /^free$/i.test(lines[i + 1] || "")) { fee = 0; break; }
      var ns = numbers(lines[i]);
      if (!ns.length && lines[i + 1]) ns = numbers(lines[i + 1]);
      for (var k = 0; k < ns.length; k++) if (ns[k].v < MAX_FEE && !(best && ns[k].v === best.rate)) { fee = ns[k].v; break; }
    }
    fee = withVat(fee, lines);
    return {
      provider: named(all), currency: best ? best.currency : "", rate: best ? best.rate : null, fee: fee,
      // another, different rate for the same currency was seen (an old or offer rate): the person should look
      unsure: !!best && found.some(function (f) { return f.currency === best.currency && Math.abs(f.rate - best.rate) > 0.005; })
    };
  }

  var api = { read: read, readList: readList, numbers: numbers };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.RateRead = api;
})(typeof self !== "undefined" ? self : this);
