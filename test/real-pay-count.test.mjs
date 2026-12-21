import test from 'node:test';
import assert from 'node:assert/strict';
import { handle } from '../netlify/functions/real-pay-count.mjs';
const store = () => { const m = []; return { m, set: async (k) => { m.push(k); }, list: async function* () { yield { blobs: m.map((key) => ({ key })) }; } }; };
const post = (b, origin = 'https://getjoblock.com') => new Request('https://getjoblock.com/x', { method: 'POST', headers: { origin }, body: typeof b === 'string' ? b : JSON.stringify(b) });
const ev = (o) => ({ e: 'graded', t: 'hvac', g: 'c', c: 'fb', ...o });
const get = (k) => new Request('https://getjoblock.com/x' + (k ? '?key=' + k : ''));

test('counts valid events and reports each channel', async () => {
  const s = store();
  for (const o of [{}, { c: 'share' }, { g: 'f' }, { t: 'house-cleaning' }, { e: 'shared' }, { t: 'house-cleaning', e: 'text' }]) assert.equal((await handle(post(ev(o)), s, 'k')).status, 204);
  const r = await (await handle(get('k'), s, 'k')).json();
  assert.deepEqual(r, { totals: { graded: 4, shared: 1, text: 1 }, fromSharePct: 25, byChannel: { fb: { graded: 3, shared: 1, text: 1 }, share: { graded: 1 } }, gradesByTrade: { hvac: { c: 2, f: 1 }, 'house-cleaning': { c: 1 } } });
});
test('refuses anything else and stores nothing', async () => {
  const s = store();
  for (const b of ['nope', 'null', ev({ t: '../x' }), ev({ g: 'z' }), ev({ c: 'x/y' }), ev({ e: 'x' }), 'x'.repeat(201)]) assert.ok((await handle(post(b), s, 'k')).status >= 400);
  assert.equal((await handle(post(ev({}), 'https://evil.example'), s, 'k')).status, 403);
  assert.equal(s.m.length, 0);
});
test('totals stay hidden without the key, or when no key is set', async () => {
  for (const [q, k] of [['', 'k'], ['bad', 'k'], ['x', undefined], ['', undefined]]) assert.equal((await handle(get(q), store(), k)).status, 404);
});
