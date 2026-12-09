# No-Chase Client Policy PDF

`src/no-chase-policy/JobLock-No-Chase-Client-Policy.pdf` is 4 pages:

1. The policy. This page is the original Chromium-printed page from the first PDF (Dec 2026), copied as-is so its wording never changes.
2. "The texts that back it up": texts 1–5.
3. Texts 6–10.
4. "Tired of sending these yourself?" with Shoshana's quote, the disclosure and the brand line.

Pages 2–4 are an HTML page printed by Chromium (Playwright), in Inter, the same way the original was made.

```sh
python3 tools/no-chase-pdf/make_texts_pages.py /tmp/texts-pages.pdf
git show 1e8db32:src/no-chase-policy/JobLock-No-Chase-Client-Policy.pdf > /tmp/original.pdf
python3 tools/no-chase-pdf/merge.py /tmp/original.pdf /tmp/texts-pages.pdf src/no-chase-policy/JobLock-No-Chase-Client-Policy.pdf
```

`merge.py` takes page 1 from the first file, so running it on the current 4-page PDF also works.
