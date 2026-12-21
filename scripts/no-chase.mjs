// Fills src/no-chase-policy/index.html from no-chase/. The PDF is made from the
// same content.json (tools/no-chase-pdf), so the page and PDF can't disagree.
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join } from 'node:path';

export function fillNoChase(html, root) {
  if (!html.includes('@@NC_')) return html;
  const dir = join(root, 'no-chase');
  const NoChase = createRequire(import.meta.url)(join(dir, 'fill.js'));
  const content = JSON.parse(readFileSync(join(dir, 'content.json'), 'utf8'));
  const v = { notice: '48', fee: '50% of the price', wait: '15', due: 'the day of the clean', pay: 'Venmo, Zelle or cash', lateDays: '3' };
  const o = { team: false, free: true, card: false };
  const texts = NoChase.texts(content, v, o).map((t) => `<li><h3>${t.h}</h3><p class="msg">${NoChase.html(t.p)}</p></li>`).join('');
  return html
    .replace('@@NC_POLICY@@', () => NoChase.policyHtml(content, v, o))
    .replace('@@NC_TEXTS@@', () => texts)
    .replace('/*@@NC_FILL@@*/', () => readFileSync(join(dir, 'fill.js'), 'utf8').trim())
    .replace('/*@@NC_CONTENT@@*/', () => JSON.stringify(content).replaceAll('<', '\\u003c'))
    .replace('/*@@NC_PAGE@@*/', () => readFileSync(join(dir, 'page.js'), 'utf8').trim());
}
