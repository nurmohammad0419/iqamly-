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
    var who = ALIASES.filter(function (a) { return a[1].test(all); })[0];
    return {
      provider: who ? who[0] : "", currency: best ? best.currency : "", rate: best ? best.rate : null, fee: fee,
      // another, different rate for the same currency was seen (an old or offer rate): the person should look
      unsure: !!best && found.some(function (f) { return f.currency === best.currency && Math.abs(f.rate - best.rate) > 0.005; })
    };
  }

  var api = { read: read, numbers: numbers };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.RateRead = api;
})(typeof self !== "undefined" ? self : this);
