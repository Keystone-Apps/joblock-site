# Renders the new caption bands and the end card for the 30-second cut.
import sys
from playwright.sync_api import sync_playwright
BASE = '''<!doctype html><meta charset=utf-8><style>
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden}
body{font-family:Inter,system-ui,sans-serif;background:linear-gradient(180deg,#EEF4FF 0%%,#FFFFFF 46%%)}
.cap{position:absolute;left:56px;right:56px;top:%dpx;text-align:center}
h1{margin:0;font-size:%dpx;line-height:1.08;font-weight:800;letter-spacing:-1.5px;color:#0B1220;text-wrap:balance}
p{margin:20px 0 0;font-size:%dpx;line-height:1.28;font-weight:500;color:#374151;text-wrap:balance}
</style><div class=cap><h1>%s</h1><p>%s</p></div>'''
CAPS = {
 'c2': ('Customers show up, or tell you early.', 'A reminder goes out the day before. They reply C to confirm or R to reschedule, so you can fill the slot.'),
 'c3': ('Get paid from the driveway.', 'Send the invoice before you leave. Card, Venmo, Zelle or check.'),
 'c4': ('Never lose a job to a missed call.', 'Can’t pick up? JobLock texts them back, even when you’re in the attic.'),
 'c5': ('Set up in 10 minutes on your phone.', 'No computer, no training.'),
}
END = '''<!doctype html><meta charset=utf-8><style>
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden}
body{font-family:Inter,system-ui,sans-serif;background:linear-gradient(180deg,#EEF4FF 0%,#FFFFFF 46%);color:#0B1220;text-align:center}
.r{position:absolute;left:60px;right:60px;opacity:0;animation:in .5s ease-out forwards}
@keyframes in{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
.plan{top:430px;animation:none;opacity:1}
.plans{display:flex;justify-content:center;gap:40px}
.plans .card{display:flex;flex-direction:column;align-items:center;gap:10px;padding:40px 30px;width:400px;border-radius:36px;background:#fff;border:3px solid #1D4ED8;box-shadow:0 20px 60px rgba(29,78,216,.15);opacity:0;animation:in .5s ease-out forwards}
.plans .card b{font-size:64px;font-weight:800}.plans .card span{font-size:88px;font-weight:800;color:#1D4ED8;line-height:1}.plans .card i{font-style:normal;font-size:40px;color:#4b5563;font-weight:600}
.c1{animation-delay:.6s!important}.c2{animation-delay:2.75s!important}
.trial{top:860px;font-size:64px;font-weight:800;line-height:1.12;letter-spacing:-1px;animation-delay:4.05s}
.trial small{display:block;margin-top:18px;font-size:46px;font-weight:500;color:#374151;letter-spacing:0}
.url{top:1190px;animation-delay:7.45s}
.url a{display:inline-block;padding:34px 72px;border-radius:28px;background:#1D4ED8;color:#fff;font-size:68px;font-weight:800;text-decoration:none}
.brand{position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:center;align-items:center;gap:16px;font-size:40px;font-weight:700}
.mark{width:60px;height:60px;border-radius:14px;background:#1D4ED8;color:#fff;font-size:26px;font-weight:800;display:flex;align-items:center;justify-content:center}
</style>
<div class="r plan"><div class=plans><div class="card c1"><b>Solo</b><span>$39</span><i>/mo</i></div><div class="card c2"><b>Crew</b><span>$79</span><i>/mo</i></div></div></div>
<div class="r trial">Try JobLock free for 14 days.<small>No card needed.</small></div>
<div class="r url"><a>getjoblock.com</a></div>
<div class=brand><div class=mark>JL</div>JobLock</div>'''
SEEK='async (t) => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }'

def main(mode):
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1920})
        if mode == 'caps':
            for k,(h,s) in CAPS.items():
                pg.set_content(BASE % (80, 76, 40, h, s)); pg.evaluate('document.fonts.ready')
                hgt = pg.evaluate("document.querySelector('.cap').getBoundingClientRect().bottom")
                print(k, 'caption bottom', round(hgt))
                pg.screenshot(path=f'{k}.png', clip={'x':0,'y':0,'width':1080,'height':450})
        else:
            pg.set_content(END); pg.evaluate('document.fonts.ready')
            dur = float(mode); n = round(dur*30)
            for i in range(n):
                pg.evaluate(SEEK, i*1000/30)
                pg.screenshot(path=f'end/{i:04d}.jpg', type='jpeg', quality=93)
        b.close()
main(sys.argv[1])
