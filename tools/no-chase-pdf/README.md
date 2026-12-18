# No-Chase Client Policy PDF

`src/no-chase-policy/JobLock-No-Chase-Client-Policy.pdf` is 4 pages, all made by
`make_pdf.py` from one HTML page printed by Chromium (Playwright), in Inter:

1. The policy, with blue blanks to fill in. Rebuilt in HTML in Dec 2026 to match the original printed page.
2. "The texts that back it up": texts 1–5.
3. Texts 6–10.
4. "Tired of sending these yourself?" with Shoshanna's quote, the disclosure, the brand line and a
   "Start free at getjoblock.com" button that links to https://getjoblock.com/house-cleaning/.

```sh
python3 tools/no-chase-pdf/make_pdf.py src/no-chase-policy/JobLock-No-Chase-Client-Policy.pdf
```

`src/no-chase-policy/policy-preview.webp` (the page preview and share image) is page 1 at 110 dpi,
resized to 935 × 1210 and saved as WebP at quality 82:

```sh
pdftoppm -r 110 -f 1 -l 1 -png src/no-chase-policy/JobLock-No-Chase-Client-Policy.pdf /tmp/prev
```
