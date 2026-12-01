# Videos

Not published by the site build (only `src/` is). Upload or link them where they're used.

## joblock-trade-contractors.mp4

Vertical 1080×1920, about 51 seconds, captions burned in, with voiceover. Follows the JobLock messaging guide: the contractor is the hero, and the pains run no-shows and late cancellations, then slow payment, then missed calls. Each screen holds through its line plus about 2 seconds, with slow (0.8 s) crossfades.

| # | Time | Caption | Voice line |
|---|---|---|---|
| 1 | 0:00 | Stop driving to empty houses. / No-shows, missed calls and slow pay cost you every week. JobLock fixes all three from your phone. | Stop driving to empty houses. No-shows, missed calls and slow pay cost you every week. JobLock fixes all three, right from your phone. |
| 2 | 0:10 | Customers show up, or tell you early. / A reminder goes out the day before. They reply C to confirm or R to reschedule, so you can fill the slot. | A reminder goes out the day before. They reply C to confirm, or R to reschedule, so you can fill the slot. |
| 3 | 0:19 | Get paid from the driveway. / Send the invoice before you leave. Card, Venmo, Zelle or check. | Send the invoice before you leave the driveway. Card, Venmo, Zelle, or check. |
| 4 | 0:26 | Never lose a job to a missed call. / Can't pick up? JobLock texts them back, even when you're in the attic. | Can't pick up? JobLock texts them back, even when you're in the attic. |
| 5 | 0:32 | Set up in 10 minutes on your phone. / No computer, no training. | Set it up on your phone, in about ten minutes. No computer, no training. |
| 6 | 0:38 | Solo · $39/mo · Have a crew? Text Rohit. · Try JobLock free for 14 days. No card needed. · getjoblock.com | Solo is thirty-nine dollars a month. Have a crew? Text Rohit. Try JobLock free for fourteen days, no card needed. getjoblock dot com. |

"10 minutes" is the real number: the 3 Production businesses that finished quick setup took 2, 6 and 9 minutes from sign-up (checked Dec 1, 2026).

**The voice is AI-generated**, not a person: Supertonic 3 (code MIT, from Supertone), male voice M5, described by its makers as "warm and quiet-spoken, with a natural storytelling style". It's one of the two deepest male voices in the model, read at 0.95× speed. Each sentence is generated separately and joined with short pauses. The two questions ("Can't pick up?", "Have a crew?") are generated 8 times each, keeping the take whose last word rises most, so they sound like questions. The end-card lines appear as the voice says them.

### Rebuild

`tools/video-recut/`:
1. Voice: download `sherpa-onnx-supertonic-3-tts-int8-2026-05-11` from the sherpa-onnx `tts-models` release, set `SUPERTONIC_DIR`, and run `python3 make_vo.py` (writes `raw1.wav`…`raw6.wav`; the spelling "Venn-moe, Zell" makes it say Venmo and Zelle clearly). Normalize each into `voice/l<n>.wav` with ffmpeg (`highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=7`, 48 kHz stereo).
2. `python3 caps.py caps`, then `python3 caps.py 12.0` for the end card frames.
3. `python3 assemble2.py <the earlier 55-second video> voice`.

Needs `sherpa-onnx` 2.x, `soundfile`, `librosa`, Playwright with Chromium, ffmpeg and the Inter font.
