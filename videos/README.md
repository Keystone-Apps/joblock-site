# Videos

Not published by the site build (only `src/` is). Upload or link them where they're used.

## joblock-trade-contractors.mp4

Vertical 1080×1920, about 47 seconds, captions burned in, with voiceover. Follows the JobLock messaging guide: the contractor is the hero, and the pains run no-shows and late cancellations, then slow payment, then missed calls. Each screen holds through its line plus about 2 seconds, with slow (0.8 s) crossfades.

| # | Time | Caption | Voice line |
|---|---|---|---|
| 1 | 0:00 | Stop driving to empty houses. / No-shows, missed calls and slow pay cost you every week. JobLock fixes all three from your phone. | Stop driving to empty houses. No-shows, missed calls and slow pay cost you every week. JobLock fixes all three, right from your phone. |
| 2 | 0:10 | Customers show up, or tell you early. / A reminder goes out the day before. They reply C to confirm or R to reschedule, so you can fill the slot. | A reminder goes out the day before. They just reply C to confirm, or R to reschedule, so you can fill the slot. |
| 3 | 0:18 | Get paid from the driveway. / Send the invoice before you leave. Card, Venmo, Zelle or check. | Send the invoice before you leave the driveway. Card, Venmo, Zelle, or check. |
| 4 | 0:24 | Never lose a job to a missed call. / Can't pick up? JobLock texts them back, even when you're in the attic. | Can't pick up? JobLock texts them back, even when you're in the attic. |
| 5 | 0:30 | Set up in 10 minutes on your phone. / No computer, no training. | Set it up on your phone, in about ten minutes. No computer, no training. |
| 6 | 0:35 | Solo · $39/mo · Have a crew? Text Rohit. · Try JobLock free for 14 days. No card needed. · getjoblock.com | Solo is thirty-nine dollars a month. Have a crew? Text Rohit. Try JobLock free for fourteen days. No card needed. getjoblock dot com. |

"10 minutes" is the real number: the 3 Production businesses that finished quick setup took 2, 6 and 9 minutes from sign-up (checked Dec 1, 2026).

**The voice is AI-generated**, not a person: Supertonic 3 (code MIT, from Supertone), male voice M2, "deep and sturdy, calm and serious". Rohit picked it by ear from six samples (Dec 1, 2026). Each sentence is generated separately and joined with short pauses. Questions get 8 takes, keeping the one whose last word rises most. When no take rises ("Can't pick up?"), `qrise.py` adds a gentle 4-semitone rise to the last word. Two small spoken changes help it pronounce the lines: "They just reply C" (it said "replace" otherwise), and "get job lock dot com". The end-card lines appear as the voice says them.

### Rebuild

`tools/video-recut/`:
1. Voice: download `sherpa-onnx-supertonic-3-tts-int8-2026-05-11` from the sherpa-onnx `tts-models` release, set `SUPERTONIC_DIR`, and run `python3 make_vo.py` (writes `raw1.wav`…`raw6.wav`; the spelling "Venn-moe, Zell" makes it say Venmo and Zelle clearly). Normalize each into `voice/l<n>.wav` with ffmpeg (`highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=7`, 48 kHz stereo).
2. `python3 caps.py caps`, then `python3 caps.py 11.2` for the end card frames.
3. `python3 assemble2.py <the earlier 55-second video> voice`.

Needs `sherpa-onnx` 2.x, `soundfile`, `librosa`, `pyworld`, Playwright with Chromium, ffmpeg and the Inter font.
