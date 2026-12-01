# Videos

Not published by the site build (only `src/` is). Upload or link them where they're used.

## joblock-trade-contractors.mp4

Vertical 1080×1920, about 31 seconds, captions burned in, with Rohit's voiceover. Follows the JobLock messaging guide: the contractor is the hero, and the pains run no-shows and late cancellations, then slow payment, then missed calls.

| # | Time | Caption | Voice line |
|---|---|---|---|
| 1 | 0:00 | Stop driving to empty houses. / No-shows, missed calls and slow pay cost you every week. JobLock fixes all three from your phone. | No-shows, missed calls, slow pay. JobLock fixes all three. |
| 2 | 0:04 | Customers show up, or tell you early. / A reminder goes out the day before. They reply C to confirm or R to reschedule, so you can fill the slot. | The day before every job, JobLock texts your customer a reminder. They reply C, and they're confirmed. |
| 3 | 0:11 | Get paid from the driveway. / Send the invoice before you leave. Card, Venmo, Zelle or check. | Send the invoice from the driveway. Card, Venmo, Zelle or check. You'll know the minute it's paid. |
| 4 | 0:16 | Never lose a job to a missed call. / Can't pick up? JobLock texts them back, even when you're in the attic. | Can't pick up? JobLock texts the caller back right away, so they book with you, not the next guy. |
| 5 | 0:22 | Set up in 10 minutes on your phone. / No computer, no training. | Set it up on your phone. No computer, no training. |
| 6 | 0:25 | Solo · $39/mo · Have a crew? Text Rohit. · Try JobLock free for 14 days. No card needed. · getjoblock.com | Plans start at thirty-nine dollars a month. Try it free for 14 days at getjoblock dot com. |

"10 minutes" is the real number: the 3 Production businesses that finished quick setup took 2, 6 and 9 minutes from sign-up (checked Dec 1, 2026).

### To re-record for an exact match (optional)

The voice lines reuse the earlier recording and say nothing the captions don't back up. Two lines could match the captions more closely:
- **2:** "A reminder goes out the day before. They reply C to confirm, or R to reschedule, so you can fill the slot."
- **4:** "Can't pick up? JobLock texts them back, even when you're in the attic."

### Rebuild

`tools/video-recut/`: `python3 caps.py caps`, `python3 caps.py 6.2` (end card frames), `bash assemble.sh <55-second video>`, `python3 join.py`. Needs Playwright with Chromium, ffmpeg and the Inter font.
