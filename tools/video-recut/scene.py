# Renders one new scene (1080x1920, 30 fps) in the style of the existing cut:
# caption band at the top (same CSS as caps.py) and the app screen in a phone
# frame at x 143-936 from y 500, scaled 1.9x from a 390 px wide screen.
# usage: python3 scene.py <screen.html> <seconds> <outdir> <h1> <p> [small] [label:from:to]
import sys, html
from pathlib import Path
from playwright.sync_api import sync_playwright

screen, secs, out, h1, p = sys.argv[1], float(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], sys.argv[5]
small = sys.argv[6] if len(sys.argv) > 6 and sys.argv[6] else ''
label = sys.argv[7].split('|') if len(sys.argv) > 7 else None  # text|from|to
out.mkdir(parents=True, exist_ok=True)
PAGE = f'''<!doctype html><meta charset=utf-8><style>
*{{box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden}}
body{{font-family:Inter,system-ui,sans-serif;background:linear-gradient(180deg,#EEF4FF 0%,#FFFFFF 46%)}}
.cap{{position:absolute;left:56px;right:56px;top:80px;text-align:center}}
h1{{margin:0;font-size:76px;line-height:1.08;font-weight:800;letter-spacing:-1.5px;color:#0B1220;text-wrap:balance}}
p{{margin:20px 0 0;font-size:40px;line-height:1.28;font-weight:500;color:#374151;text-wrap:balance}}
.small{{display:inline-block;margin-top:18px;padding:6px 20px;border-radius:999px;background:#E0E7FF;color:#1E3A8A;font-size:30px;font-weight:700}}
.phone{{position:absolute;left:143px;top:500px;width:794px;height:1560px;border-radius:96px;background:#0B1220;padding:26px;box-shadow:0 30px 80px rgba(15,23,42,.18)}}
.scr{{width:742px;height:1560px;border-radius:72px;overflow:hidden;background:#fff;position:relative}}
iframe{{border:0;width:390px;height:780px;transform:scale(1.9025);transform-origin:0 0;position:absolute;left:0;top:0}}
.label{{position:absolute;left:0;right:0;top:430px;text-align:center;opacity:0}}
.label span{{display:inline-block;padding:8px 26px;border-radius:999px;background:#0B1220;color:#fff;font-size:32px;font-weight:700}}
</style>
<div class=cap><h1>{html.escape(h1)}</h1>{f"<p>{html.escape(p)}</p>" if p else ""}{f'<div class=small>{html.escape(small)}</div>' if small else ''}</div>
<div class=label id=label><span>{html.escape(label[0]) if label else ''}</span></div>
<div class=phone><div class=scr><iframe id=f src="file://{Path(screen).resolve()}"></iframe></div></div>'''
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    wrap = Path(screen).resolve().parent / ('_wrap_' + Path(screen).name)
    wrap.write_text(PAGE)
    pg.goto('file://' + str(wrap)); pg.wait_for_timeout(800); pg.evaluate('document.fonts.ready')
    frame = pg.frame(url=lambda u: u.endswith('/' + Path(screen).name))
    assert frame is not None, 'screen frame did not load'
    frame.wait_for_function('typeof window.setT === "function"', timeout=10000)
    capb = pg.evaluate("document.querySelector('.cap').getBoundingClientRect().bottom")
    print('caption bottom', round(capb))
    n = round(secs * 30)
    for i in range(n):
        t = i / 30
        frame.evaluate(f'setT({t})')
        if label:
            a, z = float(label[1]), float(label[2])
            o = max(0, min(1, (t - a) / .25, (z - t) / .25))
            pg.evaluate(f"document.getElementById('label').style.opacity={o}")
        pg.screenshot(path=str(out / f'{i:04d}.jpg'), type='jpeg', quality=93)
    b.close()
print('frames', n)
