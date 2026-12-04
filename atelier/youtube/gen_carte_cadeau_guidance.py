"""Vidéo YouTube 1920x1080 : « Carte cadeau voyance et tarot : comment proposer une guidance à offrir à Noël »
(CONSEIL + offre de Noël · public guidance, vendredi 04/12/2026 — programme du 17/11 au 31/12/2026).
Usage : python3 gen_carte_cadeau_guidance.py <voix.wav> [DUR]  -> build/yt-carte-cadeau-guidance/
Voix : UN fichier (voix/2026-12-04_yt-carte-cadeau-guidance.mp3), paragraphes séparés par <break time="1.1s" />
(texte : carte_cadeau_guidance_paras.py) ; découpage sur les 9 plus longs silences, puis ancrage des ponctuations sur
les silences courts (fonction tm(), comme gen_offre_noel_guidance.py).
Structure NOUVELLE « la carte cadeau qui se construit en 4 décisions » : accroche = message privé « Je voudrais offrir
une guidance à ma sœur pour Noël. C'est possible ? » lisible dès l'image 0 -> 2 issues barrées -> 4 décisions, chacune
avec un suivi « 1 2 3 4 » en bas et une carte cadeau illustrée qui se remplit (offre, validité, utilisation, petit mot,
date d'envoi) -> CTA oral d'abonnement + offre à ~33 % -> message prêt à copier dans un téléphone -> « le format, jamais
un résultat » (À éviter / Préférez) -> « Dans GuidPilot » : réglages + parcours en 4 étapes (faits vérifiés en base le
04/12 : gift_card_settings, client_credits) -> récap 3 cartes -> offre de Noël (~25 s) -> écran de fin.
Aucune personne, aucun superlatif, aucune promesse de prédiction, jamais 49 ni 69 €.
"""
import ast, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from carte_cadeau_guidance_paras import PARAS

src = (HERE / "gen_offre_noel_therapeutes.py").read_text()
ns = {"__file__": str(HERE / "gen_offre_noel_therapeutes.py")}
_argv = sys.argv[:]
sys.argv = sys.argv[:2]
exec(src.split("\nT = {")[0], ns)
sys.argv = _argv
CSS, ATELIER, KIT, LOGO, LOGOW, E, LOCK, EXTRAS, EXTRA13 = (ns[k] for k in
    ("CSS", "ATELIER", "KIT", "LOGO", "LOGOW", "E", "LOCK", "EXTRAS", "EXTRA13"))
pop, setv = ns["pop"], ns["setv"]
r2 = lambda x: round(x, 2)

