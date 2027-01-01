"""Vidéo YouTube 1920x1080 : « Comment rédiger une guidance écrite de tarot ou de voyance : la structure en 5 parties »
(CONSEIL · public guidance, vendredi 01/01/2027 — premier vendredi après la fin de l'offre de Noël : aucun prix, aucune offre).
Usage : python3 gen_guidance_ecrite.py <voix.wav> [DUR]  -> build/yt-guidance-ecrite/
Voix : UN fichier (voix/2027-01-01_yt-guidance-ecrite.mp3), 11 paragraphes séparés par <break time="1.1s" />
(texte : guidance_ecrite_paras.py) ; découpage sur les 10 plus longs silences + tm() (repris de gen_janvier_guidance.py).
Structure NOUVELLE « la guidance qui se construit sur le téléphone » : accroche = message de cliente
« J'ai lu votre guidance 3 fois. » lisible dès l'image 0 + téléphone avec un pavé de texte gris illisible ;
puis 5 parties (en-tête « Partie x sur 5 » + conseils à gauche) pendant qu'à droite, sur un téléphone, la guidance
d'exemple se construit bloc par bloc (question, tirage, lecture, pistes, cadre) ; CTA oral d'abonnement à ~30 % ;
livraison (long message privé barré vs mot court + guidance rangée à son nom) ; Dans GuidPilot (éditeur, brouillon
invisible -> livrée + notification, espace privé, notes personnelles jamais visibles ; capture démo guid.png) ;
récap en 5 cases ; fin « 14 jours gratuits, sans carte bancaire » + abonnement.
Faits vérifiés en base le 01/01/2027 : table guidances (title, content, status, delivered_at, viewed_at, audio_path,
appointment_id) ; tutoriel 5.4 (éditeur avec titres et paragraphes, brouillon jamais visible, notification à la livraison).
Aucune personne, aucun prix, aucune offre de Noël (terminée le 31/12/2026), aucune promesse de prédiction, aucun superlatif.
"""

import pathlib, re, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from guidance_ecrite_paras import PARAS

src = (HERE / "gen_offre_noel_therapeutes.py").read_text()
ns = {"__file__": str(HERE / "gen_offre_noel_therapeutes.py")}
_argv = sys.argv[:]
sys.argv = sys.argv[:2]
exec(src.split("\nT = {")[0], ns)
sys.argv = _argv
CSS, ATELIER, KIT, LOGO, LOGOW, E, EXTRAS, EXTRA13 = (ns[k] for k in
    ("CSS", "ATELIER", "KIT", "LOGO", "LOGOW", "E", "EXTRAS", "EXTRA13"))
pop = ns["pop"]
r2 = lambda x: round(x, 2)
cc = (HERE / "gen_carte_cadeau_therapeutes.py").read_text()
ns2 = {}
exec(cc[cc.index('EXTRA = """'):cc.index("\nbody, js")], ns2)
EXTRA08 = ns2["EXTRA"]
jg = (HERE / "gen_janvier_guidance.py").read_text()
ns3 = {}
exec(jg[jg.index('\nEXTRA = """') + 1:jg.index("\nbody, js")], ns3)
EXTRA25 = ns3["EXTRA"]

WAV = sys.argv[1]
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
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else r2(total + 4.0)
print("silences :", [r2(g[0]) for g in cut]); print("débuts :", [r2(x) for x in ST]); print("total", total)

out = subprocess.run(["ffmpeg", "-i", WAV, "-af", "silencedetect=noise=-32dB:d=0.16", "-f", "null", "-"], capture_output=True, text=True).stderr
SIL = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]


