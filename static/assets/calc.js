// Iqamly money formulas from the Saudi Labor Law. Pure functions: the tool pages read the
// form, call these, and print the result. Tested by tests/calc.test.js (node --test tests/calc.test.js).
(function (root) {
  var DAY = 86400000;

  function utc(d) {
    var x = new Date(d);
    return isNaN(x) ? null : x;
  }

  // Years of service: whole years by anniversary, then the rest of the days / 365.
  function serviceYears(start, end) {
    var y = end.getUTCFullYear() - start.getUTCFullYear();
    var at = function (n) { return Date.UTC(start.getUTCFullYear() + n, start.getUTCMonth(), start.getUTCDate()); };
    if (at(y) > end.getTime()) y--;
    return y + (end.getTime() - at(y)) / DAY / 365;
  }

  // Art. 84: half a month's wage for each of the first 5 years, a full month's wage for each year after.
  function endOfService(o) {
    var w = +o.wage, s = utc(o.start), e = utc(o.end);
    if (!(w > 0) || !s || !e || e <= s) return null;
    var years = serviceYears(s, e);
    var full = w * (0.5 * Math.min(years, 5) + Math.max(years - 5, 0));
    if (o.reason !== "resign") return { years: years, full: full, pay: full, rule: null };
    // Art. 85 (resignation): under 2 years nothing; 2 to not more than 5 years one third;
    // more than 5 and under 10 years two thirds; 10 years or more the full award.
    var rule = years < 2 ? "zero" : years <= 5 ? "third" : years < 10 ? "twoThirds" : "full";
    var part = { zero: 0, third: 1 / 3, twoThirds: 2 / 3, full: 1 }[rule];
    return { years: years, full: full, pay: full * part, rule: rule };
  }

  // Art. 107: each overtime hour pays the hourly wage plus 50% of the basic hourly wage.
  // A month is counted as 30 days of hoursPerDay hours.
  function overtimePay(o) {
    var b = +o.basic, w = +o.total, hd = +o.hoursPerDay, h = +o.hours;
    if (!(b > 0) || !(w > 0) || !(hd > 0) || !(h > 0)) return null;
    var monthHours = 30 * hd, perHour = w / monthHours + 0.5 * (b / monthHours);
    return { perHour: perHour, pay: perHour * h };
  }

  // Art. 109: 21 days of paid leave a year, 30 days after 5 years with the same employer.
  // One day's pay = monthly wage / 30.
  function leaveSalary(o) {
    var w = +o.wage, y = +o.years || 0, d = Math.floor(+o.days) || (y >= 5 ? 30 : 21);
    if (!(w > 0)) return null;
    var daily = w / 30;
    return { days: d, daily: daily, pay: daily * d };
  }

  var IqCalc = { endOfService: endOfService, overtimePay: overtimePay, leaveSalary: leaveSalary };
  if (typeof module !== "undefined" && module.exports) module.exports = IqCalc;
  else root.IqCalc = IqCalc;
})(this);
