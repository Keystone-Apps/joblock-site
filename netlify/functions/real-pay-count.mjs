// Counts what happens on /real-pay: opened, graded, shared, text (tapped the text button), trial.
// Stores only the event, trade, grade and channel (which link they came
// from). No prices, no IP address, no cookie.
//
// GET with ?key=STATS_KEY returns the totals. The number to watch is
// fromSharePct: the share of graded prices that came from a shared link.
import { getStore } from '@netlify/blobs';
import { createHash, randomUUID, timingSafeEqual } from 'node:crypto';

const EVENTS = ['opened', 'graded', 'shared', 'text', 'trial'];
const TRADES = ['house-cleaning', 'hvac', 'plumbing', 'electrical', 'handyman', 'painting', 'landscaping', 'carpentry'];
const GRADES = ['a', 'b', 'c', 'd', 'f', '-'];
const CHANNELS = ['share', 'fb', 'dm', 'coach', 'video', 'other'];
const same = (a, b) => timingSafeEqual(createHash('sha256').update(a).digest(), createHash('sha256').update(b).digest());
const reply = (status, body) => new Response(body ? JSON.stringify(body) : null, { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });

export async function handle(req, store, statsKey) {
  if (req.method === 'GET') {
    if (!statsKey || !same(new URL(req.url).searchParams.get('key') || '', statsKey)) return reply(404);
    const totals = {}; const byTrade = {}; const byChannel = {};
    let graded = 0; let fromShare = 0;
    for await (const page of store.list({ prefix: 'v1/', paginate: true })) {
      for (const { key } of page.blobs) {
        const [, , e, t, g, c] = key.split('/');
        totals[e] = (totals[e] || 0) + 1;
        byChannel[c] ??= {}; byChannel[c][e] = (byChannel[c][e] || 0) + 1;
        if (e !== 'graded') continue;
        graded += 1; if (c === 'share') fromShare += 1;
        byTrade[t] ??= {}; byTrade[t][g] = (byTrade[t][g] || 0) + 1;
      }
    }
    return reply(200, { totals, fromSharePct: graded ? Math.round(fromShare / graded * 100) : null, byChannel, gradesByTrade: byTrade });
  }
  if (req.method !== 'POST') return reply(405);
  if (req.headers.get('origin') !== 'https://getjoblock.com') return reply(403);
  const raw = await req.text();
  if (raw.length > 200) return reply(413);
  let b;
  try { b = JSON.parse(raw); } catch { return reply(400); }
  if (!b || !EVENTS.includes(b.e) || !TRADES.includes(b.t) || !GRADES.includes(b.g) || !CHANNELS.includes(b.c)) return reply(400);
  // One record per event, so two at the same moment can't overwrite each other.
  await store.set(`v1/${new Date().toISOString().slice(0, 10)}/${b.e}/${b.t}/${b.g}/${b.c}/${randomUUID()}`, '1');
  return reply(204);
}

export default (req) => handle(req, getStore('real-pay'), process.env.STATS_KEY);
export const config = { rateLimit: { windowLimit: 30, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
