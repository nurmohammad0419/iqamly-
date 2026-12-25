const test = require("node:test"), assert = require("node:assert");
const { read, readList } = require("../static/assets/ocr/rate-read.js");
const M = { BDT: 33.32, INR: 24.79, PKR: 73.74, NPR: 39.66 };

test("rate, fee and company from a normal transfer screen", () => {
  const r = read("9:41 100%\nurpay\nExchange rate\n1 SAR = 33.0650 BDT\nTransfer fee 17.25 SAR\nTotal 1,017.25 SAR", M);
  assert.deepStrictEqual(r, { provider: "urpay", currency: "BDT", rate: 33.065, fee: 17.25, unsure: false });
});
test("clock time, date and balance are not a rate", () => {
  const r = read("33:12\n24/12/2026\nBalance 3,332.00 SAR\nSend money", M);
  assert.strictEqual(r.rate, null); assert.strictEqual(r.currency, "");
});
test("currency follows from the number when no code is shown", () => {
  assert.strictEqual(read("Rate 73.24", M).currency, "PKR");
  assert.strictEqual(read("Rate 24.55", M).currency, "INR");
  assert.strictEqual(read("Rate 39.10", M).currency, "NPR");
});
test("Arabic digits and decimal comma", () => {
  assert.strictEqual(read("١ SAR = ٣٣٫٠٧ BDT", M).rate, 33.07);
  assert.strictEqual(read("1 SAR = 33,07 BDT", M).rate, 33.07);
});
test("free transfer is fee 0; fee on the next line is read", () => {
  assert.strictEqual(read("1 SAR = 33.11 BDT\nFees: Free", M).fee, 0);
  assert.strictEqual(read("1 SAR = 33.11 BDT\nFees\nFree", M).fee, 0);
  assert.strictEqual(read("1 SAR = 33.11 BDT\nFee\n11.50 SAR", M).fee, 11.5);
});
test("two different rates are flagged, the '1 SAR =' one wins", () => {
  const r = read("Special 33.90\n1 SAR = 33.20 BDT", M);
  assert.strictEqual(r.rate, 33.2); assert.strictEqual(r.unsure, true);
});
test("no market rate: nothing is guessed", () => assert.strictEqual(read("1 SAR = 33.20 BDT", null).rate, null));

// the lines as they were really read from urpay's "Select Service Provider" screen, 25 Dec 2026
const L = (text, x0, y0, x1, y1) => ({ text, bbox: { x0, y0, x1, y1 } });
const URPAY = [
  L("Select Service Provider", 51, 359, 898, 418), L("BDT - Account Deposit", 52, 456, 534, 498),
  L("ne 3,306.64 BDT", 103, 678, 667, 737), L("tahweel alrajhi", 103, 727, 209, 743), L("J 1 =33.06645BDT", 246, 762, 580, 792),
  L("Fees: #15", 249, 802, 414, 832), L("VAT: Jt 2.25", 248, 842, 438, 872),
  L("3,315.39 BDT", 249, 1073, 653, 1131), L("J 1 =33.15392BDT", 246, 1156, 572, 1186), L("Fees: #15", 249, 1196, 414, 1226), L("VAT: Jt 2.25", 248, 1236, 438, 1266),
  L("3,325.54 BDT", 249, 1466, 661, 1525), L("#1 = 33.2554 BDT", 246, 1550, 556, 1580), L("Fees: #15", 249, 1590, 414, 1620), L("VAT: Jt 2.25", 248, 1630, 438, 1660),
  L("3,324.01 BDT", 249, 1860, 654, 1919), L("J 1 =33.24010 BDT", 246, 1944, 574, 1974), L("Fees: #15", 249, 1984, 414, 2014), L("VAT: Jt 2.25", 248, 2024, 438, 2054),
  L("Done", 248, 2352, 368, 2389), L("Cancel", 1003, 258, 1127, 287)];
const logo = (b) => (b.y0 < 900 ? { hue: 200, share: 0.08 } : b.y0 < 1300 ? { hue: 50, share: 0.6 } : b.y0 < 1700 ? { hue: 203, share: 0.4 } : { hue: 358, share: 0.6 });
const short = (r) => r.map((x) => [x.provider, x.rate, x.fee, x.unsure]);

test("a list of four companies gives four rates, fee with VAT", () => {
  assert.deepStrictEqual(short(readList(URPAY, M, logo)), [["Al Rajhi Tahweel", 33.06645, 17.25, false], ["Western Union", 33.15392, 17.25, false],
    ["Ur Pay Transfast", 33.2554, 17.25, false], ["Moneygram", 33.2401, 17.25, false]]);
});
test("an unknown logo leaves the company empty", () => {
  assert.strictEqual(readList(URPAY, M, () => ({ hue: 120, share: 0.6 }))[3].provider, "");
});
test("a misread rate digit is flagged by the amount received; a misread VAT leaves the fee empty", () => {
  const bad = URPAY.map((l) => (l.text === "#1 = 33.2554 BDT" ? { ...l, text: "#1 = 33.5554 BDT" } : l.bbox.y0 === 2024 ? { ...l, text: "VAT: 42.25" } : l));
  const r = readList(bad, M, logo);
  assert.strictEqual(r[2].unsure, true); assert.strictEqual(r[3].fee, null); assert.strictEqual(r[3].rate, 33.2401);
});
test("a normal one-company screen is not a list", () => assert.deepStrictEqual(readList([L("1 SAR = 33.07 BDT", 0, 0, 9, 9)], M, logo), []));
