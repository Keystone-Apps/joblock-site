"""Screenshots the screens from gen_trades.py at 390 x 844, deviceScaleFactor 2,
the same size and WebP settings as capture.py (780 x 1688)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

names = [f'{t}-{s}' for t in ('music', 'cleaning') for s in ('reminder', 'invoice-paid', 'messages')]
out = Path('out'); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    for n in names:
        pg.goto(f'file://{Path("screens").resolve()}/{n}.html'); pg.wait_for_timeout(150)
        pg.screenshot(path=str(out / f'{n}.png'))
        Image.open(out / f'{n}.png').convert('RGB').save(out / f'{n}-v1.webp', 'WEBP', quality=82, method=6)
    b.close()
ims = [Image.open(out / f'{n}.png') for n in names]
s = 0.4; tw = int(780 * s); th = int(1688 * s)
sheet = Image.new('RGB', (tw * 3 + 40, th * 2 + 30), '#ddd')
for i, im in enumerate(ims):
    sheet.paste(im.resize((tw, th)), (10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 10)))
sheet.save(out / 'trades-sheet.png'); print('ok')
