// Builds /real-pay (the price grader): one page per trade, plus one page per
// trade and grade so a shared link shows that grade as its preview picture.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join } from 'node:path';

const SITE = 'https://getjoblock.com';

export function buildRealPay({ root, out, render }) {
  const dir = join(root, 'real-pay');
  const read = (f) => readFileSync(join(dir, f), 'utf8').trim();
  const data = JSON.parse(read('data.json'));
  const RealPay = createRequire(import.meta.url)(join(dir, 'calc.js'));
  const template = read('page.html');
  const slugs = Object.keys(data.trades);
  const an = (s) => (/^[aeiou]|^HVAC/i.test(s) ? 'an ' : 'a ') + s;
  const usd = (c) => '$' + (c / 100).toLocaleString('en-US');

  function page({ slug, path, canonical, title, ogTitle, ogImage, shared = '' }) {
    const t = data.trades[slug];
    const material = t.supplies.toLowerCase();
    const target = RealPay.target(t.wage);
    const rows = t.table.map((h) => [h, RealPay.priceFor({ ...t.ex, hours: h }, target, data.mileage.centsPerMile)]);
    const max = rows.at(-1)[1];
    const fill = {
      TITLE: title, DESC: `Free price grader. Type in one ${t.unit} and see what you really made an hour after driving, miles and ${material}, and what to charge next time. No sign-up.`,
      CANONICAL: SITE + canonical, URL: SITE + path, OG_TITLE: ogTitle, OG_IMAGE: ogImage,
      UNIT: t.unit, UNITS_CAP: t.units[0].toUpperCase() + t.units.slice(1), ASK: t.ask, SHARED: shared, SLUG: slug,
      TRADES: slugs.map((s) => `<a href="/real-pay/${s}/" data-t="${s}"${s === slug ? ' aria-current="true"' : ''}>${data.trades[s].label}</a>`).join(''),
      NEEDS: `What ${an(t.unit)} needs to cost for a B`,
      TABLE_NOTE: `For ${t.ex.driveMin} minutes and ${t.ex.miles} miles of driving, plus $${t.ex.supplies} in ${material}. Pays at least $${target} an hour.`,
      TABLE: rows.map(([h, p]) => `<div><span>${h} ${h === 1 ? 'hour' : 'hours'}</span><b style="width:${Math.round(p / max * 100)}%">${usd(p)}</b></div>`).join(''),
      WAGE_LINE: `$${t.wage.toFixed(2)} an hour for ${an(t.worker)}.`,
      WAGE_SRC: data.wageSource, MILE_SRC: data.mileage.source, CPM: data.mileage.centsPerMile, CHECKED: data.checked,
    };
    let html = template.replace(/@@([A-Z_]+)@@/g, (m, k) => (k in fill ? fill[k] : m))
      .replace('/*@@PAGE_CSS@@*/', () => read('page.css'))
      .replace('/*@@CALC@@*/', () => read('calc.js'))
      .replace('/*@@DATA@@*/', () => JSON.stringify(data))
      .replace('/*@@PAGE_JS@@*/', () => read('page.js'));
    html = render(html);
    const left = html.match(/@@[A-Z_:/]+@@/);
    if (left) throw new Error(`Unfilled ${left[0]} in ${path}`);
    mkdirSync(join(out, path), { recursive: true });
    writeFileSync(join(out, path, 'index.html'), html);
  }

  page({ slug: 'house-cleaning', path: '/real-pay/', canonical: '/real-pay/', title: 'What did you really make? Free price grader | JobLock', ogTitle: 'What did you really make on your last job?', ogImage: 'start' });
  for (const slug of slugs) {
    const t = data.trades[slug];
    const canonical = `/real-pay/${slug}/`;
    page({ slug, path: canonical, canonical, title: `${t.label} price grader: what did you really make? | JobLock`, ogTitle: `What did you really make on your last ${t.unit}?`, ogImage: 'start' });
    for (const [g] of RealPay.SCALE) {
      const G = (g === 'a' || g === 'f' ? 'an ' : 'a ') + g.toUpperCase();
      page({ slug, path: `${canonical}${g}/`, canonical, title: `${t.label} price grader | JobLock`, ogTitle: `Their price got ${G}. What would yours get?`, ogImage: `${slug}-${g}`, shared: `<p class="rp-shared">Their price got ${G}. Grade yours.</p>` });
    }
  }
  return slugs.map((s) => `/real-pay/${s}/`);
}
