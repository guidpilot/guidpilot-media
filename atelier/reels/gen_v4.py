"""Gabarit V4 (30/11/2026) — demande de Normane du 29/11 : « des posts vraiment différents en termes d'images »
et « quelques posts dans la thématique de Noël, avec une petite musique d'ambiance de Noël ».

V4 = le moteur V3 (gen_tiktok_v3.py : accroche statique, texte géant, barre de progression, CTA de mi-vidéo) avec :
- 6 nouvelles couleurs de fond : nuit, sapin, rouge, neige, sable, sauge (en plus de crème, or, marine, bleu) ;
- 8 nouvelles scènes illustrées, sans aucune personne :
    chat   = bulles de conversation (cliente / vous)          items [("in"|"out", texte)]
    clock  = grande horloge qui passe d'une heure à l'autre   a, b, pill
    steps  = chemin vertical en étapes numérotées             items [(n, titre, sous-titre)]
    ticket = fiche de prestation (étiquette à lignes)         head, items [(libellé, valeur)]
    cal    = calendrier de décembre avec un jour entouré      day, (off = jours grisés à partir de)
    note   = message prêt à copier (papier)                   head, lines [..]
    bars   = deux barres comparées                            items [(libellé, valeur, % largeur, couleur fond, couleur texte)]
    gift   = boîte cadeau qui s'ouvre sur une carte           big, small
- un habillage "decor": "noel" (neige qui tombe + guirlande lumineuse) posé par-dessus toutes les scènes.
Fonds sombres (texte blanc) pour les scènes end / endad / lock : marine, nuit, sapin, rouge, bleu.
Usage : voir reels/specs_2026-11-30.py.
"""
import math, pathlib, random, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_tiktok_v3 as v3
import gen_conseils as gc

v3.PAL.update({
    "nuit": ("#0B1026", "#FFFFFF", "#E9C46A", "#0B1026"),
    "sapin": ("#0F3D2E", "#FDF6E3", "#E9C46A", "#0F3D2E"),
    "rouge": ("#7F1D1D", "#FFF7ED", "#E9C46A", "#7F1D1D"),
    "neige": ("#DCE8F5", "#0F172A", "#0F3D2E", "#FFFFFF"),
    "sable": ("#F1E4CF", "#0F172A", "#0F172A", "#FFFFFF"),
    "sauge": ("#D5E3D6", "#0F172A", "#E9C46A", "#0F172A"),
})
NEW = ("chat", "clock", "steps", "ticket", "cal", "note", "bars", "gift")

