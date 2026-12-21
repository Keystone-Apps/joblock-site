import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { createRequire } from 'node:module';
const R = createRequire(import.meta.url)('../real-pay/calc.js');
const data = JSON.parse(readFileSync(new URL('../real-pay/data.json', import.meta.url)));

test('a $110 cleaning, checked by hand', () => {
  // 110 - 6 supplies - 20 mi x 0.76 = 88.80; less 7.0648% = 82.53; over 3.75 h = 22.01
  const r = R.check({ charge: 110, hours: 3, driveMin: 45, miles: 20, supplies: 6 }, 17.07, 76);
  assert.equal(r.costs.miles, 1520); assert.equal(r.tax, 627); assert.equal(r.keep, 8253);
  assert.equal(r.hourly, 2201); assert.equal(r.grade, 'c');
});
test('losing money: no tax, a negative rate, an F', () => {
  const r = R.check({ charge: 10, hours: 2, supplies: 50 }, 17.07, 76);
  assert.equal(r.tax, 0); assert.equal(r.keep, -4000); assert.equal(r.hourly, -2000); assert.equal(r.grade, 'f');
});
test('monthly bills are split over the month, and helpers and fees count', () => {
  const r = R.check({ charge: 200, hours: 2, monthly: 300, perMonth: 40, helper: 50, fees: 6.4 }, 20, 76);
  assert.equal(r.spent, 750 + 5000 + 640);
});
test('a crew is graded on everyone\'s hours, not the owner\'s 15 minutes', () => {
  // (300 - 12) less 7.0648% = 267.65, over 6.25 hours = 42.82; keeps 117.65 after paying 150
  const r = R.check({ charge: 300, hours: 0.25, helper: 150, helperHours: 6, supplies: 12 }, 17.07, 76);
  assert.equal(r.hourly, 4282); assert.equal(r.keep, 11765);
  const low = R.check({ charge: 120, hours: 0.25, helper: 90, helperHours: 6, supplies: 12 }, 17.07, 76);
  assert.equal(low.grade, 'f');
});
test('the price table drives to a 24-hour job on 3 days', () => {
  const t = data.trades.painting; const row = R.table(t, 76).find(([h]) => h === 24);
  assert.equal(row[1], R.priceFor({ hours: 24, driveMin: t.ex.driveMin * 3, miles: t.ex.miles * 3, supplies: t.ex.supplies }, R.target(t.wage), 76));
});
test('each grade starts exactly at its line', () => {
  for (const [g, m] of [['a', 2], ['b', 1.5], ['c', 1.25], ['d', 1]]) {
    assert.equal(R.grade(2000 * m, 20), g); assert.notEqual(R.grade(2000 * m - 1, 20), g);
  }
});
for (const [slug, t] of Object.entries(data.trades)) {
  test(`${slug}: the suggested price earns a B, and $5 less misses the target`, () => {
    const target = R.target(t.wage);
    for (const hours of [0.5, ...t.table, 37]) for (const extra of [{}, { helper: 80, monthly: 450, perMonth: 30, adminMin: 20 }, { helper: 80, helperHours: 5 }]) {
      const i = { ...t.ex, ...extra, hours };
      const price = R.priceFor(i, target, 76);
      const at = R.check({ ...i, charge: price / 100 }, t.wage, 76);
      assert.ok(['a', 'b'].includes(at.grade), `${hours}h ${at.hourly}`);
      assert.ok(at.hourly >= target * 100);
      const less = R.check({ ...i, charge: price / 100 - 5 }, t.wage, 76); // compare before rounding to a cent
      assert.ok(less.keep * 60 / less.mins < target * 100);
    }
  });
  test(`${slug}: every shared grade has a page and a picture (run the build first)`, () => {
    for (const g of 'abcdf') {
      const html = readFileSync(new URL(`../dist/real-pay/${slug}/${g}/index.html`, import.meta.url), 'utf8');
      assert.ok(html.includes(`/real-pay/og/${slug}-${g}.png`));
      assert.ok(existsSync(new URL(`../dist/real-pay/og/${slug}-${g}.png`, import.meta.url)));
      assert.ok(!html.includes('@@'));
    }
  });
}
