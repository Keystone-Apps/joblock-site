# App screen mockups

The site's screenshots are rebuilt from the JobLock app's production markup
(`production` branch, 1afb5b1) with made-up demo data, because the pre-prod
demo account has no realistic data. Class names and on-screen words are copied
from the components named in `gen.py`.

To rebuild: compile the app's CSS (`globals.css` + `theme-compat.css` + `floating-action-hierarchy.css`, Tailwind
4 with `@source "./screens"`) into `screens/app.css`, then run
`python3 gen.py && python3 capture.py`. Copy `out/*-vN.webp` to `src/shots/`
and update `src/shots/shots.json`. Bump the `-vN` when a screen changes.