WAV = sys.argv[1]
# ---------- découpage en paragraphes (9 longs silences)
out = subprocess.run(["ffmpeg", "-i", WAV, "-af", "silencedetect=noise=-35dB:d=0.45", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", WAV], capture_output=True, text=True).stdout)
gaps = [(e - s, s, e) for s, e in zip(st, en) if s > 0.5 and e < total - 0.3]
n = len(PARAS)
cut = sorted(sorted(gaps, reverse=True)[: n - 1], key=lambda g: g[1])
ST = [0.1] + [g[2] for g in cut]
EN = [g[1] for g in cut] + [total - 0.15]
B = [0.0] + [r2((g[1] + g[2]) / 2) for g in cut]
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else r2(total + 4.2)
print("silences :", [r2(g[0]) for g in cut]); print("débuts :", [r2(x) for x in ST]); print("total", total)

out = subprocess.run(["ffmpeg", "-i", WAV, "-af", "silencedetect=noise=-32dB:d=0.16", "-f", "null", "-"], capture_output=True, text=True).stderr
SIL = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]


def anchors(i):
    txt, a, b = PARAS[i], ST[i], EN[i]
    L = len(txt)
    pts = [(0, a)]
    for m in re.finditer(r"[.,:?;»]\s", txt):
        c = m.end()
        est = a + (b - a) * c / L
        cand = [s for s in SIL if a < s < b and abs(s - est) < 1.1 and s > pts[-1][1] + .2]
        if cand:
            pts.append((c, min(cand, key=lambda s: abs(s - est))))
    pts.append((L, b))
    return pts


ANC = [anchors(i) for i in range(n)]


def tm(i, phrase, occ=1):
    txt = PARAS[i]
    k = -1
    for _ in range(occ):
        k = txt.index(phrase, k + 1)
    pts = ANC[i]
    for (c0, t0), (c1, t1) in zip(pts, pts[1:]):
        if c0 <= k <= c1:
            return r2(t0 + (t1 - t0) * (k - c0) / max(1, c1 - c0))
    return r2(EN[i])


EXTRA = """
.hk04{position:absolute;left:0;right:0;top:100px;text-align:center}
.hk04 .tg{display:inline-block;padding:12px 32px;border-radius:999px;background:#1E293B;border:2px solid #475569;color:#E2E8F0;font-weight:800;font-size:32px}
.msg04{position:absolute;left:250px;right:250px;top:215px;border-radius:40px 40px 40px 10px;background:#fff;padding:40px 56px;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.msg04 small{display:flex;align-items:center;gap:14px;font-weight:700;font-size:28px;color:#64748B}
.msg04 small i{font-style:normal;display:inline-flex;width:40px;height:40px;border-radius:50%;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:22px}
.msg04 b{display:block;font-weight:800;font-size:72px;line-height:1.1;letter-spacing:-.03em;color:#0F172A;margin-top:16px}
.msg04 b span{color:#2563EB}
.bad04{position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center;gap:30px}
.bad04 div{position:relative;padding:24px 40px;border-radius:24px;background:#1E293B;border:3px dashed #64748B;color:#E2E8F0;font-weight:800;font-size:38px}
.bad04 div s{position:absolute;left:20px;right:20px;top:50%;height:6px;border-radius:3px;background:#F87171;transform-origin:left center}
.go04{position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center;gap:30px}
.go04 div{display:flex;align-items:center;gap:18px;padding:24px 42px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:42px}
.go04 div i{font-style:normal;display:flex;width:56px;height:56px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:30px}
/* en-tête des décisions */
.dh04{position:absolute;left:110px;top:105px;width:900px}
.dh04 .k{display:inline-flex;align-items:center;gap:16px;font-weight:800;font-size:30px;letter-spacing:.12em;text-transform:uppercase}
.dh04 .k b{display:inline-flex;width:62px;height:62px;border-radius:50%;align-items:center;justify-content:center;font-size:34px;letter-spacing:0}
.dh04 .t{font-weight:800;font-size:84px;line-height:1.04;letter-spacing:-.035em;margin-top:22px}
.light .dh04 .k,.cream .dh04 .k{color:#2563EB}.light .dh04 .k b,.cream .dh04 .k b{background:#0F172A;color:#E9C46A}
.light .dh04 .t,.cream .dh04 .t{color:#0F172A}.light .dh04 .t span,.cream .dh04 .t span{color:#2563EB}
.blue .dh04 .k,.navy .dh04 .k{color:#BFDBFE}.blue .dh04 .k b,.navy .dh04 .k b{background:#fff;color:#1D4ED8}
.blue .dh04 .t,.navy .dh04 .t{color:#fff}.blue .dh04 .t span,.navy .dh04 .t span{color:#FDE68A}
/* options / lignes à gauche */
.op04{position:absolute;left:110px;top:430px;width:900px;display:flex;flex-direction:column;gap:24px}
.op04 .o{display:flex;align-items:center;gap:28px;padding:26px 34px;border-radius:28px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 14px 36px rgba(15,23,42,.07)}
.op04 .o i{font-style:normal;flex:none;display:flex;width:84px;height:84px;border-radius:24px;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:44px;font-weight:800}
.op04 .o b{display:block;font-weight:800;font-size:42px;color:#0F172A;line-height:1.1}
.op04 .o small{display:block;font-weight:700;font-size:30px;color:#64748B;margin-top:6px}
.op04 .o.on{border-color:#2563EB}
/* carte cadeau illustrée */
.gc04{position:absolute;left:1110px;top:250px;width:700px;border-radius:34px;background:#FFFBEF;border:4px solid #E9C46A;box-shadow:0 30px 80px rgba(15,23,42,.22);overflow:hidden}
.gc04 .hd{display:flex;justify-content:space-between;align-items:center;padding:28px 36px;background:#E9C46A;color:#0F172A}
.gc04 .hd b{font-weight:800;font-size:38px;letter-spacing:.04em}
.gc04 .hd small{font-weight:700;font-size:24px;padding:6px 16px;border-radius:999px;background:#0F172A;color:#E9C46A}
.gc04 .nm{padding:24px 36px 6px;font-weight:700;font-size:28px;color:#6B4E16}
.gc04 .rw{display:flex;align-items:center;gap:20px;padding:20px 36px;border-top:2px dashed #E7DFC9;font-size:32px}
.gc04 .rw u{text-decoration:none;flex:none;width:200px;font-weight:700;color:#6B4E16}
.gc04 .rw em{font-style:normal;flex:1;height:34px;border-radius:10px;background:#F1E7CF}
.gc04 .rw b{font-weight:800;color:#0F172A}
.gc04 .cd{margin:16px 36px 30px;padding:16px 24px;border-radius:18px;background:#0F172A;color:#E9C46A;font-weight:800;font-size:34px;letter-spacing:.12em;text-align:center}
.il04{position:absolute;padding:6px 18px;border-radius:999px;background:#fff;border:2px solid #E2E8F0;color:#64748B;font-weight:700;font-size:22px}
/* suivi des 4 décisions */
.tr04{position:absolute;left:110px;right:110px;top:950px;display:flex;gap:20px}
.tr04 div{flex:1;display:flex;align-items:center;gap:16px;padding:16px 26px;border-radius:999px;font-weight:800;font-size:28px}
.tr04 div i{font-style:normal;flex:none;display:flex;width:44px;height:44px;border-radius:50%;align-items:center;justify-content:center;font-size:24px}
.light .tr04 div,.cream .tr04 div{background:#fff;border:2px solid #E2E8F0;color:#94A3B8}.light .tr04 div i,.cream .tr04 div i{background:#E2E8F0;color:#64748B}
.light .tr04 div.on,.cream .tr04 div.on{border-color:#2563EB;color:#0F172A}.light .tr04 div.on i,.cream .tr04 div.on i{background:#2563EB;color:#fff}
.light .tr04 div.ok,.cream .tr04 div.ok{color:#15803D}.light .tr04 div.ok i,.cream .tr04 div.ok i{background:#DCFCE7;color:#15803D}
.blue .tr04 div{background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);color:#BFDBFE}.blue .tr04 div i{background:rgba(255,255,255,.2);color:#fff}
.blue .tr04 div.on{background:#fff;color:#1D4ED8}.blue .tr04 div.on i{background:#1D4ED8;color:#fff}
.blue .tr04 div.ok{color:#fff}.blue .tr04 div.ok i{background:#16A34A;color:#fff}
/* printemps */
.sp04{position:absolute;left:1110px;top:790px;width:700px;display:flex;gap:20px}
.sp04 div{flex:1;padding:20px 26px;border-radius:24px;font-weight:800;font-size:30px;line-height:1.2}
.sp04 .a{background:#fff;border:2px solid #E7DFC9;color:#6B4E16}
.sp04 .b{background:#DCFCE7;border:2px solid #86EFAC;color:#15803D}
/* remise : carte centrale + enveloppe */
.gc04.big{left:150px;top:360px;width:820px}
.gc04 .mw{margin:6px 36px 0;padding:22px 28px;border-radius:20px;background:#fff;border:2px solid #E7DFC9;font-weight:700;font-size:34px;font-style:italic;color:#334155}
.sd04{position:absolute;left:1080px;top:350px;width:730px;display:flex;flex-direction:column;gap:22px}
.sd04 div{display:flex;align-items:center;gap:24px;padding:24px 34px;border-radius:28px;background:#fff;color:#0F172A;font-weight:800;font-size:38px;line-height:1.15;box-shadow:0 20px 50px rgba(0,0,0,.18)}
.sd04 div i{font-style:normal;flex:none;display:flex;width:80px;height:80px;border-radius:22px;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:42px}
.sd04 div.g{background:#E9C46A}.sd04 div.g i{background:#0F172A;color:#E9C46A}
/* téléphone : message à copier */
.ph04{position:absolute;left:150px;top:300px;width:620px;height:620px;border-radius:56px;background:#0F172A;padding:22px;box-shadow:0 30px 80px rgba(15,23,42,.3)}
.ph04 .sc{width:100%;height:100%;border-radius:40px;background:#F6F8FC;padding:34px 30px;position:relative}
.ph04 .tp{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:26px;color:#0F172A}
.ph04 .tp span{padding:6px 16px;border-radius:999px;background:#E9C46A;color:#0F172A;font-size:22px}
.ph04 .tx{margin-top:24px;padding:28px 30px;border-radius:26px;background:#fff;border:2px solid #E2E8F0;font-weight:700;font-size:29px;line-height:1.36;color:#0F172A}
.ph04 .tx em{font-style:normal;color:#2563EB}
.ph04 .cp{position:absolute;left:30px;right:30px;bottom:30px;padding:18px;border-radius:20px;background:#2563EB;color:#fff;text-align:center;font-weight:800;font-size:30px}
.rr04{position:absolute;left:900px;right:110px;top:320px;display:flex;flex-direction:column;gap:30px}
.rr04 .c{padding:30px 36px;border-radius:28px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 14px 36px rgba(15,23,42,.07)}
.rr04 .c small{display:block;font-weight:800;font-size:26px;letter-spacing:.1em;text-transform:uppercase;color:#64748B}
.rr04 .c b{display:block;font-weight:800;font-size:42px;line-height:1.15;color:#0F172A;margin-top:10px}
.rr04 .c.g{background:#FFFBEF;border-color:#E9C46A}.rr04 .c.g small{color:#B7791F}
.rr04 .x{position:relative;display:inline-block;margin-top:12px;font-weight:800;font-size:34px;color:#94A3B8}
.rr04 .x s{position:absolute;left:-6px;right:-6px;top:50%;height:5px;border-radius:3px;background:#F87171;transform-origin:left center}
/* le format, jamais un résultat */
.vs04{position:absolute;left:110px;right:110px;top:380px;display:flex;gap:40px}
.vs04 .c{flex:1;border-radius:34px;padding:40px 46px;min-height:380px}
.vs04 .c small{display:inline-flex;align-items:center;gap:14px;font-weight:800;font-size:30px;letter-spacing:.1em;text-transform:uppercase}
.vs04 .c b{display:block;font-weight:800;font-size:54px;line-height:1.15;letter-spacing:-.02em;margin-top:30px}
.vs04 .c em{display:block;font-style:normal;font-weight:700;font-size:30px;margin-top:24px}
.vs04 .no{background:#1E293B;border:3px solid #475569}.vs04 .no small{color:#FCA5A5}.vs04 .no b{color:#CBD5E1;text-decoration:line-through;text-decoration-color:#F87171;text-decoration-thickness:5px}.vs04 .no em{color:#94A3B8}
.vs04 .ye{background:#fff}.vs04 .ye small{color:#15803D}.vs04 .ye b{color:#0F172A}.vs04 .ye em{color:#475569}
.vsT{position:absolute;left:0;right:0;top:130px;text-align:center}
.vsT .k{display:inline-block;padding:12px 32px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:30px}
.vsT .t{font-weight:800;font-size:84px;letter-spacing:-.035em;color:#fff;margin-top:24px}
.vsT .t span{color:#E9C46A}
/* dans GuidPilot */
.sg04{position:absolute;left:110px;top:330px;width:700px;border-radius:30px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.1);overflow:hidden}
.sg04 .hd{display:flex;justify-content:space-between;align-items:center;padding:26px 34px;background:#F1F5F9;font-weight:800;font-size:34px;color:#0F172A}
.sg04 .hd small{font-weight:700;font-size:22px;color:#64748B}
.sg04 .rw{display:flex;align-items:center;justify-content:space-between;padding:28px 34px;border-top:2px solid #E2E8F0;font-weight:700;font-size:34px;color:#334155}
.sg04 .rw i{font-style:normal;display:flex;width:52px;height:52px;border-radius:14px;background:#DCFCE7;color:#15803D;align-items:center;justify-content:center;font-size:30px;font-weight:800}
.sg04 .rw b{padding:8px 20px;border-radius:999px;background:#EFF6FF;color:#2563EB;font-size:30px}
.fl04{position:absolute;left:900px;right:110px;top:300px;display:flex;flex-direction:column;gap:22px}
.fl04 div{display:flex;align-items:center;gap:26px;padding:24px 32px;border-radius:26px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 14px 36px rgba(15,23,42,.07)}
.fl04 div i{font-style:normal;flex:none;display:flex;width:68px;height:68px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:34px;font-weight:800}
.fl04 div b{display:block;font-weight:800;font-size:38px;color:#0F172A;line-height:1.1}
.fl04 div small{display:block;font-weight:700;font-size:27px;color:#64748B;margin-top:6px}
.fl04 div.g{background:#FFFBEF;border-color:#E9C46A}
"""

body, js = "", ""


def clip(id_, cls, a, b, inner, logo=None):
    lg = logo if logo is not None else (LOGOW if cls in ("navy", "blue") else LOGO)
    return f'''
<div id="{id_}" class="clip {cls}" data-start="{r2(a)}" data-duration="{r2(b - a)}" data-track-index="1">
  {lg}
{inner}
</div>'''


TRK = ["Quoi offrir", "Les conditions", "L'arrivée", "L'annonce"]


def tracker(cur):
    h = "".join(f'<div class="{"ok" if k < cur else ("on" if k == cur else "")}"><i>{"✓" if k < cur else k + 1}</i>{t}</div>'
                for k, t in enumerate(TRK))
    return f'<div class="tr04">{h}</div>'


def head(id_, num, t):
    return f'''<div class="dh04"><div class="k hid" id="{id_}k"><b>{num}</b>Décision {num} sur 4</div><div class="t hid" id="{id_}t">{t}</div></div>'''


def head_js(id_, a):
    return (f'tl.fromTo("#{id_}k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n'
            + pop(f"#{id_}t", a + .2, E, 40))


def card(id_, rows, extra="", cls="", top=None, il=True):
    rw = "".join(f'<div class="rw"><u>{lab}</u>{"<b class=hid id=" + id_ + str(k) + ">" + val + "</b>" if val else "<em></em>"}</div>'
                 for k, (lab, val) in enumerate(rows))
    st = f' style="top:{top}px"' if top else ""
    tag = '<span class="il04" style="right:18px;bottom:-52px">Illustration</span>' if il else ""
    return f'''<div class="gc04 {cls}" id="{id_}"{st}><div class="hd"><b>🎁 CARTE CADEAU</b><small>Guidance</small></div>
    <div class="nm">Votre nom · Tarologue</div>{rw}{extra}</div>'''


# ---------- 0 : accroche (message lisible dès l'image 0)
P = 0
t_imp, t_dv = tm(P, "Si vous improvisez"), tm(P, "Dans cette vidéo")
body += clip("a", "navy", 0, B[1], '''
  <div class="hk04"><div class="tg">Tarologue · Voyante · Médium</div></div>
  <div class="msg04" id="am"><small><i>✉</i>Message privé · décembre, 21:12</small>
    <b>« Je voudrais offrir une guidance à ma sœur pour Noël. <span>C'est possible&nbsp;?</span> »</b></div>
  <div class="bad04" id="ab"><div class="hid" id="ab1">Un bon cadeau bricolé le soir<s id="ab1s"></s></div>
    <div class="hid" id="ab2">Elle cherche ailleurs<s id="ab2s"></s></div></div>
  <div class="go04"><div class="hid" id="ag1"><i>4</i>décisions</div><div class="hid" id="ag2"><i>✎</i>1 message prêt à copier</div></div>''')
js += f'tl.from("#am",{{scale:.96,duration:.6,ease:"{E}"}},0.05);\n'
js += f'tl.to("#am",{{scale:1.03,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{tm(P, "En décembre")});\n'
js += pop("#ab1", tm(P, "vous bricolez"), "back.out(1.8)") + pop("#ab2", tm(P, "ou la personne"), "back.out(1.8)")
js += f'tl.fromTo("#ab1s",{{scaleX:0}},{{scaleX:1,duration:.35}},{r2(tm(P, "ou la personne") - .2)});\n'
js += f'tl.fromTo("#ab2s",{{scaleX:0}},{{scaleX:1,duration:.35}},{r2(tm(P, "Dans cette") - .3)});\n'
js += f'tl.to("#ab",{{opacity:0,y:-30,duration:.4}},{r2(t_dv)});\n'
js += pop("#ag1", tm(P, "quatre décisions"), "back.out(1.8)") + pop("#ag2", tm(P, "un message"), "back.out(1.8)")
js += f'tl.to("#am",{{y:-20,opacity:.55,duration:.5}},{r2(t_dv)});\n'

# ---------- 1 : décision 1, ce que l'on offre
P, a = 1, B[1]
body += clip("d1", "light", a, B[2], head("d1", 1, "Ce que l'on <span>offre</span>") + '''
  <div class="op04"><div class="o hid" id="d1a"><i>✍</i><div><b>Une guidance écrite</b><small>Se reçoit à distance</small></div></div>
    <div class="o hid" id="d1b"><i>🎥</i><div><b>Un tirage en visio · 30 min</b><small>Un rendez-vous à caler</small></div></div>
    <div class="o hid" id="d1c"><i>€</i><div><b>Un montant</b><small>Elle l'utilise comme elle veut</small></div></div></div>
  ''' + card("g1", [("Offre", "Guidance écrite"), ("Valable", ""), ("Utilisation", "")]) + tracker(0))
js += head_js("d1", a) + pop(".tr04", a + .3, E, 20)
js += f'tl.fromTo("#g1",{{opacity:0,y:60,rotation:4}},{{opacity:1,y:0,rotation:2,duration:.7,ease:"{E}"}},{r2(a + .4)});\n'
js += pop("#d1a", tm(P, "une guidance écrite")) + pop("#d1b", tm(P, "ou un tirage"))
js += pop("#g10", tm(P, "une guidance écrite") + .3, "back.out(2)")
js += f'tl.to("#d1a",{{borderColor:"#2563EB",duration:.3}},{tm(P, "Le format")});\n'
js += f'tl.to("#d1b",{{borderColor:"#2563EB",duration:.3}},{tm(P, "un tirage en visio demande")});\n'
js += pop("#d1c", tm(P, "proposer un montant"))

# ---------- 2 : décision 2, les conditions
P, a = 2, B[2]
body += clip("d2", "cream", a, B[3], head("d2", 2, "Les conditions, <span>écrites dès le départ</span>") + '''
  <div class="op04"><div class="o hid" id="d2a"><i>📅</i><div><b>Une durée de validité</b><small>Par exemple 6 mois ou 1 an</small></div></div>
    <div class="o hid" id="d2b"><i>#</i><div><b>Comment l'utiliser</b><small>On réserve avec un code</small></div></div>
    <div class="o hid" id="d2c"><i>↻</i><div><b>Rendez-vous déplacé</b><small>Une règle claire, écrite</small></div></div></div>
  ''' + card("g2", [("Offre", "Guidance écrite"), ("Valable", "1 an"), ("Utilisation", "Code à la réservation")],
             '<div class="cd hid" id="g2c">CODE · NOEL-7K2P</div>', top=220, il=False) + '''
  <div class="sp04"><div class="a hid" id="d2s1">🌱 Avril&nbsp;: la carte ressort d'un tiroir</div><div class="b hid" id="d2s2">✓ Tout est déjà écrit</div></div>''' + tracker(1))
js += head_js("d2", a) + f'tl.set("#g2",{{rotation:2}},{r2(a)});\n' + setv("#g20", a)
js += pop("#d2a", tm(P, "Une durée")) + pop("#g21", tm(P, "six mois") + .2, "back.out(2)")
js += pop("#d2b", tm(P, "La façon")) + pop("#g22", tm(P, "on réserve"), "back.out(2)") + pop("#g2c", tm(P, "avec un code"), "back.out(2)")
js += pop("#d2c", tm(P, "Et une règle"))
js += pop("#d2s1", tm(P, "au printemps") - .3, "back.out(1.8)") + pop("#d2s2", tm(P, "quand la carte") + .4, "back.out(1.8)")

# ---------- 3 : CTA oral + offre (~33 %)
P, a = 3, B[3]
body += clip("cta", "navy", a, B[4], '''
  <div class="ctaC" style="top:110px"><div class="k hid" id="ck">CES CONSEILS VOUS AIDENT&nbsp;?</div>
    <div class="b hid" id="cb2">2 vidéos par semaine<br/><span>pour les praticiennes en guidance</span></div>
    <div class="ytb hid" id="cy"><i></i>Abonnez-vous</div></div>
  <div class="gift hid" id="cg" style="top:680px"><div>🎁 Jusqu'au 31 décembre&nbsp;: 1 an de GuidPilot pour 99&nbsp;€, payé une fois</div></div>
  <div class="dsc hid" id="cd" style="top:840px">↓ <span><b>Le lien</b> est en 1re ligne de la description</span></div>''')
js += pop("#ck", a + .1, E) + pop("#cb2", a + .4, E, 40) + pop("#cy", tm(P, "abonnez-vous"), "back.out(2)")
js += f'tl.to("#cy",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(tm(P, "abonnez-vous") + .8)});\n'
js += pop("#cg", tm(P, "Et jusqu'au") - .1, "back.out(1.8)") + pop("#cd", tm(P, "Le lien"))

# ---------- 4 : décision 3, l'arrivée de la carte
P, a = 4, B[4]
body += clip("d3", "blue", a, B[5], head("d3", 3, "Comment <span>la carte arrive</span>").replace('class="dh04"', 'class="dh04" style="width:1700px"') + '''
  ''' + card("g3", [("Pour", "Julie"), ("De la part de", "Claire")],
             '<div class="mw hid" id="g3m">« Joyeux Noël, avec toute mon affection. »</div><div class="cd">CODE · NOEL-7K2P</div>',
             cls="big", il=False) + '''
  <span class="il04 hid" id="g3i" style="left:150px;top:880px">Illustration · prénoms fictifs</span>
  <div class="sd04"><div class="hid" id="d3a"><i>✨</i>Une carte à votre nom</div>
    <div class="hid" id="d3b"><i>✎</i>Un petit mot personnel</div>
    <div class="g hid" id="d3c"><i>📅</i>Envoyée le 25 décembre</div>
    <div class="hid" id="d3d"><i>✉</i>Directement à la personne qui la reçoit</div></div>''' + tracker(2))
js += head_js("d3", a) + pop(".gc04.big", a + .35, E, 60) + pop("#g3i", a + .6)
js += pop("#d3a", tm(P, "une carte à votre nom"), "back.out(1.8)")
js += pop("#d3b", tm(P, "avec un petit mot"), "back.out(1.8)") + pop("#g3m", tm(P, "avec un petit mot") + .2, "back.out(1.8)")
js += pop("#g30", tm(P, "avec un petit mot") + .5) + pop("#g31", tm(P, "avec un petit mot") + .7)
js += pop("#d3c", tm(P, "le jour de Noël") - .2, "back.out(1.8)") + pop("#d3d", tm(P, "directement chez"), "back.out(1.8)")

# ---------- 5 : décision 4, l'annoncer + message à copier
P, a = 5, B[5]
body += clip("d4", "light", a, B[6], head("d4", 4, "<span>L'annoncer</span>").replace('class="dh04"', 'class="dh04" style="left:900px"') + '''
  <div class="ph04 hid" id="d4p"><div class="sc"><div class="tp">Votre publication<span>À copier</span></div>
    <div class="tx">🎁 Pour Noël, vous pouvez <em>offrir une guidance.</em><br/>La carte cadeau s'achète en ligne, et elle est valable un an.<br/>Le lien est dans ma bio.</div>
    <div class="cp">⧉ Message prêt à copier</div></div></div>
  <div class="rr04" style="top:400px"><div class="c hid" id="d4a"><small>Où</small><b>Vos réseaux + vos clientes fidèles</b></div>
    <div class="c g hid" id="d4b"><small>Date limite d'achat</small><b>Par exemple le 20 décembre</b>
      <div class="x hid" id="d4x">Tout gérer le 24 au soir<s id="d4xs"></s></div></div></div>''' + tracker(3))
js += head_js("d4", a) + pop("#d4a", tm(P, "Un message court"), "back.out(1.8)")
js += pop("#d4p", tm(P, "Par exemple") - .2, E, 60)
js += f'tl.to("#d4p",{{scale:1.03,duration:.4,yoyo:true,repeat:1}},{tm(P, "Le lien est")});\n'
js += pop("#d4b", tm(P, "Et fixez"), "back.out(1.8)") + pop("#d4x", tm(P, "pour ne pas"))
js += f'tl.fromTo("#d4xs",{{scaleX:0}},{{scaleX:1,duration:.35}},{r2(tm(P, "vingt-quatre") + .2)});\n'

# ---------- 6 : le format, jamais un résultat
P, a = 6, B[6]
body += clip("fm", "navy", a, B[7], '''
  <div class="vsT"><div class="k hid" id="fmk">Un dernier point</div><div class="t hid" id="fmt">Le format, <span>jamais un résultat</span></div></div>
  <div class="vs04"><div class="c no hid" id="fmn"><small>✕ À éviter</small><b>« Découvrez ce que 2027 vous réserve »</b><em>Une promesse que personne ne peut garantir</em></div>
    <div class="c ye hid" id="fmy"><small>✓ Préférez</small><b>« Une guidance écrite, livrée sous 5 jours »</b><em>Un moment d'écoute, un format clair</em></div></div>''')
js += pop("#fmk", a + .05, "back.out(2)") + pop("#fmt", a + .35, E, 40)
js += pop("#fmn", tm(P, "jamais un résultat") - .2, E, 50) + pop("#fmy", tm(P, "On offre"), E, 50)

# ---------- 7 : dans GuidPilot
P, a = 7, B[7]
body += clip("gp", "light", a, B[8], '''
  <div class="hdr" style="top:100px"><div class="chap hid" id="gpk"><b>✓</b>Dans GuidPilot</div>
    <div class="h hid" id="gph" style="color:#0F172A">Les cartes cadeaux <span>existent déjà</span></div></div>
  <div class="sg04 hid" id="gps"><div class="hd">Cartes cadeaux · réglages<small>Illustration</small></div>
    <div class="rw">Prestations proposées<i class="hid" id="gs1">✓</i></div>
    <div class="rw">Montants proposés<i class="hid" id="gs2">✓</i></div>
    <div class="rw">Durée de validité<b class="hid" id="gs3">12 mois</b></div></div>
  <div class="fl04"><div class="hid" id="gf1"><i>1</i><span><b>Achetée depuis votre page</b><small>Réglée en ligne</small></span></div>
    <div class="hid" id="gf2"><i>2</i><span><b>Le code arrive par e-mail</b><small>Avec le petit mot de celle qui offre</small></span></div>
    <div class="g hid" id="gf3"><i>3</i><span><b>Envoi le jour choisi</b><small>Par exemple le 25 décembre</small></span></div>
    <div class="hid" id="gf4"><i>4</i><span><b>Elle réserve avec son code</b><small>Depuis votre page</small></span></div></div>''')
js += pop("#gpk", a + .05) + pop("#gph", a + .25, E, 40) + pop("#gps", tm(P, "Vous choisissez"), E, 50)
js += pop("#gs1", tm(P, "les prestations"), "back.out(2.5)") + pop("#gs2", tm(P, "ou les montants"), "back.out(2.5)") + pop("#gs3", tm(P, "et la durée"), "back.out(2.5)")
js += pop("#gf1", tm(P, "La carte s'achète"), "back.out(1.6)", 40) + pop("#gf2", tm(P, "Le code arrive"), "back.out(1.6)", 40)
js += pop("#gf3", tm(P, "et peut être envoyé"), "back.out(1.6)", 40) + pop("#gf4", tm(P, "Ensuite"), "back.out(1.6)", 40)

# ---------- 8 : récap
P, a = 8, B[8]
rc = [("Une ou deux prestations<br/><span>simples à offrir</span>", "une ou deux", ""),
      ("Des conditions écrites,<br/><span>avec une durée de validité</span>", "Des conditions", ""),
      ("Un message court<br/><span>et une date limite</span>", "Et un message", " g")]
rcs = "".join(f'<div class="rcard{c} hid" id="rc{i}"><b>{i + 1}</b><div>{t}</div></div>' for i, (t, _, c) in enumerate(rc))
body += clip("r", "light", a, B[9], f'''
  <div class="hdr" style="top:130px"><div class="chap hid" id="rk"><b>✓</b>En résumé · Votre carte cadeau</div></div>
  <div class="rc">{rcs}</div>''')
js += pop("#rk", a + .05, E) + "".join(pop(f"#rc{i}", tm(P, k) - .05, y=50) for i, (_, k, _) in enumerate(rc))

# ---------- 9 : offre de Noël puis écran de fin
P, a = 9, B[9]
tz = r2(EN[9] + .3)
body += clip("o", "navy", a, tz, '''
  <img src="assets/logo_blanc.png" alt="GuidPilot" style="position:absolute;left:50%;top:40px;width:280px;margin-left:-140px" />
  <div class="top14 hid" id="o14" style="top:140px"><div>Pour commencer&nbsp;: 14 jours gratuits · sans carte bancaire</div></div>
  <div class="xm hid" id="ox" style="top:250px"><div class="k">🎁 OFFRE DE NOËL · JUSQU'AU 31 DÉCEMBRE</div>
    <div class="p">1 an pour <span>99&nbsp;€</span></div>
    <div class="s">payé une seule fois</div>
    <div class="c hid" id="oc">au lieu de 29&nbsp;€/mois, soit 348&nbsp;€ sur un an</div>
    <div class="np hid" id="on">✓ Aucun prélèvement automatique · au bout d'un an, vous choisissez</div></div>
  <div class="dsc hid" id="od" style="top:910px">↓ <span><b>Le lien</b> est dans la description</span></div>''', logo="")
js += pop("#o14", tm(P, "commencez par"), "back.out(2)") + pop("#ox", tm(P, "Et jusqu'au"), E, 40)
js += pop("#oc", tm(P, "au lieu de"), "back.out(1.8)") + pop("#on", tm(P, "Aucun prélèvement"), "back.out(1.8)")
js += pop("#od", tm(P, "Le lien"), "back.out(2)")
body += f'''
<div id="z" class="clip navy" data-start="{tz}" data-duration="{r2(DUR - tz)}" data-track-index="1">
  <div class="center hid" id="z6" style="top:220px"><img src="assets/logo_blanc.png" alt="GuidPilot" style="width:380px;display:block" />
    <div class="endo">🎁 1 an pour 99&nbsp;€</div>
    <div class="endd">Jusqu'au 31 décembre · payé une fois</div>
    <div class="url" style="font-size:44px">guidpilot.fr/offre-fondatrice</div>
    <div class="sub hid" id="z9"><i></i>Abonnez-vous : 2 vidéos par semaine</div>
  </div>
</div>'''
js += f'tl.fromTo("#z6",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.6,ease:"back.out(1.5)"}},{r2(tz + .05)});\n'
js += pop("#z9", tz + .5) + f'tl.to("#z9",{{scale:1.06,duration:.45,yoyo:true,repeat:2,ease:"sine.inOut"}},{r2(tz + 1.1)});\n'

html = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="vendor/gsap.min.js"></script><style>{CSS}{EXTRAS}{EXTRA13}{EXTRA}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1920" data-height="1080">
<div class="aibadge">Voix off générée par IA</div>
<audio id="voix" src="assets/voix.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
{body}
</div>
<script>
const tl=gsap.timeline({{paused:true}});
gsap.set(".hid",{{opacity:0}});
{js}
window.__timelines["main"]=tl;
</script></body></html>'''
d = ATELIER / "build" / "yt-carte-cadeau-guidance"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png"): shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(WAV, d / "assets" / "voix.wav")
(d / "index.html").write_text(html)
print("ok", d, DUR, "CTA", r2(ST[3]), f"({ST[3] / total:.0%})", "fin", tz)
