"""Miniature 1280x720 de la vidéo « Logiciel pour thérapeute à 99 € l'année : dernières heures » (29/12/2026, thérapeutes, offre de Noël, fond marine).
Usage : python3 miniature_derniers_jours_therapeutes.py <sortie.jpg>"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright

A = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
F = A / "kit" / "fonts"
html = f'''<html><head><meta charset=utf-8><style>
@font-face{{font-family:I;src:url(data:font/woff2;base64,{b64(F / "inter-latin-800-normal.woff2")});font-weight:800}}
@font-face{{font-family:I;src:url(data:font/woff2;base64,{b64(F / "inter-latin-700-normal.woff2")});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;background:#0F172A;font-family:I;position:relative;overflow:hidden}}
.k{{position:absolute;left:70px;top:64px;padding:12px 30px;border-radius:999px;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.4);color:#fff;font-weight:800;font-size:32px}}
h1{{position:absolute;left:70px;top:160px;font-weight:800;font-size:104px;line-height:1;letter-spacing:-.045em;color:#fff}}
h1 span{{color:#E9C46A}}
.cd{{position:absolute;left:830px;top:110px;width:370px;border-radius:34px;background:#FBF3DC;border:5px solid #E9C46A;box-shadow:0 30px 70px rgba(0,0,0,.5);transform:rotate(4deg);overflow:hidden;text-align:center}}
.cd .hd{{padding:16px 0;background:#E9C46A;color:#0F172A;font-weight:800;font-size:34px;letter-spacing:.1em}}
.cd b{{display:block;font-weight:800;font-size:190px;line-height:1;color:#0F172A;margin-top:14px;letter-spacing:-.05em}}
.cd small{{display:block;font-weight:800;font-size:40px;color:#6B4E16;margin:6px 0 24px}}
.q{{position:absolute;left:70px;top:510px;white-space:nowrap;padding:20px 36px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:46px;transform:rotate(-2deg)}}
img{{position:absolute;right:60px;bottom:34px;width:240px}}
</style></head><body><div class="k">Logiciel pour thérapeute</div>
<h1>Dernières<br/><span>heures</span></h1>
<div class="cd"><div class="hd">JEUDI</div><b>31</b><small>déc. · 23 h 59</small></div>
<div class="q">🎁 1 an pour 99 €, payé une fois</div>
<img src="data:image/png;base64,{b64(A / "assets" / "logo_blanc.png")}"></body></html>'''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.set_content(html); pg.wait_for_timeout(300)
    png = pathlib.Path(sys.argv[1]).with_suffix(".png"); pg.screenshot(path=str(png)); b.close()
from PIL import Image
Image.open(png).convert("RGB").save(sys.argv[1], quality=92); png.unlink()
print("ok", sys.argv[1])