v3.CSS += """
.chatcol{position:absolute;left:0;width:840px;display:flex;flex-direction:column;gap:28px}
.cb{max-width:720px;padding:30px 38px;border-radius:42px;font-weight:700;font-size:46px;line-height:1.25;box-shadow:0 18px 40px rgba(15,23,42,.18)}
.cb.in{align-self:flex-start;background:#fff;color:#0F172A;border-bottom-left-radius:10px}
.cb.out{align-self:flex-end;background:#2563EB;color:#fff;border-bottom-right-radius:10px}
.cb small{display:block;font-weight:700;font-size:26px;letter-spacing:.08em;text-transform:uppercase;opacity:.6;margin-bottom:8px}
.clk{position:absolute;left:0;width:840px;height:330px;border-radius:54px;background:#0B1220;border:8px solid #334155;box-shadow:0 40px 90px rgba(15,23,42,.35)}
.clk span{position:absolute;inset:0;display:grid;place-items:center;font-weight:800;font-size:236px;letter-spacing:-.04em;color:#E2E8F0;font-variant-numeric:tabular-nums}
.clk span.b{color:#E9C46A}
.clkp{position:absolute;left:0;background:#DC2626;color:#fff;font-weight:800;font-size:50px;padding:18px 38px;border-radius:999px}
.stl{position:absolute;left:51px;width:8px;border-radius:4px;background:#E9C46A;opacity:.55;transform-origin:top}
.stp{position:absolute;left:0;width:840px;display:flex;gap:30px;align-items:center}
.stp .sn{flex:none;width:110px;height:110px;border-radius:50%;background:#E9C46A;color:#0F172A;font-weight:800;font-size:62px;display:grid;place-items:center;box-shadow:0 0 0 10px rgba(233,196,106,.25)}
.stp .st{font-weight:800;font-size:58px;line-height:1.08;letter-spacing:-.02em}
.stp .ss{font-weight:600;font-size:38px;line-height:1.2;opacity:.82;margin-top:8px}
.tk{position:absolute;left:0;width:840px;background:#fff;border-radius:40px;padding:44px 46px 26px;box-shadow:0 40px 90px rgba(15,23,42,.28);color:#0F172A}
.tk::before,.tk::after{content:"";position:absolute;top:118px;width:44px;height:44px;border-radius:50%;background:var(--bg)}
.tk::before{left:-22px}.tk::after{right:-22px}
.tkh{font-weight:800;font-size:52px;letter-spacing:-.02em;padding-bottom:30px;border-bottom:5px dashed #CBD5E1;margin-bottom:8px}
.tkh small{display:block;font-weight:800;font-size:26px;letter-spacing:.14em;color:#B45309;text-transform:uppercase;margin-bottom:8px}
.tkr{display:flex;justify-content:space-between;align-items:baseline;gap:24px;padding:22px 0;border-bottom:2px solid #EEF2F7;font-size:40px;font-weight:600;color:#64748B}
.tkr:last-child{border-bottom:0}
.tkr b{font-weight:800;color:#0F172A;font-size:42px;text-align:right}
.cal{position:absolute;left:0;width:840px;background:#fff;border-radius:40px;padding:34px 36px 30px;box-shadow:0 40px 90px rgba(15,23,42,.25);color:#0F172A}
.calh{font-weight:800;font-size:50px;letter-spacing:-.02em;margin-bottom:14px;display:flex;justify-content:space-between;align-items:center}
.calh span{font-size:30px;font-weight:700;color:#B91C1C;letter-spacing:.1em;text-transform:uppercase}
.calg{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}
.calg .hd{font-weight:800;font-size:28px;color:#94A3B8;text-align:center;padding:6px 0}
.calg .cd{height:88px;display:grid;place-items:center;font-weight:700;font-size:38px;border-radius:50%;position:relative}
.calg .cd.off{color:#CBD5E1}
.calg .cd.on{color:#0F172A;font-weight:800}
.calg .cd.on i{position:absolute;inset:2px;border-radius:50%;background:#E9C46A;z-index:-1}
.calg .cd{z-index:1}
.nt{position:absolute;left:0;width:840px;background:#FFFDF6;border-radius:30px;padding:46px 48px 40px;box-shadow:0 30px 80px rgba(0,0,0,.3);color:#0F172A}
.nth{font-weight:800;font-size:30px;letter-spacing:.14em;color:#B45309;text-transform:uppercase;margin-bottom:18px}
.nt p{font-weight:600;font-size:46px;line-height:1.28;margin:14px 0}
.br{position:absolute;left:0;width:840px}
.brl{font-weight:700;font-size:42px;margin-bottom:14px}
.brb{height:136px;border-radius:28px;display:flex;align-items:center;padding-left:34px;font-weight:800;font-size:80px;letter-spacing:-.02em;transform-origin:left;white-space:nowrap}
.gf{position:absolute;left:0;width:840px;height:700px}
.gcard{position:absolute;text-align:center;left:190px;width:460px;top:330px;height:300px;border-radius:30px;background:#FFFDF6;color:#0F172A;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(0,0,0,.3)}
.gcard b{font-weight:800;font-size:120px;line-height:1;letter-spacing:-.04em}
.gcard span{font-weight:800;font-size:48px;margin-top:10px;color:#B45309}
.gbox{position:absolute;left:160px;width:520px;top:330px;height:340px;border-radius:0 0 30px 30px;box-shadow:0 40px 80px rgba(0,0,0,.35)}
.gbox::before,.glid::before{content:"";position:absolute;left:50%;top:0;bottom:0;width:80px;margin-left:-40px;background:#E9C46A}
.glid{position:absolute;left:130px;width:580px;top:250px;height:96px;border-radius:22px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.glid i{position:absolute;top:-64px;width:110px;height:76px;border:22px solid #E9C46A;border-radius:60% 60% 10% 60%;left:50%}
.glid i.l{margin-left:-118px;transform:rotate(18deg)}.glid i.r{margin-left:8px;transform:scaleX(-1) rotate(18deg)}
"""