def anchors(i):
    txt, a, b = PARAS[i], ST[i], EN[i]
    L = len(txt)
    pts = [(0, a)]
    for m in re.finditer(r"[.,:?;»…]\s", txt):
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
/* accroche */
.hk01{position:absolute;left:110px;top:120px;width:960px}
.hk01 .tg{display:inline-block;padding:12px 30px;border-radius:999px;background:#1E293B;border:2px solid #475569;color:#E2E8F0;font-weight:800;font-size:28px}
.hk01 .qm01{margin-top:34px;padding:34px 44px;border-radius:44px 44px 44px 12px;background:#fff;box-shadow:0 30px 70px rgba(0,0,0,.35)}
.hk01 .qm01 small{display:block;font-weight:800;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:#64748B}
.hk01 .qm01 b{display:block;font-weight:800;font-size:76px;line-height:1.05;letter-spacing:-.03em;color:#0F172A;margin-top:10px}
.hk01 .qm01 b span{color:#2563EB}
.hk01 .qm01 p{margin:14px 0 0;font-weight:700;font-size:40px;color:#334155}
.hs01{position:absolute;left:110px;top:720px;width:960px;display:flex;flex-direction:column;gap:18px}
.hs01 div{width:fit-content;padding:18px 32px;border-radius:999px;font-weight:800;font-size:36px}
.hs01 .a{background:#DCFCE7;color:#15803D}
.hs01 .b{background:#FEF2F2;color:#B91C1C}
.hs01 .c{background:#E9C46A;color:#0F172A}
/* téléphone : la guidance */
.ph01{position:absolute;left:1190px;top:70px;width:600px;height:860px;border-radius:64px;background:#0F172A;padding:22px;box-shadow:0 30px 80px rgba(0,0,0,.3)}
.ph01 .sc{width:100%;height:100%;border-radius:46px;background:#fff;padding:26px 26px;overflow:hidden;position:relative}
.ph01 .tp{font-weight:800;font-size:22px;color:#64748B;text-align:center;padding-bottom:14px;border-bottom:2px solid #E2E8F0}
.ph01 .tp b{display:block;font-size:28px;color:#0F172A;margin-top:2px}
.ph01 .il{position:absolute;right:22px;bottom:16px;font-size:17px;font-weight:700;color:#64748B;background:#F1F5F9;border-radius:999px;padding:3px 14px}
.ph01 .wall{margin-top:18px;display:flex;flex-direction:column;gap:11px}
.ph01 .wall i{display:block;height:15px;border-radius:8px;background:#CBD5E1}
.dk01{margin-top:12px;display:flex;flex-direction:column;gap:8px}
.dk01 .bk{border-radius:18px;padding:10px 14px;border:2px solid #E2E8F0;background:#F8FAFC}
.dk01 .bk.cur{border:3px solid #2563EB;background:#EFF6FF;box-shadow:0 10px 26px rgba(37,99,235,.18)}
.dk01 .bk u{text-decoration:none;display:inline-flex;align-items:center;gap:8px;font-weight:800;font-size:17px;letter-spacing:.08em;text-transform:uppercase;color:#2563EB}
.dk01 .bk u em{font-style:normal;display:inline-flex;width:26px;height:26px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:15px;letter-spacing:0}
.dk01 .bk p{margin:6px 0 0;font-weight:700;font-size:21px;line-height:1.3;color:#0F172A}
.dk01 .bk p.m{font-weight:600;color:#334155;font-size:19px}
.dk01 .bk h6{margin:8px 0 2px;font-size:19px;font-weight:800;color:#0F172A}
.dk01 .bk i.l{display:block;height:10px;border-radius:6px;background:#CBD5E1;margin-top:7px}
.dk01 .bk.done{opacity:.55}
/* suivi 5 parties */
.tr01{position:absolute;left:110px;width:1020px;top:950px;display:flex;gap:12px}
.tr01 div{flex:1;display:flex;align-items:center;gap:10px;padding:12px 16px;border-radius:999px;font-weight:800;font-size:22px;white-space:nowrap}
.tr01 div i{font-style:normal;flex:none;display:flex;width:36px;height:36px;border-radius:50%;align-items:center;justify-content:center;font-size:20px}
.light .tr01 div,.cream .tr01 div{background:#fff;border:2px solid #E2E8F0;color:#94A3B8}.light .tr01 div i,.cream .tr01 div i{background:#E2E8F0;color:#64748B}
.light .tr01 div.on,.cream .tr01 div.on{border-color:#2563EB;color:#0F172A}.light .tr01 div.on i,.cream .tr01 div.on i{background:#2563EB;color:#fff}
.light .tr01 div.ok,.cream .tr01 div.ok{color:#15803D}.light .tr01 div.ok i,.cream .tr01 div.ok i{background:#DCFCE7;color:#15803D}
.blue .tr01 div{background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);color:#BFDBFE}.blue .tr01 div i{background:rgba(255,255,255,.2);color:#fff}
.blue .tr01 div.on{background:#fff;color:#1D4ED8}.blue .tr01 div.on i{background:#1D4ED8;color:#fff}
.blue .tr01 div.ok{color:#fff}.blue .tr01 div.ok i{background:#16A34A;color:#fff}
.dh01{position:absolute;left:110px;top:105px;width:1000px}
.dh01 .k{display:inline-flex;align-items:center;gap:16px;font-weight:800;font-size:30px;letter-spacing:.12em;text-transform:uppercase}
.dh01 .k b{display:inline-flex;width:62px;height:62px;border-radius:50%;align-items:center;justify-content:center;font-size:34px;letter-spacing:0}
.dh01 .t{font-weight:800;font-size:68px;line-height:1.04;letter-spacing:-.035em;margin-top:22px}
.light .dh01 .k,.cream .dh01 .k{color:#2563EB}.light .dh01 .k b,.cream .dh01 .k b{background:#0F172A;color:#E9C46A}
.light .dh01 .t,.cream .dh01 .t{color:#0F172A}.light .dh01 .t span,.cream .dh01 .t span{color:#2563EB}
.blue .dh01 .k{color:#BFDBFE}.blue .dh01 .k b{background:#fff;color:#1D4ED8}
.blue .dh01 .t{color:#fff}.blue .dh01 .t span{color:#FDE68A}
.st01{position:absolute;left:110px;top:330px;width:960px;display:flex;flex-direction:column;gap:18px}
.st01 .o{display:flex;align-items:center;gap:24px;padding:18px 28px;border-radius:26px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 12px 30px rgba(15,23,42,.06)}
.st01 .o i{font-style:normal;flex:none;display:flex;width:66px;height:66px;border-radius:20px;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:34px;font-weight:800}
.st01 .o b{display:block;font-weight:800;font-size:36px;color:#0F172A;line-height:1.1}
.st01 .o small{display:block;font-weight:700;font-size:25px;color:#64748B;margin-top:4px}
.ax01{position:absolute;left:110px;top:720px;width:960px;display:flex;gap:18px}
.ax01 div{flex:1;padding:18px 24px;border-radius:24px;font-weight:800;font-size:29px;line-height:1.2}
.ax01 small{display:block;font-size:20px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:6px}
.ax01 .x{background:#FEF2F2;border:2px solid #FCA5A5;color:#B91C1C}
.ax01 .x s{text-decoration-thickness:4px}
.ax01 .y{background:#F0FDF4;border:2px solid #86EFAC;color:#15803D}
/* livraison */
.lv01{position:absolute;left:110px;top:330px;width:960px;display:flex;flex-direction:column;gap:22px}
.lv01 .dm{padding:22px 28px;border-radius:28px;background:#fff;border:3px solid #FCA5A5;position:relative}
.lv01 .dm small{display:block;font-weight:800;font-size:22px;letter-spacing:.1em;text-transform:uppercase;color:#B91C1C}
.lv01 .dm i{display:block;height:13px;border-radius:7px;background:#E2E8F0;margin-top:10px}
.lv01 .dm .xx{position:absolute;right:26px;top:22px;padding:6px 18px;border-radius:999px;background:#B91C1C;color:#fff;font-weight:800;font-size:22px}
.lv01 .ok{display:flex;align-items:center;gap:22px;padding:22px 28px;border-radius:28px;background:#F0FDF4;border:3px solid #86EFAC;font-weight:800;font-size:34px;color:#15803D}
.lv01 .ok i{font-style:normal;flex:none;display:flex;width:62px;height:62px;border-radius:50%;background:#16A34A;color:#fff;align-items:center;justify-content:center;font-size:32px}
.lv01 .ok small{display:block;font-weight:700;font-size:25px;color:#166534;margin-top:2px}
.ms01{margin-top:20px;padding:18px 20px;border-radius:26px 26px 26px 8px;background:#F1F5F9;font-weight:700;font-size:24px;line-height:1.3;color:#0F172A}
.fd01{margin-top:20px;border-radius:22px;border:2px solid #E2E8F0;overflow:hidden}
.fd01 .h{padding:14px 18px;background:#FBF3DC;font-weight:800;font-size:23px;color:#0F172A}
.fd01 div.r{display:flex;justify-content:space-between;align-items:center;padding:12px 18px;border-top:2px solid #E2E8F0;font-weight:700;font-size:21px;color:#334155}
.fd01 div.r b{padding:3px 12px;border-radius:999px;font-size:18px;background:#EFF6FF;color:#2563EB}
.fd01 div.r b.n{background:#DCFCE7;color:#15803D}
/* GuidPilot : statuts */
.su01{position:absolute;left:990px;top:330px;width:820px;display:flex;align-items:center;gap:18px}
.su01 div{padding:16px 26px;border-radius:999px;font-weight:800;font-size:28px;white-space:nowrap}
.su01 .d{background:#F1F5F9;color:#475569;border:2px solid #CBD5E1}
.su01 .v{background:#DCFCE7;color:#15803D;border:2px solid #86EFAC}
.su01 .a{font-size:36px;color:#94A3B8;padding:0;background:none}
.nt01{position:absolute;left:990px;top:430px;width:820px;display:flex;align-items:center;gap:18px;padding:18px 24px;border-radius:24px;background:#0F172A;color:#fff;font-weight:800;font-size:27px;box-shadow:0 20px 50px rgba(15,23,42,.25)}
.nt01 i{font-style:normal;flex:none;display:flex;width:52px;height:52px;border-radius:14px;background:#E9C46A;color:#0F172A;align-items:center;justify-content:center;font-size:28px}
.nt01 small{display:block;font-weight:700;font-size:21px;color:#94A3B8}
/* récap 5 cases */
.rk01{position:absolute;left:260px;top:300px;width:1400px;display:grid;grid-template-columns:repeat(5,1fr);gap:22px}
.rk01 div{padding:36px 18px;border-radius:30px;background:#fff;border:3px solid #E2E8F0;text-align:center;box-shadow:0 16px 40px rgba(15,23,42,.08)}
.rk01 div i{font-style:normal;display:flex;margin:0 auto;width:80px;height:80px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:40px;font-weight:800}
.rk01 div b{display:block;margin-top:22px;font-weight:800;font-size:36px;color:#0F172A;line-height:1.1}
.rk01 div small{display:block;margin-top:10px;font-weight:700;font-size:24px;color:#64748B}
.rq01{position:absolute;left:260px;top:700px;width:1400px;text-align:center;font-weight:800;font-size:40px;color:#0F172A}
.rq01 span{color:#2563EB}
"""

body, js = "", ""


def clip(id_, cls, a, b, inner, logo=None):
    lg = logo if logo is not None else (LOGOW if cls in ("navy", "blue") else LOGO)
    return f'''
<div id="{id_}" class="clip {cls}" data-start="{r2(a)}" data-duration="{r2(b - a)}" data-track-index="1">
  {lg}
{inner}
</div>'''


TRK = ["Sa question", "Le tirage", "La lecture", "Les pistes", "Le cadre"]


def tracker(cur):
    h = "".join(f'<div class="{"ok" if k < cur else ("on" if k == cur else "")}"><i>{"✓" if k < cur else k + 1}</i>{t}</div>'
                for k, t in enumerate(TRK))
    return f'<div class="tr01">{h}</div>'


def head(id_, num, title):
    return f'''<div class="dh01"><div class="k hid" id="{id_}k"><b>{num}</b>Partie {num} sur 5</div>
    <div class="t hid" id="{id_}t">{title}</div></div>'''


def head_js(id_, a):
    return (f'tl.fromTo("#{id_}k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n'
            + pop(f"#{id_}t", a + .2, E, 40))


def item(id_, ic, t, s):
    return f'<div class="o hid" id="{id_}"><i>{ic}</i><div><b>{t}</b><small>{s}</small></div></div>'


BLOCKS = [
    ("Votre question", '<p>« Comment aborder ma nouvelle année professionnelle&nbsp;? »</p>'),
    ("Le tirage", '<p class="m">Tarot de Marseille · 3 cartes<br/>Le Bateleur · La Roue de Fortune · La Force</p>'),
    ("La lecture", '<h6>Ce qui commence</h6><i class="l"></i><i class="l" style="width:70%"></i><h6>Ce qui bouge</h6><i class="l"></i><i class="l" style="width:60%"></i>'),
    ("Pistes", '<p class="m">• Ce tirage vous invite à…<br/>• Une piste possible&nbsp;: …</p>'),
    ("Le cadre", '<p class="m">Une guidance éclaire un moment. Une question de précision&nbsp;? Sous 7 jours.</p>'),
]


def doc(id_, cur):
    bl = ""
    for k in range(cur + 1):
        t, h = BLOCKS[k]
        cls = "cur hid" if k == cur else "done"
        bl += f'<div class="bk {cls}" id="{id_}b{k}"><u><em>{k + 1}</em>{t}</u>{h}</div>'
    return f'''<div class="ph01 hid" id="{id_}ph"><div class="sc"><div class="tp">Guidance écrite · exemple (illustration)<b>Votre année professionnelle</b></div>
    <div class="dk01">{bl}</div></div></div>'''


# ---------- 0 : accroche (lisible dès l'image 0)
P = 0
wall = "".join(f'<i style="width:{w}%"></i>' for w in (100, 96, 100, 92, 100, 98, 100, 94, 100, 97, 100, 90, 100, 95, 100, 99, 100, 93, 100, 96, 100, 88, 100, 97, 100, 91, 100, 70))
body += clip("a", "navy", 0, B[1], f'''
  <div class="hk01"><div class="tg">Tarologue · Voyante · Médium</div>
    <div class="qm01"><small>Message de votre cliente</small><b>« J'ai lu votre guidance <span>3&nbsp;fois.</span></b>
      <p class="hid" id="ap">Je ne sais toujours pas quoi en retenir. »</p></div></div>
  <div class="hs01"><div class="a hid" id="s1">✓ Le tirage était juste</div><div class="b hid" id="s2">✗ La forme l'a perdue</div>
    <div class="c hid" id="s3">Une guidance claire, en 5 parties</div></div>
  <div class="ph01" id="aph"><div class="sc"><div class="tp">Guidance écrite<b>Votre année professionnelle</b></div>
    <div class="wall" id="awall">{wall}</div>
    <div class="dk01 hid" id="adk" style="position:absolute;left:26px;right:26px;top:90px">{"".join(f'<div class="bk"><u><em>{k + 1}</em>{t}</u></div>' for k, (t, _) in enumerate(BLOCKS))}</div>
    <span class="il">Illustration</span></div></div>''')
js += pop("#ap", tm(P, "Je ne sais") - .1, "back.out(1.8)")
js += pop("#s1", tm(P, "Souvent"), "back.out(2)") + pop("#s2", tm(P, "C'est la forme"), "back.out(2)")
js += f'tl.to("#awall",{{opacity:0,duration:.4}},{r2(tm(P, "Dans cette vidéo"))});\n'
js += pop("#adk", tm(P, "Dans cette vidéo") + .3, E, 30) + pop("#s3", tm(P, "avec une structure"), "back.out(2)")
js += f'tl.to("#aph",{{scale:1.03,duration:.4,yoyo:true,repeat:1,ease:"sine.inOut"}},{r2(tm(P, "lisible sur"))});\n'

# ---------- parties
PARTS = {
    1: ("light", 1, "Sa question, <span>avec ses mots</span>",
        [("?", "2 lignes de reformulation", "Ce qu'elle vous a demandé", "En deux lignes"),
         ("♡", "Elle se sent écoutée", "Vous l'avez bien comprise", "Elle se sent"),
         ("→", "Vous gardez le fil", "Chaque paragraphe y répond", "vous gardez le fil")], None),
    2: ("cream", 2, "Le <span>tirage</span>",
        [("🂠", "Le jeu utilisé", "Et les cartes, dans l'ordre", "Nommez le jeu"),
         ("≡", "Une ligne par carte", "Cela suffit", "Une ligne par carte"),
         ("↺", "Relisible dans 6 mois", "Elle sait ce que vous aviez vu", "et elle pourra")], None),
    4: ("blue", 3, "La <span>lecture</span>",
        [("¶", "Paragraphes courts", "3 ou 4 lignes chacun", "Faites des paragraphes"),
         ("T", "Un petit titre par bloc", "Pour se repérer", "avec un petit titre"),
         ("📱", "Pensée pour le téléphone", "Un pavé se survole", "Sur un téléphone")],
        ("Un bloc de 20 lignes", "Des blocs de 3 ou 4 lignes", "Sur un téléphone", "ne se lit pas")),
    5: ("light", 4, "Ce qu'elle <span>peut faire</span>",
        [("2", "2 ou 3 pistes concrètes", "Des possibilités", "Deux ou trois"),
         ("⚖", "Santé, argent, droit", "Renvoyez vers un professionnel", "Et pour la santé")],
        ("« Il reviendra en mars »", "« Ce tirage vous invite à… »", "Évitez", "Préférez")),
    6: ("cream", 5, "Le cadre <span>et la suite</span>",
        [("◐", "Elle éclaire un moment", "Elle ne décide pas à sa place", "Une phrase pour"),
         ("✉", "Une question de précision", "Comment, et dans quel délai", "Puis dites-lui"),
         ("🔊", "Relisez à voix haute", "Une phrase essoufflante ? Coupez", "Avant d'envoyer")], None),
}
for P, (cls, num, title, items, ax) in PARTS.items():
    a, b = B[P], B[P + 1]
    its = "".join(item(f"p{P}i{k}", ic, t, s) for k, (ic, t, s, _) in enumerate(items))
    axh = ""
    if ax:
        axh = f'<div class="ax01"><div class="x hid" id="p{P}x"><small>À éviter</small><s>{ax[0]}</s></div><div class="y hid" id="p{P}y"><small>Préférez</small>{ax[1]}</div></div>'
    body += clip(f"p{P}", cls, a, b, head(f"p{P}", num, title) + f'<div class="st01">{its}</div>' + axh
                 + doc(f"p{P}", num - 1) + tracker(num - 1))
    js += head_js(f"p{P}", a) + pop(f"#p{P} .tr01", a + .3, E, 20) + pop(f"#p{P}ph", a + .35, E, 40)
    js += pop(f"#p{P}b{num - 1}", a + .9, "back.out(1.6)", 30)
    js += f'tl.fromTo("#p{P}b{num - 1}",{{scale:1}},{{scale:1.04,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{r2(a + 1.5)});\n'
    for k, (_, _, _, ph) in enumerate(items):
        js += pop(f"#p{P}i{k}", tm(P, ph), "back.out(1.6)", 30)
    if ax:
        js += pop(f"#p{P}x", tm(P, ax[2]), "back.out(1.8)") + pop(f"#p{P}y", tm(P, ax[3]), "back.out(1.8)")

# ---------- 3 : CTA oral
P, a = 3, B[3]
body += clip("cta", "navy", a, B[4], '''
  <div class="ctaC" style="top:150px"><div class="k hid" id="ck">CES CONSEILS VOUS AIDENT&nbsp;?</div>
    <div class="b hid" id="cb2">2 vidéos par semaine<br/><span>pour les tarologues, voyantes et médiums</span></div>
    <div class="ytb hid" id="cy"><i></i>Abonnez-vous</div></div>
  <div class="dsc hid" id="cd" style="top:820px">🔖 <span><b>Enregistrez cette vidéo</b> pour votre prochaine guidance</span></div>''')
js += pop("#ck", a + .1, E) + pop("#cb2", a + .4, E, 40) + pop("#cy", tm(P, "abonnez-vous"), "back.out(2)")
js += f'tl.to("#cy",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(tm(P, "abonnez-vous") + .8)});\n'
js += pop("#cd", tm(P, "Et enregistrez"), "back.out(1.8)")

# ---------- 7 : livraison
P, a = 7, B[7]
body += clip("lv", "light", a, B[8], f'''
  <div class="dh01"><div class="k hid" id="lvk"><b>✓</b>Dernière étape</div>
    <div class="t hid" id="lvt">La <span>livraison</span></div></div>
  <div class="lv01"><div class="dm hid" id="lvd"><small>Long message privé</small><span class="xx">Perdu</span>{"<i></i>" * 5}<i style="width:60%"></i></div>
    <div class="ok hid" id="lv1"><i>✉</i><div>Un mot court pour la prévenir<small>« Votre guidance est prête. »</small></div></div>
    <div class="ok hid" id="lv2"><i>📁</i><div>La guidance rangée, à son nom<small>Elle la retrouve facilement</small></div></div></div>
  <div class="ph01 hid" id="lvph"><div class="sc"><div class="tp">Votre cliente<b>Sur son téléphone</b></div>
    <div class="ms01 hid" id="lvm">Bonjour, votre guidance est prête. Bonne lecture&nbsp;!</div>
    <div class="fd01 hid" id="lvf"><div class="h">📁 Ses guidances</div>
      <div class="r">Votre année professionnelle<b class="n">Nouveau</b></div>
      <div class="r">Guidance vocale · oct. 2026<b>Audio</b></div>
      <div class="r">Tirage écrit · mars 2026<b>Écrite</b></div></div>
    <span class="il">Illustration</span></div></div>''')
js += f'tl.fromTo("#lvk",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n' + pop("#lvt", a + .2, E, 40)
js += pop("#lvph", a + .5, E, 40)
js += pop("#lvd", tm(P, "Évitez"), "back.out(1.6)")
js += pop("#lv1", tm(P, "Envoyez un mot"), "back.out(1.6)") + pop("#lvm", tm(P, "Envoyez un mot") + .2, "back.out(1.8)")
js += pop("#lv2", tm(P, "et rangez"), "back.out(1.6)") + pop("#lvf", tm(P, "et rangez") + .2, E, 30)

# ---------- 8 : dans GuidPilot
P, a = 8, B[8]
fr = 820 / 1270
body += clip("gp", "cream", a, B[9], f'''
  <div class="hdr" style="top:100px"><div class="chap hid" id="gpk"><b>✓</b>Dans GuidPilot</div>
    <div class="h hid" id="gph" style="color:#0F172A">Rédiger, <span>livrer, retrouver</span></div></div>
  <div class="gl25"><div class="hid" id="l1"><i>1</i><span><b>Un éditeur simple</b><small>Titres et paragraphes</small></span></div>
    <div class="hid" id="l2"><i>2</i><span><b>Brouillon invisible</b><small>Jusqu'à ce que vous la livriez</small></span></div>
    <div class="hid" id="l3"><i>3</i><span><b>Notification et espace privé</b><small>Avec ses guidances vocales</small></span></div>
    <div class="hid" id="l4"><i>🔒</i><span><b>Vos notes personnelles</b><small>Dans sa fiche, jamais visibles par elle</small></span></div></div>
  <div class="su01"><div class="d hid" id="sd">✎ Brouillon</div><div class="a hid" id="sa">→</div><div class="v hid" id="sv">✓ Livrée</div></div>
  <div class="nt01 hid" id="nt"><i>🔔</i><div>Nouvelle guidance dans votre espace<small>Notification à votre cliente · Illustration</small></div></div>
  <div class="cp25 hid" id="cgu" style="top:560px;height:{r2(561 * fr)}px"><img src="assets/guid.png" alt="" /><span class="dm">Compte de démonstration</span>
    <div class="ring25 hid" id="rg1" style="left:{r2(210 * fr)}px;top:{r2(248 * fr)}px;width:{r2(190 * fr)}px;height:{r2(40 * fr)}px"></div></div>''')
js += pop("#gpk", a + .05) + pop("#gph", a + .25, E, 40)
js += pop("#l1", tm(P, "vous rédigez"), "back.out(1.6)", 40)
js += pop("#l2", tm(P, "Elle reste en brouillon"), "back.out(1.6)", 40) + pop("#sd", tm(P, "Elle reste en brouillon"), "back.out(2)")
js += pop("#sa", tm(P, "jusqu'à ce que"), "back.out(2)") + pop("#sv", tm(P, "jusqu'à ce que") + .4, "back.out(2)")
js += pop("#l3", tm(P, "Votre cliente reçoit"), "back.out(1.6)", 40) + pop("#nt", tm(P, "Votre cliente reçoit") + .2, "back.out(1.8)")
js += pop("#cgu", tm(P, "et la retrouve"), E, 50)
js += f'tl.fromTo("#rg1",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{r2(tm(P, "avec ses guidances vocales") + .1)});\n'
js += pop("#l4", tm(P, "Vos notes"), "back.out(1.6)", 40)

# ---------- 9 : récap
P, a = 9, B[9]
rk = [("?", "Sa question", "D'abord", "sa question"), ("🂠", "Le tirage", "Cartes et ordre", "Puis le tirage"),
      ("¶", "La lecture", "Blocs courts", "et la lecture"), ("→", "Les pistes", "Sans certitude", "des pistes"),
      ("◐", "Le cadre", "Et la suite", "et le cadre")]
rks = "".join(f'<div class="hid" id="rk{k}"><i>{ic}</i><b>{t}</b><small>{s}</small></div>' for k, (ic, t, s, _) in enumerate(rk))
body += clip("r", "light", a, B[10], f'''
  <div class="hdr" style="top:130px"><div class="chap hid" id="rk">✓ En résumé · Votre guidance écrite en 5 parties</div></div>
  <div class="rk01">{rks}</div>
  <div class="rq01 hid" id="rq">Une guidance claire, <span>lisible sur un téléphone</span></div>''')
js += pop("#rk", a + .05, E) + "".join(pop(f"#rk{k}", tm(P, ph) - .05, "back.out(1.6)", 50) for k, (_, _, _, ph) in enumerate(rk))
js += pop("#rq", tm(P, "et le cadre") + .8, E)

# ---------- 10 : fin
P, t = 10, B[10]
body += f'''
<div id="z" class="clip navy" data-start="{r2(t)}" data-duration="{r2(DUR - t)}" data-track-index="1">
  <div class="center hid" id="z6" style="top:150px"><img src="assets/logo_blanc.png" alt="GuidPilot" style="width:380px;display:block" />
    <div class="offer" style="margin-top:46px">Essai gratuit</div>
    <div class="big14">14 jours gratuits</div>
    <div class="nocard hid" id="z7">✓ Sans carte bancaire</div>
    <div class="url hid" id="z8">guidpilot.fr</div>
    <div class="sub hid" id="z9"><i></i>Abonnez-vous : 2 vidéos par semaine</div>
  </div>
</div>'''
js += f'tl.fromTo("#z6",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.7,ease:"back.out(1.5)"}},{r2(t + .1)});\n'
js += pop("#z7", tm(P, "sans carte")) + pop("#z8", tm(P, "le lien")) + pop("#z9", tm(P, "Et abonnez-vous"))
js += f'tl.to("#z9",{{scale:1.06,duration:.45,yoyo:true,repeat:2,ease:"sine.inOut"}},{r2(tm(P, "Et abonnez-vous") + .6)});\n'

html = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="vendor/gsap.min.js"></script><style>{CSS}{EXTRAS}{EXTRA13}{EXTRA08}{EXTRA25}{EXTRA}</style></head><body>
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
d = ATELIER / "build" / "yt-guidance-ecrite"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png", "guid.png"): shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(WAV, d / "assets" / "voix.wav")
(d / "index.html").write_text(html)
print("ok", d, DUR, "CTA", r2(ST[3]), f"({ST[3] / total:.0%})")
