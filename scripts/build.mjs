// Builds the static site from src/ into dist/. No dependencies.
//
// Settings (Netlify › Site configuration › Environment variables):
//   TWILIO_PHONE_NUMBER  Keystone texting number, E.164 (+15135550123)
//   SHOW_TEXT_LINE       "true" to show "Text me at …" in the footer. Leave
//                        unset until texts to that number reach Rohit
//                        (app spec 12, Part B). Until then the footer says
//                        "Use the form".
//   TERMS_URL            Where the footer "Terms" link goes
//   PRIVACY_URL          Where the footer "Privacy" link goes
//   LEGAL_PROXY          Pages registered with carriers that must keep their
//                        exact getjoblock.com address, as
//                        "/path=https://source,/path2=https://source2".
//                        Each is served in place (not redirected).
import { readFileSync, writeFileSync, mkdirSync, rmSync, cpSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, dirname, relative } from 'node:path';
import { fillNoChase } from './no-chase.mjs';
import { fileURLToPath } from 'node:url';
import { buildRealPay } from './real-pay.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const src = join(root, 'src');
const out = join(root, 'dist');
const env = process.env;
const warnings = [];

const css = readFileSync(join(src, 'site.css'), 'utf8').trim();
const js = readFileSync(join(src, 'site.js'), 'utf8').trim();
const shotsFile = join(src, 'shots', 'shots.json');
const shots = existsSync(shotsFile) ? JSON.parse(readFileSync(shotsFile, 'utf8')) : {};

function formatPhone(e164) {
  const d = (e164 || '').replace(/\D/g, '');
  const ten = d.length === 11 && d.startsWith('1') ? d.slice(1) : d;
  return ten.length === 10 ? `(${ten.slice(0, 3)}) ${ten.slice(3, 6)}-${ten.slice(6)}` : null;
}

const phone = env.TWILIO_PHONE_NUMBER || '';
const phoneDisplay = formatPhone(phone);
const showText = env.SHOW_TEXT_LINE === 'true' && Boolean(phoneDisplay);
if (env.SHOW_TEXT_LINE === 'true' && !phoneDisplay) warnings.push('SHOW_TEXT_LINE is true but TWILIO_PHONE_NUMBER is missing or not a US number; showing "Use the form" instead.');
// JobLock's Terms and Privacy live on the Keystone Apps site.
const termsUrl = env.TERMS_URL || 'https://keystoneapps.co/terms';
const privacyUrl = env.PRIVACY_URL || 'https://keystoneapps.co/privacy-policy';

function shotHtml(id, alt, eager) {
  const s = shots[id];
  if (!s) {
    // No screenshot yet: show the words alone rather than an empty box.
    // PREVIEW_PLACEHOLDERS=true shows gray boxes, to see where shots go.
    warnings.push(`Screenshot "${id}" missing; ${env.PREVIEW_PLACEHOLDERS === 'true' ? 'showing a gray box' : 'left out'}.`);
    return env.PREVIEW_PLACEHOLDERS === 'true'
      ? `<div class="shot shot-ph" role="img" aria-label="${alt}">Screenshot coming: ${alt}</div>`
      : '';
  }
  return `<figure class="shot"><img src="/shots/${s.file}" width="${s.width}" height="${s.height}" alt="${alt}" ${eager ? 'fetchpriority="high"' : 'loading="lazy"'} decoding="async"></figure>`;
}

function render(html) {
  let first = true;
  html = fillNoChase(html, root)
    .replace('/*@@SITE_CSS@@*/', css)
    .replace('/*@@SITE_JS@@*/', js)
    .replace(/<!--@@SHOT:([a-z0-9-]+)\|([^@]+)@@-->/g, (_, id, alt) => { const h = shotHtml(id, alt, first); first = false; return h; })
    .replaceAll('@@TERMS_URL@@', termsUrl)
    .replaceAll('@@PRIVACY_URL@@', privacyUrl);
  if (showText) {
    html = html.replace(/<!--@@NO_TEXT_LINE@@-->[\s\S]*?<!--@@\/NO_TEXT_LINE@@-->/g, '')
      .replaceAll('@@PHONE_E164@@', phone).replaceAll('@@PHONE_DISPLAY@@', phoneDisplay);
  } else {
    html = html.replace(/<!--@@TEXT_LINE@@-->[\s\S]*?<!--@@\/TEXT_LINE@@-->/g, '');
  }
  return html.replace(/<!--@@\/?(NO_)?TEXT_LINE@@-->/g, '');
}

function legalRules() {
  const pairs = (env.LEGAL_PROXY || '').split(',').map((p) => p.trim()).filter(Boolean);
  return pairs.map((p) => {
    const [path, target] = p.split('=');
    if (!path?.startsWith('/') || !/^https:\/\//.test(target || '')) throw new Error(`LEGAL_PROXY entry is not "/path=https://…": ${p}`);
    return `${path.padEnd(22)} ${target.padEnd(46)} 200!`;
  }).join('\n');
}

// Empty dist/ but keep the folder itself, so a local preview server keeps working.
if (existsSync(out)) for (const n of readdirSync(out)) rmSync(join(out, n), { recursive: true, force: true });
mkdirSync(out, { recursive: true });

function walk(dir) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    const rel = relative(src, p);
    if (statSync(p).isDirectory()) { walk(p); continue; }
    if (['site.css', 'site.js', join('shots', 'shots.json')].includes(rel)) continue;
    const dest = join(out, rel);
    mkdirSync(dirname(dest), { recursive: true });
    if (name.endsWith('.html')) writeFileSync(dest, render(readFileSync(p, 'utf8')));
    else if (name === '_redirects') writeFileSync(dest, readFileSync(p, 'utf8').replace('#@@LEGAL_RULES@@', legalRules() || '# (none set)'));
    else cpSync(p, dest);
  }
}
walk(src);
buildRealPay({ root, out, render });

for (const w of warnings) console.warn('⚠ ' + w);
console.log(`Built dist/ — text line ${showText ? 'ON' : 'OFF'}, ${Object.keys(shots).length} screenshots.`);
