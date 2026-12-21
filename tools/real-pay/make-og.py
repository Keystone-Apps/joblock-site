"""Makes the link preview pictures in src/real-pay/og/ (1200 x 630).
Run after changing trades or grades: python3 tools/real-pay/make-og.py
Needs Pillow, and Playwright with Chromium."""
import io, json, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).resolve().parents[2]
data = json.loads((root / "real-pay/data.json").read_text())
out = root / "src/real-pay/og"
out.mkdir(parents=True, exist_ok=True)
COLORS = {"a": "#15803D", "b": "#15803D", "c": "#A35200", "d": "#B91C1C", "f": "#B91C1C"}

def html(grade, label, line):
    g = grade.upper() if grade != "start" else "?"
    color = COLORS.get(grade, "#1D4ED8")
    return f"""<style>*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;background:#1D4ED8;color:#fff;font-family:Arial,'Liberation Sans',sans-serif;display:grid;grid-template-columns:1fr 440px;gap:56px;padding:64px 72px 0;overflow:hidden}}
h1{{font-size:82px;line-height:1.02;letter-spacing:-3px}}p{{font-size:34px;margin-top:26px;line-height:1.3}}.b{{font-weight:700;font-size:32px;margin-bottom:40px}}
.s{{background:#fff;height:600px;padding:44px 40px;color:#111827;text-align:center}}.s b{{font-size:30px;display:block;margin-bottom:34px}}
.g{{width:330px;height:330px;margin:auto;border:16px solid {color};color:{color};border-radius:50%;font-size:230px;font-weight:700;line-height:298px;transform:rotate(-9deg)}}
i{{display:block;border-top:5px dashed #9CA3AF;margin-top:44px}}</style>
<div><div class=b>JobLock</div><h1>{line}</h1><p>Free price grader. Counts the drive, the miles and the supplies.</p></div><div class=s><b>{label}</b><div class=g>{g}</div><i></i></div>"""

with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1200, "height": 630})
    def shot(name, *a):
        page.set_content(html(*a))
        Image.open(io.BytesIO(page.screenshot())).convert("RGB").quantize(32).save(out / f"{name}.png")
    shot("start", "start", "Real pay", "What did you really make?")
    for slug, t in data["trades"].items():
        for g in COLORS:
            shot(f"{slug}-{g}", g, t["label"], "What would your price get?")
