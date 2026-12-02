# Videos

Not published by the site build (only `src/` is). Upload or link them where they're used.

## joblock-trade-contractors.mp4

Vertical 1080×1920, **62.5 seconds**, captions burned in, with voiceover. Follows the JobLock messaging guide: the contractor is the hero, and the pains run no-shows and late cancellations, then slow payment, then missed calls. Then two Crew-day scenes (extra work, receipts), setup, and the price. Each screen holds through its line plus a pause, with slow (0.8 s) crossfades.

| # | Time | Caption | Voice line |
|---|---|---|---|
| 1 | 0:00 | Stop driving to empty houses. / No-shows, missed calls and slow pay cost you every week. JobLock fixes all three from your phone. | Stop driving to empty houses. No-shows, missed calls and slow pay cost you every week. JobLock fixes all three, right from your phone. |
| 2 | 0:10 | Customers show up, or tell you early. / A reminder goes out the day before. They reply C to confirm or R to reschedule, so you can fill the slot. | A reminder goes out the day before. They just reply C to confirm, or R to reschedule, so you can fill the slot. |
| 3 | 0:18 | Get paid from the driveway. / Send the invoice before you leave. Card, Venmo, Zelle or check. | Send the invoice before you leave the driveway. Card, Venmo, Zelle, or check. |
| 4 | 0:24 | Never lose a job to a missed call. / Can't pick up? JobLock texts them back, even when you're in the attic. | Can't pick up? JobLock texts them back, even when you're in the attic. |
| 5 | 0:29 | **New:** Extra work, approved in writing. / Your customer taps Approve before you start. | Found more to fix? Send the extra work and the price. Your customer approves it on their phone, before you start. |
| 6 | 0:39 | **New:** Snap the receipt. / See what's left on the job. / *Crew plan* | Snap the receipt at the supply store. JobLock shows what's left on the job. |
| 7 | 0:47 | Set up in 10 minutes on your phone. / No computer, no training. | Set it up on your phone, in about ten minutes. No computer, no training. |
| 8 | 0:51 | **New end card:** Solo $39/mo · Crew $79/mo · Try JobLock free for 14 days. No card needed. · getjoblock.com | Solo is thirty-nine dollars a month. Crew is seventy-nine. Try JobLock free for fourteen days. No card needed. getjoblock dot com. |

Scenes 1–4 and 7 are unchanged from the 47-second cut (Dec 1). "Have a crew? Text Rohit." is gone from the end card now that the site shows Crew (Rohit, Dec 2, 2026).

**What the new scenes show** (all names, numbers and the business are made up):
- **Extra work** (Davis Heating & Air, customer Linda Park): the contractor fills "What's the extra work?" (Replace the bulging run capacitor.) and Price (before tax) $165.00, taps Send for approval, then Share link. On Linda's phone: the approval page with the price ($165.00 + $11.55 tax = $176.55), New job total $149.00 → $325.55, Your name, the checkbox "I have reviewed the added scope and price." and Approve. Back in the contractor's app: "… · $176.55 · Approved" and "Added $176.55 to Linda's invoice."
- **Receipts** (customer Tom Becker, water heater swap): Add receipt, the phone camera on a Tri-County Supply receipt ($174.21 + $12.19 tax = $186.40), the "Receipt added to this job." sheet with Amount (optional) 186.40 and Done. The money card then shows Invoiced $1,240.00 · Receipts $186.40 · Left after receipts $1,053.60.

Screens are built from the app's own markup and CSS (`JobChangeOrders.tsx`, `PublicChangeOrder.tsx`, `JobMarginSummary.tsx`, `JobReceiptCapture.tsx`, staging branch, Dec 2, 2026) with demo data, in Inter to match the other scenes.

"10 minutes" is the real number: the 3 Production businesses that finished quick setup took 2, 6 and 9 minutes from sign-up (checked Dec 1, 2026).

**The voice is AI-generated**, not a person: Supertonic 3 (code MIT, from Supertone), male voice M2, "deep and sturdy, calm and serious". Rohit picked it by ear from six samples (Dec 1, 2026). Each sentence is generated separately and joined with short pauses. Questions get 8 takes, keeping the one whose last word rises most. When no take rises ("Can't pick up?"), `qrise.py` adds a gentle 4-semitone rise to the last word. Two small spoken changes help it pronounce the lines: "They just reply C" (it said "replace" otherwise), and "get job lock dot com". The end-card lines appear as the voice says them.

### Rebuild

`tools/video-recut/`:
1. Voice for scenes 1–4 and 7 is already in the 47-second cut. New lines: download `sherpa-onnx-supertonic-3-tts-int8-2026-05-11` from the sherpa-onnx `tts-models` release, set `SUPERTONIC_DIR`, run `python3 make_vo_new.py` (writes `new1.wav`…`new3.wav`), and normalize each into `voice/n<n>.wav` with ffmpeg (`highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=7`, 48 kHz stereo).
2. App CSS for the new screens: copy the app's `globals.css`, `theme-compat.css` and `floating-action-hierarchy.css` next to `screens/`, change `@import "tailwindcss";` to `@import "tailwindcss" source(none);`, and run `npx @tailwindcss/cli@4 -i screens/app-entry.css -o app.css` (needs `tailwindcss-animate`).
3. Scenes: `python3 scene.py screens/extra.html 10.5 frames_b "Extra work, approved in writing." "Your customer taps Approve before you start." "" "On Linda's phone|5.45|7.85"` and `python3 scene.py screens/receipt.html 8.5 frames_a "Snap the receipt." "See what's left on the job." "Crew plan"`.
4. End card: `python3 caps_end2.py 11.2` (writes `end/`).
5. `python3 assemble3.py <the 47-second cut> frames_b frames_a end voice`.

The 47-second cut is the previous version of this file in git history. Needs `sherpa-onnx` 2.x, `soundfile`, `librosa`, `pyworld`, Playwright with Chromium, ffmpeg and the Inter font.
