from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
TALL={'missed-calls':1000,'extra-work':1060,'inv-approve':1060}
names=['no-shows','missed-calls','extra-work','invoice-paid','messages','inv-on-my-way','inv-approve','inv-portal']
out=Path('out'); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    for n in names:
        pg.set_viewport_size({'width':390,'height':844})
        pg.goto(f'file://{Path("screens").resolve()}/{n}.html'); pg.wait_for_timeout(150)
        if n in TALL:
            h=pg.evaluate('document.documentElement.scrollHeight'); pg.set_viewport_size({'width':390,'height':min(h,TALL[n])}); pg.wait_for_timeout(100)
        pg.screenshot(path=str(out/f'{n}.png'))
        Image.open(out/f'{n}.png').convert('RGB').save(out/f'{n}-v1.webp','WEBP',quality=82,method=6)
    b.close()
ims=[Image.open(out/f'{n}.png') for n in names]
s=0.4; tw=int(780*s); th=int(2120*s)
sheet=Image.new('RGB',(tw*4+50,th*2+30),'#ddd')
for i,im in enumerate(ims): sheet.paste(im.resize((tw,int(im.size[1]*s))),(10+(i%4)*(tw+10),10+(i//4)*(th+10)))
sheet.save(out/'sheet.png'); print('ok')
