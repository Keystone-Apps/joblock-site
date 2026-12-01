# Videos

Not published by the site build (only `src/` is). Upload or link them where they're used.

## joblock-trade-contractors.mp4

Vertical 1080×1920, about 52 seconds, captions burned in, with voiceover. Follows the JobLock messaging guide: the contractor is the hero, and the pains run no-shows and late cancellations, then slow payment, then missed calls. Each screen holds through its line plus about 2 seconds, with slow (0.8 s) crossfades.

| # | Time | Caption | Voice line |
|---|---|---|---|
| 1 | 0:00 | Stop driving to empty houses. / No-shows, missed calls and slow pay cost you every week. JobLock fixes all three from your phone. | Stop driving to empty houses. No-shows, missed calls and slow pay cost you every week. JobLock fixes all three, right from your phone. |
| 2 | 0:11 | Customers show up, or tell you early. / A reminder goes out the day before. They reply C to confirm or R to reschedule, so you can fill the slot. | A reminder goes out the day before. They reply C to confirm, or R to reschedule, so you can fill the slot. |
| 3 | 0:20 | Get paid from the driveway. / Send the invoice before you leave. Card, Venmo, Zelle or check. | Send the invoice before you leave the driveway. Card, Venmo, Zelle, or check. |
| 4 | 0:27 | Never lose a job to a missed call. / Can't pick up? JobLock texts them back, even when you're in the attic. | Can't pick up? JobLock texts them back, even when you're in the attic. |
| 5 | 0:33 | Set up in 10 minutes on your phone. / No computer, no training. | Set it up on your phone, in about ten minutes. No computer, no training. |
| 6 | 0:40 | Solo · $39/mo · Have a crew? Text Rohit. · Try JobLock free for 14 days. No card needed. · getjoblock.com | Solo is thirty-nine dollars a month. Have a crew? Text Rohit. Try JobLock free for fourteen days, no card needed. getjoblock dot com. |

"10 minutes" is the real number: the 3 Production businesses that finished quick setup took 2, 6 and 9 minutes from sign-up (checked Dec 1, 2026).

**The voice is AI-generated**, not a person: Kokoro v1.0 (open model, Apache 2.0) voice `am_michael`, the clearest American male voice in it, read at 0.9× speed and lowered one semitone for an older, relaxed sound. The end-card lines appear as the voice says them.

### Rebuild

`tools/video-recut/`:
1. Voice: download `kokoro-multi-lang-v1_0` from the sherpa-onnx `tts-models` release, set `KOKORO_DIR`, add `venmo`, `zelle`, `rohit` and `minutes` to its US lexicon, and run `tts.py "<line>" 16 0.9 raw<n>.wav` for each line. Lower each by one semitone and normalize loudness with ffmpeg (`asetrate=24000*0.944,aresample=48000,atempo=1.0593,loudnorm=I=-16`) into `voice/l1.wav`…`voice/l6.wav`.
2. `python3 caps.py caps`, then `python3 caps.py 12.1` for the end card frames.
3. `python3 assemble2.py <the earlier 55-second video>`.

Needs `sherpa-onnx`, `soundfile`, Playwright with Chromium, ffmpeg and the Inter font.
