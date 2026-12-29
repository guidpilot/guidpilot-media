"""Vidéo YouTube 1920x1080 : « Logiciel pour thérapeute à 99 € l'année : dernières heures de l'offre de Noël (test en 10 minutes) »
(OFFRE DE NOËL · public thérapeutes, mardi 29/12/2026 — programme du 17/11 au 31/12/2026, version « dernières heures »).
Usage : python3 gen_derniers_jours_therapeutes.py <voix.wav> [DUR]  -> build/yt-derniers-jours-therapeutes/
Voix : UN fichier (voix/2026-12-29_yt-derniers-jours-therapeutes.mp3), 10 paragraphes séparés par <break time="1.1s" />
(texte : derniers_jours_therapeutes_paras.py) ; découpage sur les 9 plus longs silences + tm() (repris de gen_janvier_therapeutes.py).
Structure NOUVELLE « le test des 10 minutes » : accroche « Jeudi, 23 h 59. » lisible dès l'image 0 + bande des 3 derniers jours
(mar. 29 · mer. 30 · jeu. 31 23:59) + chrono « 10 min » -> les faits (ticket : 99 € une fois, 348 € barré, aucun prélèvement,
14 jours sans carte) -> CTA oral abonnement (~25 %) -> 3 étapes chronométrées avec jauge 3 + 3 + 4 min en bas d'écran :
1 fiche de prestation en 4 lignes · 2 semaine de disponibilités (repos d'abord, puis créneaux) · 3 page vue comme une cliente
(téléphone illustré) + 4 tâches remplacées barrées -> décision en 3 cartes Oui / Pas encore / Non -> dans un an : 3 choix ->
récap -> offre -> écran de fin.
Faits : offre vérifiée en base le 29/12 (get_public_founder_offer : ouverte, 99 €, fin 31/12 23:59:59 Paris) ; 12 mois qui
démarrent à la fin de l'essai (process_founder_checkout_completed). Aucune personne, aucun vocabulaire médical, aucun superlatif,
jamais 49 ni 69 €, pas de « places limitées », aucune capture contenant une photo (illustrations marquées « Illustration »).
"""
import pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from derniers_jours_therapeutes_paras import PARAS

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
jt = (HERE / "gen_janvier_therapeutes.py").read_text()
ns3 = {}
exec(jt[jt.index('\nEXTRA = """') + 1:jt.index("\nbody, js")], ns3)
EXTRA22 = ns3["EXTRA"]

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
/* accroche : 3 derniers jours */
.hk29{position:absolute;left:110px;top:130px;width:900px}
.hk29 .tg{display:inline-block;padding:12px 30px;border-radius:999px;background:#1E293B;border:2px solid #475569;color:#E2E8F0;font-weight:800;font-size:28px}
.hk29 .t{font-weight:800;font-size:150px;line-height:1;letter-spacing:-.045em;color:#fff;margin-top:34px}
.hk29 .t span{color:#E9C46A}
.hk29 .s{font-weight:800;font-size:50px;color:#fff;margin-top:24px;line-height:1.15}
.hk29 .s2{font-weight:700;font-size:36px;color:#CBD5E1;margin-top:26px;line-height:1.3}
.dy29{position:absolute;left:1080px;top:150px;width:730px;display:flex;flex-direction:column;gap:22px}
.dy29 .d{display:flex;align-items:center;gap:28px;padding:24px 32px;border-radius:30px;background:#1E293B;border:3px solid #334155}
.dy29 .d .n{flex:none;width:130px;text-align:center;border-radius:22px;background:#0F172A;padding:12px 0}
.dy29 .d .n small{display:block;font-weight:700;font-size:24px;color:#94A3B8}
.dy29 .d .n b{display:block;font-weight:800;font-size:58px;line-height:1;color:#fff}
.dy29 .d .l{font-weight:800;font-size:38px;color:#E2E8F0}
.dy29 .d .l small{display:block;font-weight:700;font-size:26px;color:#94A3B8;margin-top:4px}
.dy29 .d.last{background:#FBF3DC;border-color:#E9C46A}
.dy29 .d.last .n{background:#E9C46A}.dy29 .d.last .n small{color:#6B4E16}.dy29 .d.last .n b{color:#0F172A}
.dy29 .d.last .l{color:#0F172A}.dy29 .d.last .l small{color:#6B4E16}
.cr29{position:absolute;left:1080px;top:770px;width:730px;display:flex;align-items:center;gap:26px;padding:24px 32px;border-radius:30px;background:#2563EB;color:#fff}
.cr29 .ic{flex:none;width:96px;height:96px;border-radius:50%;border:6px solid #fff;position:relative}
.cr29 .ic i{position:absolute;left:42px;top:14px;width:6px;height:34px;background:#fff;border-radius:3px;transform-origin:3px 30px}
.cr29 b{font-weight:800;font-size:46px;display:block}
.cr29 small{font-weight:700;font-size:28px;color:#DBEAFE;display:block;margin-top:4px}
/* ticket des faits */
.tk29{position:absolute;left:1060px;top:150px;width:740px;border-radius:30px;background:#fff;border:3px solid #E9C46A;box-shadow:0 30px 80px rgba(15,23,42,.16);overflow:hidden}
.tk29 .hd{padding:24px 34px;background:#0F172A;color:#E9C46A;font-weight:800;font-size:30px;letter-spacing:.08em;display:flex;justify-content:space-between}
.tk29 .hd small{color:#CBD5E1;font-size:22px;letter-spacing:0;font-weight:700}
.tk29 .rw{display:flex;justify-content:space-between;align-items:center;padding:22px 34px;border-top:2px dashed #E2E8F0;font-weight:700;font-size:32px;color:#334155}
.tk29 .rw b{font-weight:800;color:#0F172A}
.tk29 .rw.bg29 b{font-size:72px;letter-spacing:-.03em;color:#0F172A}
.tk29 .rw s{color:#94A3B8;font-weight:800;font-size:40px;text-decoration-thickness:4px;text-decoration-color:#DC2626}
.tk29 .rw .ok{color:#15803D}
.fa29{position:absolute;left:110px;top:400px;width:860px;display:flex;flex-direction:column;gap:22px}
.fa29 div{display:flex;align-items:center;gap:24px;padding:22px 30px;border-radius:26px;background:#fff;border:2px solid #E7DFC9;font-weight:800;font-size:38px;color:#0F172A}
.fa29 div i{font-style:normal;flex:none;display:flex;width:64px;height:64px;border-radius:18px;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:32px}
/* jauge des 10 minutes */
.gg29{position:absolute;left:110px;right:110px;top:955px;display:flex;gap:14px;align-items:center}
.gg29 .lb{flex:none;font-weight:800;font-size:28px;margin-right:10px}
.gg29 .sg{position:relative;height:58px;border-radius:999px;overflow:hidden;display:flex;align-items:center;padding:0 24px;font-weight:800;font-size:26px}
.gg29 .sg em{position:absolute;left:0;top:0;bottom:0;width:0;border-radius:999px}
.gg29 .sg span{position:relative}
.light .gg29 .lb,.cream .gg29 .lb{color:#0F172A}.blue .gg29 .lb{color:#fff}
.light .gg29 .sg,.cream .gg29 .sg{background:#E2E8F0;color:#475569}.light .gg29 .sg em,.cream .gg29 .sg em{background:#93C5FD}
.light .gg29 .sg.ok,.cream .gg29 .sg.ok{color:#fff}.light .gg29 .sg.ok em,.cream .gg29 .sg.ok em{background:#16A34A;width:100%}
.blue .gg29 .sg{background:rgba(255,255,255,.18);color:#fff}.blue .gg29 .sg em{background:#fff}
.blue .gg29 .sg.ok em{background:#16A34A;width:100%}
.blue .gg29 .sg.cur{color:#1D4ED8}
/* semaine de disponibilités */
.wk29{position:absolute;left:1060px;top:170px;width:750px;border-radius:30px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.25);overflow:hidden}
.wk29 .hd{display:flex;justify-content:space-between;align-items:center;padding:22px 30px;background:#0F172A;color:#fff;font-weight:800;font-size:32px}
.wk29 .hd small{font-size:22px;color:#E9C46A;font-weight:700}
.wk29 .rw{display:flex;justify-content:space-between;align-items:center;padding:14px 30px;border-top:2px solid #E2E8F0;font-weight:800;font-size:32px;color:#0F172A}
.wk29 .rw b{padding:8px 22px;border-radius:999px;font-size:28px;opacity:0}
.wk29 .rw b.r{background:repeating-linear-gradient(45deg,#CBD5E1 0 6px,#E2E8F0 6px 12px);color:#334155}
.wk29 .rw b.o{background:#2563EB;color:#fff}
.ru29{position:absolute;left:110px;top:705px;width:860px;padding:26px 34px;border-radius:28px;background:#fff;color:#0F172A}
.ru29 small{display:block;font-weight:800;font-size:24px;letter-spacing:.12em;color:#2563EB}
.ru29 p{margin:10px 0 0;font-weight:800;font-size:40px;line-height:1.25}
.ru29 p span{color:#B7791F}
.bl29{position:absolute;left:110px;top:385px;width:860px;display:flex;flex-direction:column;gap:14px}
.bl29 div{display:flex;align-items:center;gap:22px;padding:12px 28px;border-radius:24px;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35);color:#fff;font-weight:800;font-size:36px}
.bl29 div i{font-style:normal;flex:none;display:flex;width:56px;height:56px;border-radius:16px;background:#fff;color:#1D4ED8;align-items:center;justify-content:center;font-size:28px}
/* page vue comme une cliente : téléphone illustré */
.ph29{position:absolute;left:1240px;top:100px;width:470px;height:830px;border-radius:60px;background:#0F172A;padding:20px;box-shadow:0 30px 80px rgba(15,23,42,.25)}
.ph29 .sc{width:100%;height:100%;border-radius:42px;background:#F6F8FC;overflow:hidden;position:relative}
.ph29 .top{background:#0F172A;padding:56px 28px 30px;color:#fff}
.ph29 .top small{display:block;font-weight:700;font-size:18px;color:#E9C46A;letter-spacing:.1em}
.ph29 .top b{display:block;font-weight:800;font-size:34px;line-height:1.1;margin-top:8px}
.ph29 .top em{font-style:normal;display:inline-block;margin-top:12px;padding:6px 14px;border-radius:999px;border:2px solid #475569;font-weight:700;font-size:18px;color:#E2E8F0}
.ph29 .pc{margin:22px 22px 0;border-radius:22px;background:#fff;border:2px solid #E2E8F0;padding:20px 22px}
.ph29 .pc b{display:block;font-weight:800;font-size:28px;color:#0F172A}
.ph29 .pc small{display:block;font-weight:700;font-size:21px;color:#64748B;margin-top:6px}
.ph29 .sl{display:flex;gap:10px;margin:18px 22px 0;flex-wrap:wrap}
.ph29 .sl span{padding:10px 16px;border-radius:14px;background:#EFF6FF;color:#1D4ED8;font-weight:800;font-size:22px}
.ph29 .bt{margin:22px 22px 0;padding:20px 0;border-radius:18px;background:#E9C46A;color:#0F172A;text-align:center;font-weight:800;font-size:28px}
.q29{position:absolute;left:110px;top:400px;width:1040px;display:flex;flex-direction:column;gap:16px}
.q29 div{display:flex;align-items:center;gap:22px;padding:16px 26px;border-radius:24px;background:#fff;border:2px solid #E2E8F0;font-weight:800;font-size:34px;color:#0F172A}
.q29 div i{font-style:normal;flex:none;display:flex;width:54px;height:54px;border-radius:50%;background:#2563EB;color:#fff;align-items:center;justify-content:center;font-size:26px}
.rp29{position:absolute;left:110px;top:380px;width:1040px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.rp29 .h{grid-column:1/3;font-weight:800;font-size:34px;color:#2563EB;letter-spacing:.04em}
.rp29 div.c{position:relative;padding:22px 26px;border-radius:24px;background:#fff;border:2px solid #E2E8F0;font-weight:800;font-size:31px;color:#0F172A;line-height:1.2}
.rp29 div.c u{position:absolute;left:20px;right:20px;top:50%;height:5px;background:#DC2626;border-radius:3px;transform:scaleX(0);transform-origin:left;text-decoration:none}
.rp29 div.c em{position:absolute;right:14px;top:-16px;font-style:normal;padding:4px 14px;border-radius:999px;background:#DCFCE7;color:#15803D;font-size:22px;opacity:0}
/* décision */
.dc29{position:absolute;left:110px;right:110px;top:380px;display:flex;gap:34px}
.dc29 .c{flex:1;height:520px;border-radius:34px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.08);padding:40px 38px;display:flex;flex-direction:column}
.dc29 .c .a{display:inline-flex;align-self:flex-start;padding:12px 30px;border-radius:999px;font-weight:800;font-size:40px}
.dc29 .c b{display:block;font-weight:800;font-size:44px;line-height:1.15;color:#0F172A;margin-top:34px}
.dc29 .c small{display:block;font-weight:700;font-size:30px;line-height:1.35;color:#475569;margin-top:20px}
.dc29 .c.y{border-color:#E9C46A}.dc29 .c.y .a{background:#E9C46A;color:#0F172A}
.dc29 .c.p .a{background:#EFF6FF;color:#1D4ED8}
.dc29 .c.n .a{background:#F1F5F9;color:#475569}
/* dans un an */
.yr29{position:absolute;left:110px;right:110px;top:420px;display:flex;gap:34px}
.yr29 div{flex:1;padding:40px 36px;border-radius:32px;background:#1E293B;border:3px solid #475569;color:#fff}
.yr29 div i{font-style:normal;display:flex;width:84px;height:84px;border-radius:24px;background:#E9C46A;color:#0F172A;align-items:center;justify-content:center;font-size:44px;font-weight:800}
.yr29 div b{display:block;font-weight:800;font-size:46px;margin-top:30px}
.yr29 div small{display:block;font-weight:700;font-size:30px;color:#CBD5E1;margin-top:12px;line-height:1.3}
.ys29{position:absolute;left:0;right:0;top:830px;text-align:center}
.ys29 span{display:inline-block;padding:20px 44px;border-radius:999px;background:#fff;color:#0F172A;font-weight:800;font-size:40px}
"""

body, js = "", ""


def clip(id_, cls, a, b, inner, logo=None):
    lg = logo if logo is not None else (LOGOW if cls in ("navy", "blue") else LOGO)
    return f'''
<div id="{id_}" class="clip {cls}" data-start="{r2(a)}" data-duration="{r2(b - a)}" data-track-index="1">
  {lg}
{inner}
</div>'''


SEG = [("Prestation", 3), ("Disponibilités", 3), ("Votre page", 4)]


def gauge(id_, cur):
    h = ""
    for k, (t, m) in enumerate(SEG):
        c = "ok" if k < cur else ("cur" if k == cur else "")
        em = f'<em id="{id_}e"></em>' if k == cur else "<em></em>"
        h += f'<div class="sg {c}" style="flex:{m}">{em}<span>{"✓ " if k < cur else ""}{t} · {m} min</span></div>'
    return f'<div class="gg29"><div class="lb">⏱ 10 min</div>{h}</div>'


def head(id_, num, title, mins):
    return f'''<div class="dh04"><div class="k hid" id="{id_}k"><b>{num}</b>Étape {num} sur 3 · {mins} minutes</div>
    <div class="t hid" id="{id_}t">{title}</div></div>'''


def head_js(id_, a, b):
    return (f'tl.fromTo("#{id_}k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n'
            + pop(f"#{id_}t", a + .2, E, 40)
            + f'tl.fromTo("#{id_}e",{{width:"0%"}},{{width:"100%",duration:{r2(b - a - .6)},ease:"none"}},{r2(a + .3)});\n')


# ---------- 0 : accroche (lisible dès l'image 0)
P = 0
body += clip("a", "navy", 0, B[1], '''
  <div class="hk29"><div class="tg">Sophrologue · Praticienne Reiki · Réflexologue</div>
    <div class="t" id="at">Jeudi,<br/><span>23 h 59.</span></div>
    <div class="s" id="as">L'offre de Noël s'arrête.</div>
    <div class="s2 hid" id="as2">Un logiciel pour votre cabinet&nbsp;?<br/>Vous le saurez en 10 minutes.</div></div>
  <div class="dy29"><div class="d hid" id="d1"><div class="n"><small>MAR.</small><b>29</b></div><div class="l">Aujourd'hui<small>Le test des 10 minutes</small></div></div>
    <div class="d hid" id="d2"><div class="n"><small>MER.</small><b>30</b></div><div class="l">Demain<small>Vous décidez, sans pression</small></div></div>
    <div class="d last" id="d3"><div class="n"><small>JEU.</small><b>31</b></div><div class="l">Fin de l'offre de Noël<small>À 23 h 59</small></div></div></div>
  <div class="cr29 hid" id="cr"><div class="ic"><i id="crh"></i></div><div><b>Test en 3 étapes</b><small>Sans carte bancaire</small></div></div>''')
js += f'tl.to("#d3",{{scale:1.04,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},0.4);\n'
js += pop("#d1", tm(P, "Et vous ne") - .1, "back.out(1.8)", 30) + pop("#d2", tm(P, "C'est normal"), "back.out(1.8)", 30)
js += pop("#as2", tm(P, "Dans cette vidéo"), E)
js += pop("#cr", tm(P, "avec un test"), "back.out(1.8)")
js += f'tl.to("#crh",{{rotation:360,duration:2.4,ease:"none",repeat:1}},{r2(tm(P, "avec un test") + .2)});\n'

# ---------- 1 : les faits
P, a = 1, B[1]
body += clip("f", "cream", a, B[2], '''
  <div class="dh04"><div class="k hid" id="fk"><b>€</b>D'abord, les faits</div>
    <div class="t hid" id="ft">L'offre de Noël,<br/><span>sans détour</span></div></div>
  <div class="fa29"><div class="hid" id="fa1"><i>📅</i>Jusqu'au jeudi 31 décembre</div>
    <div class="hid" id="fa2"><i>✓</i>Aucun prélèvement automatique</div>
    <div class="hid" id="fa3"><i>🎁</i>L'entrée&nbsp;: 14 jours gratuits</div></div>
  <div class="tk29 hid" id="tk"><div class="hd">OFFRE DE NOËL<small>GuidPilot · 12 mois</small></div>
    <div class="rw bg29">1 an<b>99&nbsp;€</b></div>
    <div class="rw">Paiement<b>une seule fois</b></div>
    <div class="rw hid" id="tk1">Au mois&nbsp;: 29&nbsp;€ × 12<s>348&nbsp;€</s></div>
    <div class="rw hid" id="tk2">Prélèvement automatique<b class="ok">Aucun</b></div>
    <div class="rw hid" id="tk3">Pour commencer<b class="ok">14 jours · sans carte</b></div></div>''')
js += pop("#fk", a + .05) + pop("#ft", a + .25, E, 40)
js += pop("#fa1", tm(P, "Jusqu'au"), "back.out(1.6)", 30) + pop("#tk", tm(P, "un an de") - .2, E, 50)
js += pop("#tk1", tm(P, "au lieu de"), "back.out(1.8)")
js += pop("#fa2", tm(P, "Aucun prélèvement"), "back.out(1.6)") + pop("#tk2", tm(P, "Aucun prélèvement") + .2, "back.out(1.8)")
js += pop("#fa3", tm(P, "Et l'entrée"), "back.out(1.6)") + pop("#tk3", tm(P, "quatorze jours"), "back.out(1.8)")

# ---------- 2 : CTA oral (~25 %)
P, a = 2, B[2]
body += clip("cta", "navy", a, B[3], '''
  <div class="ctaC" style="top:130px"><div class="k hid" id="ck">CE TEST VOUS AIDE&nbsp;?</div>
    <div class="b hid" id="cb2">2 vidéos par semaine<br/><span>pour les thérapeutes du bien-être</span></div>
    <div class="ytb hid" id="cy"><i></i>Abonnez-vous</div></div>
  <div class="gift hid" id="cg" style="top:700px"><div>🎁 Jusqu'au 31 décembre&nbsp;: 1 an de GuidPilot pour 99&nbsp;€, payé une fois</div></div>
  <div class="dsc hid" id="cd" style="top:850px">↓ <span><b>Le lien</b> est en 1re ligne de la description</span></div>''')
js += pop("#ck", a + .1, E) + pop("#cb2", a + .4, E, 40) + pop("#cy", tm(P, "abonnez-vous"), "back.out(2)")
js += f'tl.to("#cy",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(tm(P, "abonnez-vous") + .8)});\n'
js += pop("#cg", tm(P, "Le lien") - .3, "back.out(1.8)") + pop("#cd", tm(P, "Le lien") + .2)

# ---------- 3 : étape 1, la prestation
P, a = 3, B[3]
body += clip("s1", "light", a, B[4], head("s1", 1, "Votre prestation<br/><span>en 4 lignes</span>", 3) + '''
  <div class="st22" style="top:430px">
    <div class="o hid" id="s1a"><i>✎</i><div><b>Votre prestation principale</b><small>Par exemple&nbsp;: une séance d'une heure</small></div></div>
    <div class="o hid" id="s1b"><i>?</i><div><b>Pas réussi en 4 lignes&nbsp;?</b><small>Ce n'est pas l'outil&nbsp;: c'est la fiche à clarifier</small></div></div>
    <div class="o hid" id="s1c"><i>✓</i><div><b>Déjà utile</b><small>Même si vous ne gardez pas l'outil</small></div></div></div>
  <div class="fi22 hid" id="fi" style="top:200px"><div class="hd">Séance de sophrologie<small>Votre fiche de prestation · Illustration</small></div>
    <div class="rw"><i>⏱</i><u>Durée</u><b class="hid" id="f1">1 heure</b></div>
    <div class="rw"><i>☰</i><u>Déroulé</u><b class="hid" id="f2">Accueil, échange, pratique guidée</b></div>
    <div class="rw"><i>📍</i><u>Lieu</u><b class="hid" id="f3">Cabinet ou visio</b></div>
    <div class="rw"><i>€</i><u>Tarif</u><b class="hid" id="f4">Le vôtre, affiché</b></div></div>''' + gauge("s1", 0))
js += head_js("s1", a, B[4]) + pop(".gg29", a + .3, E, 20)
js += pop("#s1a", tm(P, "créez votre")) + pop("#fi", tm(P, "Par exemple"), E, 50)
js += pop("#f1", tm(P, "sa durée"), "back.out(2)") + pop("#f2", tm(P, "son déroulé"), "back.out(2)")
js += pop("#f3", tm(P, "le lieu"), "back.out(2)") + pop("#f4", tm(P, "et son tarif"), "back.out(2)")
js += pop("#s1b", tm(P, "Si vous n'arrivez")) + pop("#s1c", tm(P, "Et c'est déjà"), "back.out(1.8)")

# ---------- 4 : étape 2, disponibilités
P, a = 4, B[4]
rows = [("Lundi", "o", "9:00 – 18:00"), ("Mardi", "o", "9:00 – 18:00"), ("Mercredi", "r", "Repos"),
        ("Jeudi", "o", "13:00 – 20:00"), ("Vendredi", "o", "9:00 – 16:00"), ("Samedi", "r", "Repos")]
wk = "".join(f'<div class="rw">{d}<b class="{k}" id="w{i}">{t}</b></div>' for i, (d, k, t) in enumerate(rows))
body += clip("s2", "blue", a, B[5], head("s2", 2, "Vos disponibilités<br/><span>de janvier</span>", 3) + '''
  <div class="bl29"><div class="hid" id="s2a"><i>▦</i>Vos jours de séance</div><div class="hid" id="s2b"><i>⏰</i>Vos horaires</div><div class="hid" id="s2c"><i>⛔</i>Vos jours de repos</div></div>
  <div class="ru29 hid" id="ru"><small>LA RÈGLE SIMPLE</small><p>1. On bloque <span>le repos</span>.<br/>2. Ensuite, on ouvre les créneaux.</p></div>
  <div class="wk29 hid" id="wk"><div class="hd">Disponibilités · janvier<small>Illustration</small></div>''' + wk + '''</div>''' + gauge("s2", 1))
js += head_js("s2", a, B[5]) + pop(".gg29", a + .3, E, 20) + pop("#wk", a + .6, E, 50)
js += pop("#s2a", tm(P, "Vos jours de séance")) + pop("#s2b", tm(P, "vos horaires")) + pop("#s2c", tm(P, "et vos jours de repos"))
js += pop("#ru", tm(P, "Une règle"), E, 40)
js += "".join(f'tl.to("#w{i}",{{opacity:1,duration:.3}},{r2(tm(P, "on bloque") + .2 * j)});\n' for j, i in enumerate([2, 5]))
js += "".join(f'tl.to("#w{i}",{{opacity:1,duration:.3}},{r2(tm(P, "ensuite on ouvre") + .15 * j)});\n' for j, i in enumerate([0, 1, 3, 4]))

# ---------- 5 : étape 3, la page vue comme une cliente
P, a = 5, B[5]
reps = [("Les messages pour caler un rendez-vous", "les messages"), ("Le lien de visio à envoyer", "le lien de visio"),
        ("Le paiement à vérifier", "le paiement"), ("La facture à faire le soir", "la facture")]
rp = "".join(f'<div class="c hid" id="rp{i}">{t}<u id="rpu{i}"></u><em id="rpe{i}">✓ remplacé</em></div>' for i, (t, _) in enumerate(reps))
body += clip("s3", "cream", a, B[6], head("s3", 3, "Votre page,<br/><span>vue comme une cliente</span>", 4) + f'''
  <div class="q29" id="qq"><div class="hid" id="q1"><i>1</i>Ce que vous proposez&nbsp;?</div>
    <div class="hid" id="q2"><i>2</i>Combien de temps dure la séance&nbsp;?</div>
    <div class="hid" id="q3"><i>3</i>Comment réserver&nbsp;?</div></div>
  <div class="rp29" id="rpw"><div class="h hid" id="rph">CE QUE CETTE PAGE REMPLACE DANS VOTRE SEMAINE</div>{rp}</div>
  <div class="ph29 hid" id="ph"><div class="sc"><div class="top"><small>BIENVENUE CHEZ</small><b>Votre cabinet de sophrologie</b><em>Cabinet · Visio</em></div>
    <div class="pc"><b>Séance de sophrologie</b><small>1 heure · cabinet ou visio</small></div>
    <div class="sl"><span>Lun. 4 · 10:00</span><span>Lun. 4 · 14:00</span><span>Mar. 5 · 9:00</span></div>
    <div class="bt" id="bt">Réserver et régler</div></div></div>
  <span class="il04" style="left:1240px;top:46px">Illustration</span>''' + gauge("s3", 2))
js += head_js("s3", a, B[6]) + pop(".gg29", a + .3, E, 20) + pop("#ph", tm(P, "ouvrez votre page"), E, 60)
js += pop("#q1", tm(P, "ce que vous proposez"), "back.out(1.6)") + pop("#q2", tm(P, "combien de temps"), "back.out(1.6)")
js += pop("#q3", tm(P, "et comment réserver"), "back.out(1.6)")
js += f'tl.to("#bt",{{scale:1.08,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{r2(tm(P, "et comment réserver") + .3)});\n'
js += f'tl.to("#qq",{{opacity:0,y:-30,duration:.35}},{r2(tm(P, "Puis comptez") - .15)});\n'
js += pop("#rph", tm(P, "Puis comptez"), E)
for i, (_, k) in enumerate(reps):
    t0 = tm(P, k)
    js += pop(f"#rp{i}", t0 - .1, "back.out(1.6)")
    js += f'tl.to("#rpu{i}",{{scaleX:1,duration:.4,ease:"power2.out"}},{r2(t0 + .9)});\n'
    js += f'tl.to("#rpe{i}",{{opacity:1,duration:.3}},{r2(t0 + 1.2)});\n'

# ---------- 6 : décision
P, a = 6, B[6]
body += clip("dc", "light", a, B[7], '''
  <div class="hdr" style="top:110px"><div class="chap hid" id="dck"><b>✓</b>Maintenant, décidez</div>
    <div class="h hid" id="dch" style="color:#0F172A">Trois réponses, <span>sans pression</span></div></div>
  <div class="dc29"><div class="c y hid" id="dy"><span class="a">Oui</span><b>L'offre avant jeudi soir</b><small>Possible pendant l'essai&nbsp;: vos 12 mois commencent à la fin de l'essai.</small></div>
    <div class="c p hid" id="dp"><span class="a">Pas encore</span><b>Continuez l'essai</b><small>Il n'y a rien à annuler.</small></div>
    <div class="c n hid" id="dn"><span class="a">Non</span><b>Rien à faire</b><small>Aucune carte n'a été demandée.</small></div></div>''')
js += pop("#dck", a + .05) + pop("#dch", a + .25, E, 40)
js += pop("#dy", tm(P, "Si la réponse"), "back.out(1.5)", 60) + pop("#dp", tm(P, "Si c'est"), "back.out(1.5)", 60)
js += pop("#dn", tm(P, "Et si c'est non"), "back.out(1.5)", 60)

# ---------- 7 : dans un an
P, a = 7, B[7]
body += clip("yr", "navy", a, B[8], '''
  <div class="hdr" style="top:110px"><div class="chap hid" id="yrk"><b>?</b>Et dans un an</div>
    <div class="h hid" id="yrh">Vous <span>choisissez</span></div></div>
  <div class="yr29"><div class="hid" id="y1"><i>↻</i><b>Renouveler</b><small>Pour une nouvelle année</small></div>
    <div class="hid" id="y2"><i>▦</i><b>Passer au mois</b><small>Sans engagement</small></div>
    <div class="hid" id="y3"><i>🔒</i><b>Arrêter</b><small>Vos données gardées, en lecture</small></div></div>
  <div class="ys29 hid" id="ys"><span>Rien ne se fait sans vous.</span></div>''')
js += pop("#yrk", a + .05) + pop("#yrh", a + .25, E, 40)
js += pop("#y1", tm(P, "renouveler"), "back.out(1.6)", 50) + pop("#y2", tm(P, "passer au mois"), "back.out(1.6)", 50)
js += pop("#y3", tm(P, "ou arrêter"), "back.out(1.6)", 50) + pop("#ys", tm(P, "Rien ne se fait"), "back.out(2)")

# ---------- 8 : récap
P, a = 8, B[8]
rc = [("Une prestation<br/><span>écrite en 4 lignes</span>", "une prestation", ""),
      ("Vos disponibilités<br/><span>le repos d'abord</span>", "Vos disponibilités", ""),
      ("Votre page<br/><span>vue comme une cliente</span>", "Et votre page", " g")]
rcs = "".join(f'<div class="rcard{c} hid" id="rc{i}"><b>{i + 1}</b><div>{t}</div></div>' for i, (t, _, c) in enumerate(rc))
body += clip("r", "cream", a, B[9], f'''
  <div class="hdr" style="top:130px"><div class="chap hid" id="rk"><b>✓</b>En résumé · Le test des 10 minutes</div></div>
  <div class="rc">{rcs}</div>
  <div class="ys29 hid" id="rs" style="top:840px"><span>⏱ 10 minutes, et vous savez.</span></div>''')
js += pop("#rk", a + .05, E) + "".join(pop(f"#rc{i}", tm(P, k) - .05, y=50) for i, (_, k, _) in enumerate(rc))
js += pop("#rs", tm(P, "Dix minutes"), "back.out(2)")

# ---------- 9 : offre de Noël puis écran de fin
P, a = 9, B[9]
tz = r2(tm(P, "Merci d'avoir") + .1)
body += clip("o", "navy", a, tz, '''
  <img src="assets/logo_blanc.png" alt="GuidPilot" style="position:absolute;left:50%;top:40px;width:280px;margin-left:-140px" />
  <div class="xm hid" id="ox" style="top:200px"><div class="k">🎁 OFFRE DE NOËL · JUSQU'AU JEUDI 31 DÉCEMBRE, 23 H 59</div>
    <div class="p">1 an pour <span>99&nbsp;€</span></div>
    <div class="s">payé une seule fois</div>
    <div class="c">au lieu de 29&nbsp;€/mois, soit 348&nbsp;€ sur un an</div>
    <div class="np">✓ Aucun prélèvement automatique · 14 jours gratuits pour commencer</div></div>
  <div class="dsc hid" id="od" style="top:950px">↓ <span><b>Le lien</b> est en 1re ligne de la description</span></div>''', logo="")
js += pop("#ox", a + .1, E, 40) + pop("#od", tm(P, "Le lien"), "back.out(2)")
body += f'''
<div id="z" class="clip navy" data-start="{tz}" data-duration="{r2(DUR - tz)}" data-track-index="1">
  <div class="center hid" id="z6" style="top:200px"><img src="assets/logo_blanc.png" alt="GuidPilot" style="width:380px;display:block" />
    <div class="endo">🎁 1 an pour 99&nbsp;€</div>
    <div class="endd">Jusqu'au 31 décembre · payé une fois</div>
    <div class="url" style="font-size:44px">guidpilot.fr/offre-fondatrice</div>
    <div class="sub hid" id="z9"><i></i>Abonnez-vous : 2 vidéos par semaine</div>
  </div>
</div>'''
js += f'tl.fromTo("#z6",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.6,ease:"back.out(1.5)"}},{r2(tz + .05)});\n'
js += pop("#z9", tz + .5) + f'tl.to("#z9",{{scale:1.06,duration:.45,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(tz + 1.1)});\n'

html = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="vendor/gsap.min.js"></script><style>{CSS}{EXTRAS}{EXTRA13}{EXTRA08}{EXTRA22}{EXTRA}</style></head><body>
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
d = ATELIER / "build" / "yt-derniers-jours-therapeutes"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png"): shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(WAV, d / "assets" / "voix.wav")
(d / "index.html").write_text(html)
print("ok", d, DUR, "CTA", r2(ST[2]), f"({ST[2] / total:.0%})", "fin", tz)
