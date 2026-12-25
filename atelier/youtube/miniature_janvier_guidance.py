"""Miniature 1280x720 de la vidéo « Tarologue, voyante : préparer votre activité pour janvier » (25/12/2026, guidance, conseil + offre de Noël, fond bleu).
Usage : python3 miniature_janvier_therapeutes.py <sortie.jpg>"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright

A = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
F = A / "kit" / "fonts"
html = f'''<html><head><meta charset=utf-8><style>
@font-face{{font-family:I;src:url(data:font/woff2;base64,{b64(F / "inter-latin-800-normal.woff2")});font-weight:800}}
@font-face{{font-family:I;src:url(data:font/woff2;base64,{b64(F / "inter-latin-700-normal.woff2")});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;background:#1D4ED8;font-family:I;position:relative;overflow:hidden}}
.k{{position:absolute;left:70px;top:70px;padding:12px 30px;border-radius:999px;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.4);color:#fff;font-weight:800;font-size:34px}}
h1{{position:absolute;left:70px;top:170px;font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.045em;color:#fff}}
h1 span{{color:#FDE68A}}
h1 em{{font-style:normal;color:#BFDBFE;font-size:60px}}
.cd{{position:absolute;left:800px;top:140px;width:420px;border-radius:30px;background:#fff;border:4px solid #E9C46A;box-shadow:0 30px 70px rgba(15,23,42,.5);transform:rotate(3deg);overflow:hidden}}
.cd .hd{{padding:24px 30px;background:#0F172A;color:#E9C46A;font-weight:800;font-size:28px;white-space:nowrap}}
.cd .r{{display:flex;align-items:center;gap:18px;padding:22px 30px;border-top:2px solid #E2E8F0;font-weight:800;font-size:44px;color:#0F172A}}
.cd .r i{{font-style:normal;width:50px;height:50px;border-radius:14px;background:#16A34A;color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px}}
.q{{position:absolute;left:70px;top:495px;white-space:nowrap;padding:20px 34px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:40px;transform:rotate(-2deg)}}
img{{position:absolute;left:74px;bottom:28px;width:250px}}
</style></head><body><div class="k">Tarot · Voyance · Médiumnité</div>
<h1>Votre activité<br/><span>prête pour</span><br/><span>janvier</span></h1>
<div class="cd"><div class="hd">3 TIROIRS À RANGER</div><div class="r"><i>✓</i>Formats</div><div class="r"><i>✓</i>Agenda</div><div class="r"><i>✓</i>Année 2026</div></div>
<div class="q">🎁 1 an pour 99 € · jusqu'au 31/12</div>
<img src="data:image/png;base64,{b64(A / "assets" / "logo_blanc.png")}"></body></html>'''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.set_content(html); pg.wait_for_timeout(300)
    png = pathlib.Path(sys.argv[1]).with_suffix(".png"); pg.screenshot(path=str(png)); b.close()
from PIL import Image
Image.open(png).convert("RGB").save(sys.argv[1], quality=92); png.unlink()
print("ok", sys.argv[1])
