import re, html, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
OUT = sys.argv[1]
TEXTS = [
 ("Day before", "Hi [Name], it's [your name] from [business]. Reminder that I'll be there tomorrow, [day], at [time]. Reply C to confirm or R to reschedule."),
 ("Morning of", "Hi [Name], I'm on schedule for [time] today. Please leave the [key/code] where we agreed. See you soon."),
 ("On my way", "Hi [Name], I'm on my way and should be there around [time]."),
 ("Running late", "Hi [Name], I'm running about [15] minutes behind. Sorry for the wait. I'll still finish everything on your list."),
 ("Need to reschedule", "Hi [Name], I need to move your cleaning on [day]. Would [new day] at [time] work instead?"),
 ("Late cancellation", "Hi [Name], thanks for letting me know. Cancellations within [24] hours have a [$X] fee, as in my policy. Want me to book your next cleaning now?"),
 ("Locked out", "Hi [Name], I'm at your door for our [time] cleaning and can't get in. I'll wait [15] minutes. Can you let me in or tell me where the key is?"),
 ("Payment due", "Hi [Name], thanks for having me today. Your total is [$X]. You can pay by [Venmo, Zelle or the card link]."),
 ("Payment received", "Got it, thank you [Name]. See you on [next date]."),
 ("Asking for a review", "Hi [Name], if you're happy with my work, would you leave a quick review? It helps a small business like mine a lot: [link]"),
]
POLICY = [
 ("Reminders", "We'll text you the day before every clean."),
 ("Cancelling or moving a clean", "Please give us at least [48] hours' notice. We keep that day just for you, so cancels with less notice are charged [50]% of the clean."),
 ("If we can't get in", "If no one's home and we can't get in within [15] minutes of the start time, it counts as a late cancel."),
 ("Paying", "Payment is due [the day of the clean]. We take [card, Venmo, Zelle, cash or check]. We can keep a card on file so you never have to think about it."),
 ("Late payments", "If payment is more than [3] days late, we'll pause future cleans until it's settled."),
 ("Life happens", "Everyone gets one free late cancel a year, no questions asked."),
]
def chips(t):
    return re.sub(r'\[([^\]]+)\]', lambda m: f'<span class="b">[{m.group(1)}]</span>', html.escape(t, quote=False))
def items(rng):
    return ''.join(f'<li><span class="n">{i+1}</span><div><p class="t">{html.escape(TEXTS[i][0])}</p><p class="msg">{chips(TEXTS[i][1])}</p></div></li>' for i in rng)
