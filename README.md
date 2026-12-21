# joblock-site

The small public site at **getjoblock.com**: a home page for contractors, `/investors` for landlords and rehabbers, and a thank-you page. The JobLock app itself lives at **app.getjoblock.com** (separate repo, Vercel).

- Plain HTML and CSS, no framework. `scripts/build.mjs` inlines the shared CSS and JS and fills in settings. No `npm install` needed.
- Hosted on Netlify. Forms use Netlify Forms.
- `src/_redirects` sends every old app path on getjoblock.com to app.getjoblock.com, keeping the rest of the address.
- `src/sw.js` removes the old app's offline worker from browsers that used the app at getjoblock.com.

## Build and look at it

```sh
node scripts/build.mjs         # writes dist/
cd dist && python3 -m http.server 8765
```

## Settings (Netlify › Site configuration › Environment variables)

| Setting | What it does |
|---|---|
| `TWILIO_PHONE_NUMBER` | The Keystone texting number, like `+15135550123`. Shown as (513) 555-0123 in the footer. |
| `SHOW_TEXT_LINE` | Set to `true` to show "Text me at …". Leave unset until texts to that number reach Rohit (app spec 12, Part B). Until then the footer says "Use the form". |
| `TERMS_URL`, `PRIVACY_URL` | Footer Terms and Privacy links. Default to keystoneapps.co/terms and keystoneapps.co/privacy-policy. |
| `PREVIEW_PLACEHOLDERS` | `true` shows gray boxes where screenshots are missing. Otherwise a benefit without a screenshot shows its words only. |
| `LEGAL_PROXY` | Pages that carriers or Google checked at an exact getjoblock.com address and must keep it, as `/terms=https://source/terms,/privacy=https://source/privacy`. Served in place, not redirected. |

A setting change takes effect on the next deploy (Deploys › Trigger deploy).

## Screenshots

Put each screenshot in `src/shots/` and list it in `src/shots/shots.json`:

```json
{ "no-shows": { "file": "no-shows-v1.webp", "width": 780, "height": 1380 } }
```

Ids: `no-shows`, `missed-calls`, `extra-work`, `invoice-paid`, `messages`, `inv-on-my-way`, `inv-approve`, `inv-portal`. A missing one shows a gray box. Give a changed screenshot a new file name (`-v2`), since screenshots are cached for a year.

## No-Chase Client Policy (`/no-chase-policy`)

A cleaner fills in her rules once, and the policy and 10 texts fill themselves in. No sign-up. The email form lower down is optional.

- The words live once in `no-chase/content.json`. The page and the PDF both use it, so after a change also remake the PDF (`tools/no-chase-pdf/README.md`).
- `no-chase/fill.js` fills the words, `no-chase/page.js` runs the page. Tests: `node scripts/build.mjs && node --test test/*.test.mjs`.

## Form entries

Netlify › Forms. Two forms: `early-access` (contractors) and `launch-notify` (investors). Email alerts: Forms › Form notifications › Add notification › Email.

## Convention QR

`python3 scripts/make-qr.py` makes `convention/joblock-investors-qr.png`, a phone-screen image pointing to `https://getjoblock.com/investors?src=phone`.

## Price grader (`/real-pay`)

A free tool: type in one job, see real pay per hour, a grade and what to charge next time. It has no sign-up and sends no prices anywhere.

- Wages, the IRS mileage rate and trade words: `real-pay/data.json`. **Update `mileage` each January, and `wage` and `top` (top 10% pay) each May.** Update `checked` too.
- The math: `real-pay/calc.js`. Tests: `node scripts/build.mjs && node --test test/*.test.mjs`.
- Page: `real-pay/page.html`, `page.css`, `page.js`. `scripts/real-pay.mjs` makes a page per trade, and one per grade so a shared link shows that grade.
- Preview pictures: `python3 tools/real-pay/make-og.py` after adding a trade.

Counting: `netlify/functions/real-pay-count.mjs` keeps anonymous totals in Netlify Blobs. Set `STATS_KEY` in Netlify, then open `/.netlify/functions/real-pay-count?key=…`. Watch `fromSharePct`.

Use a different link for each channel, so the totals show which one works:

| Channel | Link |
|---|---|
| Facebook groups | `https://getjoblock.com/real-pay/house-cleaning/?src=fb` |
| DMs | `https://getjoblock.com/real-pay/house-cleaning/?src=dm` |
| Coaches | `https://getjoblock.com/real-pay/house-cleaning/?src=coach` |
| Videos | `https://getjoblock.com/real-pay/house-cleaning/?src=video` |

The grader's own share buttons use `share`. Anything else counts as `other`.