DECOR_CSS = """
#decor{position:absolute;inset:0;z-index:55;pointer-events:none;overflow:hidden}
#decor .fl{position:absolute;top:0;border-radius:50%;background:#fff;box-shadow:0 0 10px rgba(148,163,184,.9)}
#decor .gl{position:absolute;left:-10px;top:196px;width:1100px;height:70px}
#decor .bu{position:absolute;width:26px;height:34px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%}
"""


def decor_noel(page, dur):
    """Neige + guirlande, par-dessus toutes les scènes (calque animé par la timeline, comme le bandeau de mi-vidéo)."""
    rng = random.Random(2026)
    layer, js = [], []
    for n in range(30):
        x, s = rng.randint(10, 1060), rng.choice((8, 10, 12, 14, 18))
        d = rng.uniform(7, 13); y0 = rng.randint(-60, 1900); drift = rng.randint(-70, 70)
        op = rng.uniform(.45, .9)
        layer.append(f'<div class="fl" id="fl{n}" style="left:{x}px;width:{s}px;height:{s}px;opacity:{op:.2f}"></div>')
        first = d * (1980 - y0) / 2040
        js.append(f'tl.fromTo("#fl{n}",{{y:{y0},x:0}},{{y:1980,x:{drift},duration:{first:.2f},ease:"none"}},0);')
        t = first
        while t < dur:
            js.append(f'tl.fromTo("#fl{n}",{{y:-60,x:0}},{{y:1980,x:{drift},duration:{d:.2f},ease:"none"}},{t:.2f});')
            t += d
    cols = ("#E9C46A", "#EF4444", "#22C55E", "#F8FAFC")
    pts = " ".join(f"{'M' if k == 0 else 'Q'} {k * 100 - 50 if k else 0} {58 if k else 20} {k * 100} 20" if k else "M 0 20" for k in range(12))
    layer.append(f'<svg class="gl" viewBox="0 0 1100 70"><path d="{pts}" fill="none" stroke="#1E293B" stroke-width="5" opacity=".75"/></svg>')
    for k in range(11):
        cx = k * 100 + 40
        c = cols[k % 4]
        layer.append(f'<div class="bu" id="bu{k}" style="left:{cx - 13}px;top:{196 + 36}px;background:{c};box-shadow:0 0 22px {c}"></div>')
        rep = max(1, int(dur / .9))
        js.append(f'tl.fromTo("#bu{k}",{{opacity:1}},{{opacity:.35,duration:.9,ease:"sine.inOut",yoyo:true,repeat:{rep}}},{(k % 3) * .3:.2f});')
    marker_root, marker_js = "\n</div>\n<script>", 'window.__timelines["main"]=tl;'
    page = page.replace("</style>", DECOR_CSS + "</style>", 1)
    page = page.replace(marker_root, '\n<div id="decor">' + "".join(layer) + "</div>" + marker_root, 1)
    return page.replace(marker_js, "\n".join(js) + "\n" + marker_js, 1)


ORIG = v3.scene


