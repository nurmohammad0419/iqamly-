const test = require("node:test"), assert = require("node:assert");
const { read } = require("../static/assets/ocr/rate-read.js");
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
