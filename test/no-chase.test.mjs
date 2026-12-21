import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const N = createRequire(import.meta.url)('../no-chase/fill.js');
const c = JSON.parse(readFileSync(new URL('../no-chase/content.json', import.meta.url)));
const v = { business: 'Bright Side', me: 'Dana', phone: '(513) 555-0123', notice: '72', fee: 'the full price', wait: '20', due: 'the day of the clean', pay: 'Venmo or cash', lateDays: '5' };
const o = { team: false, free: true, card: false };
const all = (val, opt) => N.texts(c, val, opt).map((t) => N.plain(t.p));

test('the late-cancel text always matches the notice and fee in the policy', () => {
  for (const notice of ['24', '48', '72']) {
    const x = { ...v, notice };
    assert.ok(N.policyText(c, x, o).includes(`at least ${notice} hours' notice`));
    assert.ok(all(x, o)[5].includes(`less than ${notice} hours' notice are charged the full price`));
  }
});
test('there are 10 texts, and one is for a late payment', () => {
  assert.equal(c.texts.length, 10);
  assert.ok(all(v, o).some((t) => t.includes('is still open')));
});
test('a finished policy has no blanks and no leftover codes', () => {
  for (const team of [true, false]) for (const free of [true, false]) for (const card of [true, false]) {
    const t = N.policyText(c, v, { team, free, card }) + all({ ...v, '[Name]': 'Karen' }, { team }).join(' ');
    assert.ok(!/[{}<>|]/.test(t), t);
    assert.ok(!/\[/.test(N.policyText(c, v, { team, free, card })));
    assert.equal(t.includes('one free late cancel'), free); assert.equal(t.includes('card on file'), card);
  }
});
test('solo says I, a team says we', () => {
  const solo = N.policyText(c, v, o) + all(v, o).join(' '); const team = N.policyText(c, v, { ...o, team: true }) + all(v, { team: true }).join(' ');
  assert.ok(!/\b(us|we'll|we're)\b/i.test(solo)); assert.ok(!/\b(I|I'll|I'm|me|my|mine)\b/.test(team), team);
});
test('typed words are shown as words, never as page code', () => {
  assert.ok(!N.policyHtml(c, { ...v, business: '<img src=x>' }, o).includes('<img'));
});