def scene(i, sc, t0, t1, nseg):
    k = sc["k"]
    if k not in NEW:
        return ORIG(i, sc, t0, t1, nseg)
    sid = f"s{i}"; pal = sc.get("bg", "creme"); bg, fg, hl, hlt = v3.PAL[pal]
    body, js = [], []
    js.append(f'tl.fromTo("#{sid}",{{scale:1.06}},{{scale:1,duration:.55,ease:"power3.out"}},{t0:.2f});')
    if sc.get("title"):
        h, ids, hls = v3.words(sc["title"], sc.get("size", 88), sc.get("top", 300), pal, sid)
        body.append(h); js += v3.kin_js(ids, hls, t0 + .05, .08)
    y = sc.get("y", 600)
    items = sc.get("items", [])
    span = max(.45, (t1 - t0 - sc.get("lead", .7) - .5) / max(1, len(items) or len(sc.get("lines", [])) or 1))
    lead = t0 + sc.get("lead", .7)
    if k == "chat":
        rows = []
        for n, (who, txt) in enumerate(items):
            rows.append(f'<div class="cb {who}" id="{sid}b{n}">{txt}</div>')
            js.append(f'tl.fromTo("#{sid}b{n}",{{opacity:0,y:60,scale:.9}},{{opacity:1,y:0,scale:1,duration:.4,ease:"back.out(1.6)"}},{lead + n * span:.2f});')
        body.append(f'<div class="chatcol" style="top:{y}px">{"".join(rows)}</div>')
    elif k == "clock":
        body.append(f'<div class="clk" id="{sid}c" style="top:{y}px"><span id="{sid}a">{sc["a"]}</span><span class="b" id="{sid}b" style="opacity:0">{sc["b"]}</span></div>')
        js.append(f'tl.fromTo("#{sid}c",{{opacity:0,y:120}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{t0 + .2:.2f});')
        sw = t0 + sc.get("swap", 1.5)
        js.append(f'tl.to("#{sid}a",{{opacity:0,y:-60,duration:.3,ease:"power2.in"}},{sw:.2f});')
        js.append(f'tl.fromTo("#{sid}b",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(1.8)"}},{sw + .2:.2f});')
        if sc.get("pill"):
            body.append(f'<div class="clkp" id="{sid}p" style="top:{y + 380}px">{sc["pill"]}</div>')
            js.append(f'tl.fromTo("#{sid}p",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{sw + .5:.2f});')
    elif k == "steps":
        gap = sc.get("gap", 210)
        body.append(f'<div class="stl" id="{sid}l" style="top:{y + 55}px;height:{gap * (len(items) - 1)}px"></div>')
        js.append(f'tl.fromTo("#{sid}l",{{scaleY:0}},{{scaleY:1,duration:{max(.6, span * (len(items) - 1)):.2f},ease:"none"}},{lead:.2f});')
        for n, (num, ti, su) in enumerate(items):
            body.append(f'<div class="stp" id="{sid}p{n}" style="top:{y + n * gap}px;color:{fg}"><div class="sn">{num}</div><div><div class="st">{ti}</div><div class="ss">{su}</div></div></div>')
            js.append(f'tl.fromTo("#{sid}p{n}",{{opacity:0,x:-70}},{{opacity:1,x:0,duration:.45,ease:"back.out(1.5)"}},{lead + n * span:.2f});')
    elif k == "ticket":
        rows = "".join(f'<div class="tkr" id="{sid}r{n}"><span>{a}</span><b>{b}</b></div>' for n, (a, b) in enumerate(items))
        head = (f'<small>{sc["kicker"]}</small>' if sc.get("kicker") else "") + sc["head"]
        body.append(f'<div class="tk" id="{sid}k" style="top:{y}px;--bg:{bg}"><div class="tkh">{head}</div>{rows}</div>')
        js.append(f'tl.fromTo("#{sid}k",{{opacity:0,y:140,rotate:-3}},{{opacity:1,y:0,rotate:0,duration:.55,ease:"back.out(1.4)"}},{t0 + .2:.2f});')
        for n in range(len(items)):
            js.append(f'tl.fromTo("#{sid}r{n}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.35,ease:"power3.out"}},{lead + n * span:.2f});')
    elif k == "cal":
        cells = "".join(f'<div class="hd">{d}</div>' for d in "LMMJVSD") + '<div></div>' * sc.get("offset", 1)
        for d in range(1, 32):
            cls = "on" if d == sc["day"] else ("off" if d > sc.get("off", 99) else "")
            cells += f'<div class="cd {cls}" id="{sid}d{d}">{"<i id=%sr></i>" % sid if d == sc["day"] else ""}{d}</div>'
        body.append(f'<div class="cal" id="{sid}c" style="top:{y}px"><div class="calh">Décembre<span>{sc.get("tag", "")}</span></div><div class="calg">{cells}</div></div>')
        js.append(f'tl.fromTo("#{sid}c",{{opacity:0,y:140}},{{opacity:1,y:0,duration:.55,ease:"power3.out"}},{t0 + .2:.2f});')
        js.append(f'tl.fromTo("#{sid}r",{{scale:0}},{{scale:1,duration:.5,ease:"back.out(2.2)"}},{t0 + sc.get("ring", 1.4):.2f});')
        js.append(f'tl.to("#{sid}d{sc["day"]}",{{scale:1.25,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},{t0 + sc.get("ring", 1.4) + .5:.2f});')
    elif k == "note":
        ps = "".join(f'<p id="{sid}n{n}">{l}</p>' for n, l in enumerate(sc["lines"]))
        body.append(f'<div class="nt" id="{sid}k" style="top:{y}px"><div class="nth">{sc.get("head", "Message prêt à copier")}</div>{ps}</div>')
        js.append(f'tl.fromTo("#{sid}k",{{opacity:0,y:140,rotate:3}},{{opacity:1,y:0,rotate:-1.5,duration:.55,ease:"back.out(1.4)"}},{t0 + .2:.2f});')
        for n in range(len(sc["lines"])):
            js.append(f'tl.fromTo("#{sid}n{n}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{lead + n * span:.2f});')
    elif k == "bars":
        for n, (lab, val, pct, cb, cf) in enumerate(items):
            body.append(f'<div class="br" style="top:{y + n * 270}px;color:{fg}"><div class="brl" id="{sid}l{n}">{lab}</div><div class="brb" id="{sid}b{n}" style="width:{pct}%;background:{cb};color:{cf}">{val}</div></div>')
            at = lead + n * span
            js.append(f'tl.fromTo("#{sid}l{n}",{{opacity:0}},{{opacity:1,duration:.3}},{at:.2f});')
            js.append(f'tl.fromTo("#{sid}b{n}",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power3.out"}},{at + .1:.2f});')
    elif k == "gift":
        bc = sc.get("boxc", "#B91C1C")
        body.append(f'<div class="gf" style="top:{y}px"><div class="gcard" id="{sid}c"><b>{sc["big"]}</b><span>{sc["small"]}</span></div>'
                    f'<div class="gbox" id="{sid}x" style="background:{bc}"></div><div class="glid" id="{sid}l" style="background:{sc.get("lidc", "#991B1B")}"><i class="l"></i><i class="r"></i></div></div>')
        op = t0 + sc.get("open", 1.0)
        js.append(f'tl.fromTo("#{sid}x",{{opacity:0,y:160}},{{opacity:1,y:0,duration:.5,ease:"back.out(1.4)"}},{t0 + .15:.2f});')
        js.append(f'tl.fromTo("#{sid}l",{{opacity:0,y:160}},{{opacity:1,y:0,duration:.5,ease:"back.out(1.4)"}},{t0 + .15:.2f});')
        js.append(f'tl.fromTo("#{sid}c",{{opacity:0}},{{opacity:1,duration:.1}},{op:.2f});')
        js.append(f'tl.to("#{sid}l",{{y:-200,x:-250,rotate:-28,duration:.6,ease:"power2.out"}},{op:.2f});')
        js.append(f'tl.to("#{sid}c",{{y:-320,duration:.7,ease:"back.out(1.5)"}},{op + .2:.2f});')
    html = (f'<div id="{sid}" class="clip" data-start="{t0}" data-duration="{round(t1 - t0, 2)}" data-track-index="1" '
            f'style="background:{bg}"><div class="wrap">{"".join(body)}</div></div>')
    js.append(f'tl.to("#pb{i} b",{{scaleX:1,duration:{max(.3, t1 - t0):.2f},ease:"none"}},{t0:.2f});')
    return html, "\n".join(js)


def build(spec, voix):
    v3.scene = scene
    v3.build(spec, voix)
    p = gc.BASE / "build" / spec["slug"] / "index.html"
    page = p.read_text()
    if spec.get("decor") == "noel":
        dur = float(re.search(r'data-composition-id="main" data-start="0" data-duration="([\d.]+)"', page).group(1))
        page = decor_noel(page, dur)
        print("décor Noël : neige + guirlande")
    p.write_text(page)
