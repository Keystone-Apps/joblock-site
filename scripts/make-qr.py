# Makes the phone-screen QR image for the convention.
# Usage: python3 scripts/make-qr.py  -> convention/joblock-investors-qr.png
import qrcode
from PIL import Image, ImageDraw, ImageFont
W, H = 1170, 2532  # iPhone screen, works on most phones
import sys
URL = sys.argv[1] if len(sys.argv) > 1 else 'https://getjoblock.com/investors?src=phone'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'convention/joblock-investors-qr.png'
TYPED = 'getjoblock.com' in URL
F = '/usr/share/fonts/opentype/inter/Inter-'
def font(w, s): return ImageFont.truetype(F + w + '.otf', s)
BLUE, INK, GRAY = '#1D4ED8', '#111827', '#374151'
img = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(img)
# Brand
d.rounded_rectangle((W//2-260, 330, W//2-150, 440), 24, fill=BLUE)
d.text((W//2-205, 385), 'JL', font=font('Bold', 50), fill='white', anchor='mm')
d.text((W//2-120, 385), 'JobLock', font=font('Bold', 92), fill=INK, anchor='lm')
# QR (high error correction, big quiet zone)
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=1, border=4)
qr.add_data(URL); qr.make(fit=True)
q = qr.make_image(fill_color=INK, back_color='white').convert('RGB')
size = 900; q = q.resize((size, size), Image.NEAREST)
img.paste(q, ((W-size)//2, 620))
# Words
y = 1620
LINES = sys.argv[3].split('|') if len(sys.argv) > 3 else ['Scan to see how your', 'contractors show up, get', 'your OK on extra work, and', 'send you the invoice.']
for line in LINES:
    d.text((W//2, y), line, font=font('SemiBold', 62), fill=INK, anchor='mm'); y += 86
if TYPED:
    d.text((W//2, 2140), "Can't scan? Go to", font=font('Regular', 52), fill=GRAY, anchor='mm')
    d.text((W//2, 2215), 'getjoblock.com/investors', font=font('Bold', 64), fill=BLUE, anchor='mm')
else:
    d.text((W//2, 2140), "Can't scan? Ask me to", font=font('Regular', 52), fill=GRAY, anchor='mm')
    d.text((W//2, 2215), 'text you the link.', font=font('Bold', 64), fill=BLUE, anchor='mm')
img.save(OUT, optimize=True)
print('saved', URL)