FOOT = '<div class="foot"><span>JobLock · getjoblock.com</span><span>A plain-words template, not legal advice.</span></div>'
PAGE = f'''<!doctype html><meta charset=utf-8><style>
@page {{ size: Letter; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ font-family: Inter, sans-serif; color: #0f172a }}
.pg {{ width: 8.5in; height: 11in; padding: .6in .65in .5in; position: relative; page-break-after: always; overflow: hidden }}
.pg:last-child {{ page-break-after: auto }}
.eyebrow {{ font-size: 10pt; font-weight: 700; letter-spacing: .06em; color: #1d4ed8; text-transform: uppercase }}
h1 {{ font-size: 28pt; line-height: 1.1; font-weight: 800; margin-top: 6pt }}
.sub {{ font-size: 13pt; color: #475569; margin-top: 8pt }}
.how {{ margin-top: 12pt; padding: 10pt 12pt; border-radius: 8pt; background: #eef4ff; font-size: 11.5pt; color: #334155 }}
ol {{ list-style: none; margin-top: 18pt; display: grid; gap: 18pt }}
li {{ display: grid; grid-template-columns: 28pt 1fr; gap: 10pt; align-items: start }}
.n {{ width: 24pt; height: 24pt; border-radius: 50%; background: #1d4ed8; color: #fff; font-weight: 800; font-size: 11pt; display: flex; align-items: center; justify-content: center }}
.t {{ font-weight: 800; font-size: 14pt }}
.msg {{ margin-top: 6pt; padding: 12pt 14pt; background: #eef4ff; border-radius: 10pt; font-size: 14pt; line-height: 1.5 }}
.b {{ background: #dbeafe; color: #1e3a8a; font-weight: 700; border-radius: 3pt; box-shadow: 0 0 0 2pt #dbeafe }}
.foot {{ position: absolute; left: .65in; right: .65in; bottom: .4in; display: flex; justify-content: space-between; font-size: 9pt; color: #64748b }}
.end {{ display: flex; flex-direction: column; justify-content: center; height: 9.4in }}
.end h2 {{ font-size: 26pt; line-height: 1.15; font-weight: 800 }}
.end .p {{ font-size: 14pt; color: #334155; margin-top: 10pt }}
.quote {{ margin-top: 28pt; padding-left: 14pt; border-left: 5pt solid #1d4ed8 }}
.quote q {{ font-size: 16pt; font-weight: 600; line-height: 1.45; quotes: "\\201C" "\\201D" }}
.who {{ margin-top: 8pt; font-weight: 700; color: #475569; font-size: 12pt }}
.disc {{ margin-top: 3pt; color: #475569; font-size: 10.5pt }}
.line {{ margin-top: 34pt; font-size: 18pt; font-weight: 800; color: #1e3a8a; word-spacing: 2pt }}
.cta {{ margin-top: 16pt; display: inline-block; padding: 12pt 18pt; border-radius: 10pt; background: #1d4ed8; color: #fff; font-weight: 800; font-size: 15pt; align-self: flex-start }}
.p1 {{ padding: .6in .72in .5in }}
.p1 h1 {{ font-family: "Inter Display", Inter, sans-serif; font-size: 28.5pt }}
.p1 .sub {{ font-size: 11.5pt; line-height: 1.5 }}
.tip {{ margin-top: 10pt; padding: 10pt 12pt; border-radius: 8pt; background: #eef4ff; font-size: 9.5pt; color: #334155 }}
.card {{ margin-top: 16pt; padding: 18pt 20pt; border: 1.5pt solid #cbd5e1; border-radius: 12pt }}
.card h2 {{ font-size: 16.5pt; font-weight: 700; display: flex; align-items: center }}
.card h2 .b {{ font-size: 16.5pt; font-weight: 500; margin-right: 1pt }}
.card h3 {{ font-size: 11.5pt; font-weight: 700; color: #1e3a8a; margin-top: 13pt }}
.card p {{ font-size: 11.5pt; line-height: 1.65; margin-top: 2pt }}
.card .q {{ margin-top: 13pt }}
.card .b {{ margin: 0 3pt; white-space: nowrap }}
a.cta {{ text-decoration: none }}
</style>
<section class="pg p1">
 <p class=eyebrow>The No-Chase Client Policy · For cleaners</p>
 <h1>Get paid on time. Stop losing days to last-minute cancels.</h1>
 <p class=sub>Fill in the blue blanks, then send it to every client, new and current. Use the texts on pages 2 and 3 to back it up.</p>
 <p class=tip>Tip: copy the policy into a text, email or note on your phone, or print it and hand it over at your next clean.</p>
 <div class=card>
  <h2><span class="b">[Business name]</span>: How we work together</h2>
  {''.join(f'<h3>{html.escape(h)}</h3><p>{chips(t)}</p>' for h, t in POLICY)}
  <p class=q>Questions? Text {chips('[your number]')}. Thank you for trusting us with your home!</p>
 </div>{FOOT}
</section>
<section class=pg>
 <p class=eyebrow>The No-Chase Client Policy · The texts</p>
 <h1>The texts that back it up</h1>
 <p class=sub>10 texts you can copy and send.</p>
 <p class=how>Copy, paste and fill in the blue parts. Send them between 8am and 9pm, and stop texting anyone who asks you to.</p>
 <ol>{items(range(0,5))}</ol>{FOOT}
</section>
<section class=pg>
 <p class=eyebrow>The No-Chase Client Policy · The texts</p>
 <ol>{items(range(5,10))}</ol>{FOOT}
</section>
<section class=pg><div class=end>
 <h2>Tired of sending these yourself?</h2>
 <p class=p>JobLock sends your reminders for you, from your business name.</p>
 <div class=quote>
  <q>The whole point of being a business owner isn't about working yourself to the bone. It's about having that work life balance, and JobLock gives me that.</q>
  <p class=who>Shoshanna, Sanctuary Cleaners</p>
  <p class=disc>Shoshanna is a JobLock Early Member and received a discount.</p>
 </div>
 <p class=line>You do the work. JobLock handles the rest.</p>
 <a class=cta href="https://getjoblock.com/house-cleaning/">Start free at getjoblock.com</a>
</div>{FOOT}</section>'''
src = Path(tempfile.mkdtemp()) / 'no-chase-policy.html'; src.write_text(PAGE)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto('file://' + str(src.resolve())); pg.evaluate('document.fonts.ready')
    pg.pdf(path=OUT, format='Letter', print_background=True, prefer_css_page_size=True)
    b.close()
w = PdfWriter(clone_from=PdfReader(OUT))
w.add_metadata({'/Title': 'The No-Chase Client Policy, plus the texts that back it up'})
with open(OUT, 'wb') as f: w.write(f)
print('ok')
