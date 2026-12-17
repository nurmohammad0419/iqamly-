// Run: node --test tests/
// Expected values are worked by hand from the Saudi Labor Law, not from the code.
const test = require("node:test");
const assert = require("node:assert/strict");
const { endOfService, overtimePay, leaveSalary } = require("../static/assets/calc.js");

const near = (actual, expected) => assert.ok(Math.abs(actual - expected) < 0.01, `${actual} != ${expected}`);

test("Art. 84: contract ends after 3 years -> half a month's wage per year", () => {
  near(endOfService({ wage: 3000, start: "2020-01-01", end: "2023-01-01", reason: "end" }).pay, 4500);
});

test("Art. 84: after 5 years each extra year counts a full month's wage", () => {
  // 5 x 0.5 x 4000 + 3 x 4000 = 22000
  near(endOfService({ wage: 4000, start: "2015-01-01", end: "2023-01-01", reason: "end" }).pay, 22000);
});

test("Art. 85: resigning before 2 years gives nothing", () => {
  assert.equal(endOfService({ wage: 3000, start: "2022-01-01", end: "2023-07-01", reason: "resign" }).pay, 0);
});

test("Art. 85: resigning after 2 to 5 years gives one third", () => {
  const r = endOfService({ wage: 3000, start: "2020-01-01", end: "2023-01-01", reason: "resign" });
  near(r.full, 4500);
  near(r.pay, 1500);
});

test("Art. 85: resigning on the 5-year anniversary is still 'not more than five years' -> one third", () => {
  // full = 5 x 0.5 x 6000 = 15000; one third = 5000
  near(endOfService({ wage: 6000, start: "2018-03-01", end: "2023-03-01", reason: "resign" }).pay, 5000);
});

test("Art. 85: resigning after 5 to 10 years gives two thirds", () => {
  // full = 7500 + 2 x 3000 = 13500; two thirds = 9000
  near(endOfService({ wage: 3000, start: "2016-01-01", end: "2023-01-01", reason: "resign" }).pay, 9000);
});

test("Art. 85: resigning after 10 years or more gives the full award", () => {
  // full = 5 x 0.5 x 2000 + 5 x 2000 = 15000
  near(endOfService({ wage: 2000, start: "2013-01-01", end: "2023-01-01", reason: "resign" }).pay, 15000);
});

test("end-of-service: an end date before the start date is not calculated", () => {
  assert.equal(endOfService({ wage: 3000, start: "2023-01-01", end: "2022-01-01", reason: "end" }), null);
});

test("Art. 107: overtime hour = hourly wage + 50% of the basic hourly wage", () => {
  // 30 days x 8 h = 240 h; 3000/240 = 12.5; 2000/240 x 0.5 = 4.1667; per hour 16.6667; 10 h = 166.67
  const r = overtimePay({ basic: 2000, total: 3000, hoursPerDay: 8, hours: 10 });
  near(r.perHour, 16.6667);
  near(r.pay, 166.67);
});

test("overtime: zero hours is not calculated", () => {
  assert.equal(overtimePay({ basic: 2000, total: 3000, hoursPerDay: 8, hours: 0 }), null);
});

test("Art. 109: 21 days of leave before 5 years, paid at monthly wage / 30 a day", () => {
  const r = leaveSalary({ wage: 3000, years: 3 });
  assert.equal(r.days, 21);
  near(r.daily, 100);
  near(r.pay, 2100);
});

test("Art. 109: 30 days of leave after 5 years with the same employer", () => {
  const r = leaveSalary({ wage: 3000, years: 6 });
  assert.equal(r.days, 30);
  near(r.pay, 3000);
});

test("leave salary: days typed in by the worker win over the default", () => {
  near(leaveSalary({ wage: 3000, years: 3, days: 25 }).pay, 2500);
});
