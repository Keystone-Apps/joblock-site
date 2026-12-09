# App screen mockups

The site's screenshots are rebuilt from the JobLock app's production markup
(`production` branch, 1afb5b1) with made-up demo data, because the pre-prod
demo account has no realistic data. Class names and on-screen words are copied
from the components named in `gen.py`.

To rebuild: compile the app's CSS (`globals.css` + `theme-compat.css` + `floating-action-hierarchy.css`, Tailwind
4 with `@source "./screens"`) into `screens/app.css`, then run
`python3 gen.py && python3 capture.py`. Copy `out/*-vN.webp` to `src/shots/`
and update `src/shots/shots.json`. Bump the `-vN` when a screen changes.

Music lessons and house cleaning shots: `gen_trades.py` and `capture_trades.py`,
built from the app's `production` branch (94baef7) with each trade's words.
Compile the CSS the same way, then run `python3 gen_trades.py && python3 capture_trades.py`.
Staging can't send or store texts, so these can't be taken from a real account yet.
