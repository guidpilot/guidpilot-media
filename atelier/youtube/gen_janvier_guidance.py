"""Vidéo YouTube 1920x1080 : « Tarologue, voyante : préparer votre activité pour janvier (formats, agenda, année 2026) »
(CONSEIL + offre de Noël · public guidance, vendredi 25/12/2026 — programme du 17/11 au 31/12/2026).
Usage : python3 gen_janvier_guidance.py <voix.wav> [DUR]  -> build/yt-janvier-guidance/
Voix : UN fichier (voix/2026-12-25_yt-janvier-guidance.mp3), 9 paragraphes séparés par <break time="1.1s" />
(texte : janvier_guidance_paras.py) ; découpage sur les 8 plus longs silences + tm() (repris de gen_janvier_therapeutes.py).
Structure NOUVELLE « les 3 tiroirs à ranger » : accroche = « 1er janvier, 9 h. 5 demandes de tirage. » lisible dès l'image 0
+ boîte de demandes (visio, écrite, vocale) + 3 questions (délai, tarif, guidance de l'an dernier) -> commode à 3 tiroirs ;
chaque partie ouvre un tiroir (en-tête « Tiroir x sur 3 » + tiroir illustré qui s'ouvre) : 1 formats = fiche de prestation
à onglets Visio / Écrite / Vocale en 4 lignes (durée, tarif, ce qu'elle reçoit, délai) + « ce soir » barré vs « sous 5 jours » ·
2 agenda = semaine de janvier illustrée (repos, plages de rédaction et d'enregistrement, visios) + « 21:30 guidance à rédiger »
+ message d'absence · CTA oral + offre (~30 %) · 3 année 2026 = 3 cases cochées + dossiers illustrés (guidances de la cliente,
règlements, factures) -> message de vœux en 3 lignes sur téléphone + « 2027 sera votre année » barré -> Dans GuidPilot
(prestations illustrées, captures démo guid.png et finance.png) -> récap -> offre -> fin.
Faits vérifiés en base le 25/12 : services (format, durée, tarif, description, déroulé), availability_rules, invoices (numéro),
guidances liées aux clientes. Aucun délai de livraison présenté comme une fonction (conseil uniquement).
Aucune personne, aucune promesse de prédiction, aucun superlatif, jamais 49 ni 69 €.
"""

import pathlib, re, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from janvier_guidance_paras import PARAS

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
# CSS de la vidéo du 08/12 (dh04, tr04, ...)
cc = (HERE / "gen_carte_cadeau_therapeutes.py").read_text()
ns2 = {}
exec(cc[cc.index('EXTRA = """'):cc.index("\nbody, js")], ns2)
EXTRA08 = ns2["EXTRA"]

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
/* accroche */
.hk25{position:absolute;left:110px;top:110px;width:840px}
.hk25 .tg{display:inline-block;padding:12px 30px;border-radius:999px;background:#1E293B;border:2px solid #475569;color:#E2E8F0;font-weight:800;font-size:28px}
.hk25 .t{font-weight:800;font-size:108px;line-height:1.02;letter-spacing:-.04em;color:#fff;margin-top:30px}
.hk25 .t span{color:#E9C46A}
.qs25{position:absolute;left:110px;top:560px;display:flex;flex-direction:column;gap:18px}
.qs25 div{display:inline-flex;align-items:center;gap:14px;width:fit-content;padding:16px 30px;border-radius:999px;background:#fff;color:#0F172A;font-weight:800;font-size:36px}
.in25{position:absolute;left:1040px;top:100px;width:770px;border-radius:34px;background:#F6F8FC;border:3px solid #475569;overflow:hidden}
.in25 .hd{display:flex;justify-content:space-between;align-items:center;padding:22px 30px;background:#1E293B;color:#fff;font-weight:800;font-size:30px}
.in25 .hd small{font-weight:700;font-size:24px;color:#E9C46A}
.in25 .rq{display:flex;align-items:center;gap:20px;margin:16px 22px;padding:18px 22px;border-radius:22px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 10px 26px rgba(15,23,42,.08)}
.in25 .rq .av{flex:none;width:58px;height:58px;border-radius:50%;background:#E2E8F0;color:#475569;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:26px}
.in25 .rq b{display:block;font-weight:800;font-size:30px;color:#0F172A}
.in25 .rq small{display:block;font-weight:700;font-size:22px;color:#64748B;margin-top:2px}
.in25 .rq i{margin-left:auto;font-style:normal;flex:none;padding:6px 16px;border-radius:999px;font-weight:800;font-size:22px}
.in25 .v{background:#EFF6FF;color:#2563EB}.in25 .e{background:#FBF3DC;color:#6B4E16}.in25 .a{background:#F3E8FF;color:#6D28D9}
.in25 .ft{height:8px}
/* commode à 3 tiroirs */
.cm25{position:absolute;width:560px;border-radius:26px;background:#E9DCC0;border:4px solid #C9B48A;padding:22px;box-shadow:0 30px 70px rgba(0,0,0,.35)}
.cm25 .tz{position:relative;height:118px;border-radius:16px;background:#F7EFDC;border:3px solid #C9B48A;margin-bottom:16px;display:flex;align-items:center;padding:0 30px;gap:22px;font-weight:800;font-size:32px;color:#0F172A}
.cm25 .tz:last-child{margin-bottom:0}
.cm25 .tz .hn{position:absolute;left:50%;top:14px;width:90px;height:14px;margin-left:-45px;border-radius:8px;background:#8B6F3E}
.cm25 .tz em{font-style:normal;flex:none;display:flex;width:56px;height:56px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:28px;margin-top:14px}
.cm25 .tz span{margin-top:14px}
.cm25 .tz.ok{background:#F0FDF4;border-color:#16A34A}
.cm25 .tz.ok em{background:#16A34A;color:#fff}
.tm25{position:absolute;left:110px;top:900px;padding:16px 30px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:32px}
/* tiroir ouvert dans les en-têtes */
.dr25{position:absolute;left:1500px;top:90px;width:310px;height:110px;border-radius:18px;background:#E9DCC0;border:4px solid #C9B48A}
.dr25 .f{position:absolute;left:14px;right:14px;top:14px;height:78px;border-radius:12px;background:#F7EFDC;border:3px solid #C9B48A;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:24px;color:#6B4E16}
.dr25 .f::before{content:"";position:absolute;left:50%;top:8px;width:60px;height:10px;margin-left:-30px;border-radius:6px;background:#8B6F3E}
/* liste à gauche */
.st25{position:absolute;left:110px;top:340px;width:880px;display:flex;flex-direction:column;gap:18px}
.st25 .o{display:flex;align-items:center;gap:24px;padding:18px 28px;border-radius:26px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 12px 30px rgba(15,23,42,.06)}
.st25 .o i{font-style:normal;flex:none;display:flex;width:68px;height:68px;border-radius:20px;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:36px;font-weight:800}
.st25 .o b{display:block;font-weight:800;font-size:37px;color:#0F172A;line-height:1.1}
.st25 .o small{display:block;font-weight:700;font-size:26px;color:#64748B;margin-top:4px}
/* fiche de format */
.fm25{position:absolute;left:1070px;top:250px;width:740px}
.fm25 .tb{display:flex;gap:12px}
.fm25 .tb div{flex:1;padding:16px 0;border-radius:20px 20px 0 0;background:#E2E8F0;color:#64748B;text-align:center;font-weight:800;font-size:28px}
.fm25 .tb div.on{background:#2563EB;color:#fff}
.fm25 .cd{border-radius:0 0 28px 28px;background:#fff;border:3px solid #2563EB;box-shadow:0 24px 60px rgba(15,23,42,.14);overflow:hidden}
.fm25 .cd .nm{padding:22px 30px 10px;font-weight:800;font-size:36px;color:#0F172A}
.fm25 .cd .nm small{display:block;font-weight:700;font-size:21px;color:#64748B;margin-top:2px}
.fm25 .rw{display:flex;align-items:center;gap:18px;padding:18px 30px;border-top:2px solid #E2E8F0;font-size:29px}
.fm25 .rw i{font-style:normal;flex:none;display:flex;width:52px;height:52px;border-radius:14px;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:26px}
.fm25 .rw u{text-decoration:none;font-weight:700;color:#64748B;width:220px;flex:none}
.fm25 .rw b{font-weight:800;color:#0F172A}
.fm25 .rw.d{background:#FFFBEF}
.pr25{position:absolute;left:1070px;top:810px;width:740px;display:flex;gap:18px}
.pr25 div{flex:1;padding:18px 14px;border-radius:22px;font-weight:800;font-size:25px;text-align:center;white-space:nowrap}
.pr25 .x{background:#FEF2F2;color:#B91C1C;border:2px solid #FCA5A5}
.pr25 .x s{text-decoration-thickness:4px}
.pr25 .y{background:#F0FDF4;color:#15803D;border:2px solid #86EFAC}
/* agenda de la semaine */
.wk25{position:absolute;left:1070px;top:240px;width:740px;border-radius:28px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.12);overflow:hidden}
.wk25 .hd{display:flex;justify-content:space-between;align-items:center;padding:18px 26px;background:#0F172A;color:#fff;font-weight:800;font-size:30px}
.wk25 .hd small{font-size:21px;color:#E9C46A;font-weight:700}
.wk25 .gr{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding:16px 20px 20px}
.wk25 .dd{font-weight:800;font-size:22px;color:#64748B;text-align:center;padding-bottom:4px}
.wk25 .s{height:92px;border-radius:14px;background:#F1F5F9;position:relative}
.wk25 .s u{text-decoration:none;position:absolute;inset:0;border-radius:14px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:19px;line-height:1.15;padding:4px;opacity:0}
.wk25 .s u.r{background:repeating-linear-gradient(45deg,#CBD5E1 0 6px,#E2E8F0 6px 12px);color:#475569}
.wk25 .s u.v{background:#2563EB;color:#fff}
.wk25 .s u.w{background:#E9C46A;color:#0F172A}
.ev25{position:absolute;left:1070px;top:820px;width:740px;display:flex;align-items:center;gap:20px;padding:18px 26px;border-radius:24px;background:#1E293B;color:#fff;font-weight:800;font-size:28px}
.ev25 b{color:#E9C46A}
.ev25 s{color:#FCA5A5;text-decoration-thickness:4px}
.ab25{position:absolute;left:1070px;top:820px;width:740px;padding:20px 26px;border-radius:24px;background:#FFFBEF;border:2px solid #E9C46A;font-weight:700;font-size:28px;color:#334155}
.ab25 b{color:#0F172A}
/* année 2026 */
.ck25{position:absolute;left:110px;top:350px;width:880px;display:flex;flex-direction:column;gap:22px}
.ck25 div{display:flex;align-items:center;gap:26px;padding:22px 30px;border-radius:28px;background:#fff;color:#0F172A;font-weight:800;font-size:36px;line-height:1.15;box-shadow:0 20px 50px rgba(0,0,0,.18)}
.ck25 div i{font-style:normal;flex:none;display:flex;width:72px;height:72px;border-radius:20px;border:4px solid #CBD5E1;color:#fff;align-items:center;justify-content:center;font-size:42px}
.ck25 div small{display:block;font-weight:700;font-size:26px;color:#64748B;margin-top:4px}
.fo25{position:absolute;left:1070px;width:740px;border-radius:26px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.3);overflow:hidden}
.fo25 .hd{display:flex;justify-content:space-between;align-items:center;padding:18px 28px;background:#FBF3DC;font-weight:800;font-size:30px;color:#0F172A}
.fo25 .hd small{font-size:21px;color:#6B4E16;font-weight:700}
.fo25 .ls{padding:8px 28px 16px}
.fo25 .ls div{display:flex;justify-content:space-between;align-items:center;padding:11px 0;border-bottom:2px dashed #E2E8F0;font-weight:700;font-size:26px;color:#334155}
.fo25 .ls div:last-child{border-bottom:0}
.fo25 .ls div b{padding:4px 14px;border-radius:999px;font-size:22px;background:#DCFCE7;color:#15803D}
.fo25 .ls div b.w{background:#FEF3C7;color:#B45309}
.fo25 .ls div b.a{background:#EFF6FF;color:#2563EB}
.cpt25{position:absolute;left:110px;top:880px;padding:14px 28px;border-radius:999px;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.4);color:#fff;font-weight:800;font-size:28px}
/* voeux */
.vt25{position:absolute;left:110px;top:150px;width:820px}
.vt25 .k{display:inline-block;padding:12px 28px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:28px}
.vt25 .t{font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.035em;color:#0F172A;margin-top:28px}
.vt25 .t span{color:#2563EB}
.ae25{position:absolute;left:110px;top:640px;width:820px;display:flex;flex-direction:column;gap:18px}
.ae25 div{padding:20px 28px;border-radius:24px;font-weight:800;font-size:32px}
.ae25 .x{background:#FEF2F2;border:2px solid #FCA5A5;color:#B91C1C}
.ae25 .x small,.ae25 .y small{display:block;font-size:22px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:6px}
.ae25 .x s{text-decoration-thickness:4px}
.ae25 .y{background:#F0FDF4;border:2px solid #86EFAC;color:#15803D}
.ph25{position:absolute;left:1120px;top:90px;width:640px;height:900px;border-radius:64px;background:#0F172A;padding:24px}
.ph25 .sc{width:100%;height:100%;border-radius:46px;background:#F6F8FC;padding:30px 28px;overflow:hidden}
.ph25 .tp{font-weight:800;font-size:26px;color:#64748B;text-align:center}
.ph25 .tp b{display:block;font-size:32px;color:#0F172A;margin-top:4px}
.ph25 .bb{margin-top:26px;padding:24px 26px;border-radius:30px 30px 30px 10px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 12px 30px rgba(15,23,42,.08)}
.ph25 .bb p{margin:0 0 16px;font-weight:700;font-size:30px;line-height:1.3;color:#0F172A}
.ph25 .bb p:last-child{margin-bottom:0}
.ph25 .bb p u{text-decoration:none;color:#2563EB;font-weight:800}
.ph25 .n{display:inline-flex;margin-top:22px;padding:10px 20px;border-radius:999px;background:#FBF3DC;color:#6B4E16;font-weight:800;font-size:24px}
/* dans GuidPilot */
.gl25{position:absolute;left:110px;top:320px;width:800px;display:flex;flex-direction:column;gap:16px}
.gl25 div{display:flex;align-items:center;gap:22px;padding:18px 26px;border-radius:26px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 12px 30px rgba(15,23,42,.06)}
.gl25 div i{font-style:normal;flex:none;display:flex;width:62px;height:62px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:30px;font-weight:800}
.gl25 div b{display:block;font-weight:800;font-size:34px;color:#0F172A;line-height:1.1}
.gl25 div small{display:block;font-weight:700;font-size:25px;color:#64748B;margin-top:4px}
.sv25{position:absolute;left:990px;top:300px;width:820px;border-radius:28px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.1);overflow:hidden}
.sv25 .hd{display:flex;justify-content:space-between;align-items:center;padding:18px 28px;background:#F1F5F9;font-weight:800;font-size:28px;color:#0F172A}
.sv25 .hd small{font-weight:700;font-size:20px;color:#64748B}
.sv25 .rw{display:flex;justify-content:space-between;align-items:center;padding:14px 28px;border-top:2px solid #E2E8F0;font-weight:800;font-size:27px;color:#0F172A}
.sv25 .rw span{font-weight:700;font-size:23px;color:#64748B}
.cp25{position:absolute;left:990px;width:820px;border-radius:24px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 18px 50px rgba(15,23,42,.14);overflow:hidden}
.cp25 img{display:block;width:100%}
.cp25 .dm{position:absolute;right:14px;bottom:8px;font-size:17px;font-weight:600;color:#64748B;background:#fff;border:2px solid #E2E8F0;border-radius:999px;padding:3px 14px}
.ring25{position:absolute;border:5px solid #2563EB;border-radius:22px}
.rp25{position:absolute;left:990px;top:880px;padding:14px 26px;border-radius:999px;background:#2563EB;color:#fff;font-weight:800;font-size:28px}
.tr04 div{align-self:stretch;margin:0!important;transform:none}
"""

body, js = "", ""


def clip(id_, cls, a, b, inner, logo=None):
    lg = logo if logo is not None else (LOGOW if cls in ("navy", "blue") else LOGO)
    return f'''
<div id="{id_}" class="clip {cls}" data-start="{r2(a)}" data-duration="{r2(b - a)}" data-track-index="1">
  {lg}
{inner}
</div>'''


TRK = ["Vos formats", "Votre agenda", "Votre année 2026"]


def tracker(cur):
    h = "".join(f'<div class="{"ok" if k < cur else ("on" if k == cur else "")}"><i>{"✓" if k < cur else k + 1}</i>{t}</div>'
                for k, t in enumerate(TRK))
    return f'<div class="tr04">{h}</div>'


def head(id_, num, title):
    return f'''<div class="dh04"><div class="k hid" id="{id_}k"><b>{num}</b>Tiroir {num} sur 3</div>
    <div class="t hid" id="{id_}t">{title}</div></div>
  <div class="dr25 hid" id="{id_}dr"><div class="f" id="{id_}df">Tiroir {num}</div></div>'''


def head_js(id_, a):
    return (f'tl.fromTo("#{id_}k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n'
            + pop(f"#{id_}t", a + .2, E, 40)
            + f'tl.fromTo("#{id_}dr",{{opacity:0}},{{opacity:1,duration:.3}},{r2(a + .1)});\n'
            + f'tl.fromTo("#{id_}df",{{y:0}},{{y:26,duration:.6,ease:"back.out(1.6)"}},{r2(a + .4)});\n')


def item(id_, ic, t, s):
    return f'<div class="o hid" id="{id_}"><i>{ic}</i><div><b>{t}</b><small>{s}</small></div></div>'


def commode(id_, left, top, labels, ok=()):
    rows = "".join(f'<div class="tz{" ok" if k in ok else ""} hid" id="{id_}{k}"><div class="hn"></div><em>{"✓" if k in ok else k + 1}</em><span>{t}</span></div>'
                   for k, t in enumerate(labels))
    return f'<div class="cm25 hid" id="{id_}" style="left:{left}px;top:{top}px">{rows}</div>'


# ---------- 0 : accroche (lisible dès l'image 0)
P = 0
reqs = [("v", "Visio", "Tirage pour 2027 · 45 min", "8:52"), ("e", "Écrite", "Guidance de l'année", "8:55"),
        ("e", "Écrite", "Tirage amour et travail", "8:57"), ("a", "Vocale", "Guidance vocale de l'année", "8:58"),
        ("a", "Vocale", "« Vous pouvez faire vite ? »", "9:00")]
rq = "".join(f'<div class="rq{" hid" if k else ""}" id="q{k}"><div class="av">{k + 1}</div><div><b>{t}</b><small>Nouvelle demande · {h}</small></div><i class="{c}">{f}</i></div>'
             for k, (c, f, t, h) in enumerate(reqs))
body += clip("a", "navy", 0, B[1], f'''
  <div class="hk25"><div class="tg">Tarologue · Voyante · Médium</div>
    <div class="t" id="at">1er janvier, 9&nbsp;h.<br/><span>5 demandes<br/>de tirage.</span></div></div>
  <div class="in25" id="inb"><div class="hd">Demandes reçues<small>1er janv.</small></div>{rq}<div class="ft"></div></div>
  <div class="qs25"><div class="hid" id="x1">⏱ Votre délai&nbsp;?</div><div class="hid" id="x2">€ Votre tarif&nbsp;?</div><div class="hid" id="x3">📁 Sa guidance de l'an dernier&nbsp;?</div></div>
  {commode("cmA", 1150, 230, ["Vos formats", "Votre agenda", "Votre année 2026"])}
  <div class="tm25 hid" id="atm">⏱ Environ 1 heure, avant le 31 décembre</div>''')
js += pop("#q1", tm(P, "Une en visio") - .3, "back.out(1.8)", 30)
js += pop("#q2", tm(P, "deux guidances écrites"), "back.out(1.8)", 30) + pop("#q3", tm(P, "deux guidances écrites") + .35, "back.out(1.8)", 30)
js += pop("#q4", tm(P, "deux guidances vocales"), "back.out(1.8)", 30)
js += pop("#x1", tm(P, "Votre délai"), "back.out(2)") + pop("#x2", tm(P, "Votre tarif"), "back.out(2)") + pop("#x3", tm(P, "Et la guidance"), "back.out(2)")
tA = tm(P, "Dans cette vidéo")
js += f'tl.to("#inb",{{opacity:0,x:80,duration:.4}},{r2(tA - .1)});\n'
js += f'tl.to(".qs25",{{opacity:0,duration:.35}},{r2(tA - .1)});\n'
js += pop("#cmA", tA + .2, E, 50) + "".join(pop(f"#cmA{k}", tm(P, "en rangeant") + .3 * k, "back.out(1.8)", 20) for k in range(3))
js += pop("#atm", tm(P, "Comptez"), "back.out(2)")

# ---------- 1 : tiroir 1 formats
P, a = 1, B[1]
body += clip("g1", "light", a, B[2], head("g1", 1, "Vos <span>formats</span>") + '''
  <div class="st25">''' + item("g1a", "⏱", "La durée", "Ou la longueur de la guidance")
    + item("g1b", "€", "Le tarif", "Écrit, sans surprise")
    + item("g1c", "✉", "Ce que la cliente reçoit", "Une visio, un texte, un audio")
    + item("g1d", "⌛", "Le délai de livraison", "Par exemple : sous 5 jours") + '''</div>
  <div class="fm25 hid" id="fm"><div class="tb"><div id="tbv">Visio</div><div class="on" id="tbe">Écrite</div><div id="tba">Vocale</div></div>
    <div class="cd"><div class="nm">Votre fiche de prestation<small>Exemple : guidance écrite de l'année · Illustration</small></div>
      <div class="rw"><i>⏱</i><u>Longueur</u><b class="hid" id="f1">2 pages environ</b></div>
      <div class="rw"><i>€</i><u>Tarif</u><b class="hid" id="f2">Votre tarif, affiché</b></div>
      <div class="rw"><i>✉</i><u>Elle reçoit</u><b class="hid" id="f3">Un texte, dans son espace</b></div>
      <div class="rw d"><i>⌛</i><u>Délai</u><b class="hid" id="f4">Sous 5 jours</b></div></div></div>
  <div class="pr25"><div class="x hid" id="px"><s>« Je vous l'envoie ce soir »</s></div><div class="y hid" id="py">✓ « Livrée sous 5 jours »</div></div>''' + tracker(0))
js += head_js("g1", a) + pop(".tr04", a + .3, E, 20) + pop("#fm", a + .7, E, 50)
for k, ph in enumerate(("la visio", "la guidance écrite", "et la guidance vocale")):
    tid = ("tbv", "tbe", "tba")[k]
    js += f'tl.set(".fm25 .tb div",{{attr:{{class:""}}}},{tm(P, ph)});\ntl.set("#{tid}",{{attr:{{class:"on"}}}},{tm(P, ph)});\n'
js += f'tl.set(".fm25 .tb div",{{attr:{{class:""}}}},{r2(tm(P, "écrivez") + .2)});\ntl.set("#tbe",{{attr:{{class:"on"}}}},{r2(tm(P, "écrivez") + .2)});\n'
js += pop("#g1a", tm(P, "la durée")) + pop("#f1", tm(P, "la durée"), "back.out(2)")
js += pop("#g1b", tm(P, "le tarif")) + pop("#f2", tm(P, "le tarif"), "back.out(2)")
js += pop("#g1c", tm(P, "ce que la cliente")) + pop("#f3", tm(P, "ce que la cliente"), "back.out(2)")
js += pop("#g1d", tm(P, "et le délai")) + pop("#f4", tm(P, "et le délai"), "back.out(2)")
js += f'tl.to("#fm",{{scale:1.03,duration:.4,yoyo:true,repeat:1,ease:"sine.inOut"}},{tm(P, "En janvier")});\n'
js += pop("#px", tm(P, "vous évite"), "back.out(1.8)") + pop("#py", tm(P, "à tout le monde") - .2, "back.out(2)")

# ---------- 2 : tiroir 2 agenda
P, a = 2, B[2]
days = ["Lun", "Mar", "Mer", "Jeu", "Ven"]
grid = {  # (ligne, jour) -> (classe, libellé)
    (0, 0): ("v", "Visio"), (0, 1): ("w", "Rédaction"), (0, 2): ("r", "Repos"), (0, 3): ("v", "Visio"), (0, 4): ("w", "Rédaction"),
    (1, 0): ("w", "Rédaction"), (1, 1): ("v", "Visio"), (1, 2): ("r", "Repos"), (1, 3): ("w", "Audio"), (1, 4): ("v", "Visio"),
    (2, 0): ("v", "Visio"), (2, 1): ("w", "Audio"), (2, 2): ("r", "Repos"), (2, 3): ("v", "Visio"), (2, 4): ("r", "Repos"),
}
cells = "".join(f'<div class="dd">{d}</div>' for d in days)
ids = {"r": [], "v": [], "w": []}
for r in range(3):
    for d in range(5):
        c, lab = grid[(r, d)]
        cid = f"w{r}{d}"; ids[c].append(cid)
        cells += f'<div class="s"><u class="{c}" id="{cid}">{lab}</u></div>'
body += clip("g2", "cream", a, B[3], head("g2", 2, "Votre <span>agenda</span>") + '''
  <div class="st25">''' + item("g2a", "⛔", "Bloquez d'abord", "Vos jours de repos")
    + item("g2b", "✍", "Des plages pour rédiger", "Et pour enregistrer vos guidances")
    + item("g2c", "☾", "Sinon, c'est le soir", "Une guidance écrite prend du temps")
    + item("g2d", "✉", "Votre date de reprise", "Dans votre message d'absence") + f'''</div>
  <div class="wk25 hid" id="wk"><div class="hd">Une semaine de janvier<small>Illustration</small></div><div class="gr">{cells}</div></div>
  <div class="ev25 hid" id="ev">☾ <s>21:30 · Guidance à rédiger</s> <b>→ dans l'agenda</b></div>
  <div class="ab25 hid" id="abs">✉ Message d'absence&nbsp;: <b>«&nbsp;De retour le lundi 4&nbsp;janvier. Réservez sur ma page.&nbsp;»</b></div>''' + tracker(1))
js += head_js("g2", a) + pop("#wk", a + .6, E, 50)
js += pop("#g2a", tm(P, "Bloquez")) + "".join(f'tl.to("#{c}",{{opacity:1,duration:.25}},{r2(tm(P, "Bloquez") + .5 + .08 * i)});\n' for i, c in enumerate(ids["r"]))
js += pop("#g2b", tm(P, "Puis réservez")) + "".join(f'tl.to("#{c}",{{opacity:1,duration:.25}},{r2(tm(P, "Puis réservez") + .5 + .12 * i)});\n' for i, c in enumerate(ids["w"]))
js += "".join(f'tl.to("#{c}",{{opacity:1,duration:.25}},{r2(tm(P, "pas seulement") + .08 * i)});\n' for i, c in enumerate(ids["v"]))
js += pop("#g2c", tm(P, "Une guidance écrite")) + pop("#ev", tm(P, "si elle n'a pas"), "back.out(1.6)")
js += f'tl.to("#ev",{{opacity:0,duration:.3}},{r2(tm(P, "Enfin") - .1)});\n'
js += pop("#g2d", tm(P, "Enfin")) + pop("#abs", tm(P, "Enfin") + .3, "back.out(1.6)")

# ---------- 3 : CTA oral + offre
P, a = 3, B[3]
body += clip("cta", "navy", a, B[4], '''
  <div class="ctaC" style="top:110px"><div class="k hid" id="ck">CES CONSEILS VOUS AIDENT&nbsp;?</div>
    <div class="b hid" id="cb2">2 vidéos par semaine<br/><span>pour les tarologues, voyantes et médiums</span></div>
    <div class="ytb hid" id="cy"><i></i>Abonnez-vous</div></div>
  <div class="gift hid" id="cg" style="top:680px"><div>🎁 Jusqu'au 31 décembre&nbsp;: 1 an de GuidPilot pour 99&nbsp;€, payé une fois</div></div>
  <div class="dsc hid" id="cd" style="top:840px">↓ <span><b>Le lien</b> est en 1re ligne de la description</span></div>''')
js += pop("#ck", a + .1, E) + pop("#cb2", a + .4, E, 40) + pop("#cy", tm(P, "abonnez-vous"), "back.out(2)")
js += f'tl.to("#cy",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(tm(P, "abonnez-vous") + .8)});\n'
js += pop("#cg", tm(P, "Et jusqu'au") - .1, "back.out(1.8)") + pop("#cd", tm(P, "Le lien"))

# ---------- 4 : tiroir 3 année 2026
P, a = 4, B[4]
body += clip("g3", "blue", a, B[5], head("g3", 3, "Votre <span>année 2026</span>") + '''
  <div class="ck25"><div class="hid" id="k1"><i id="k1i"></i><span>Guidances rangées<small>Au nom de chaque cliente</small></span></div>
    <div class="hid" id="k2"><i id="k2i"></i><span>Paiements en attente : 1 relance<small>Une seule fois, un message court</small></span></div>
    <div class="hid" id="k3"><i id="k3i"></i><span>Factures de l'année ensemble<small>Prêtes pour votre comptable</small></span></div></div>
  <div class="fo25 hid" id="fo1" style="top:250px"><div class="hd">📁 Cliente · Claire D.<small>Illustration</small></div>
    <div class="ls"><div>Guidance écrite · mars 2026<b class="a">Écrite</b></div><div>Guidance vocale · oct. 2026<b class="a">Audio</b></div></div></div>
  <div class="fo25 hid" id="fo2" style="top:520px"><div class="hd">€ Règlements de décembre<small>Illustration</small></div>
    <div class="ls"><div>Visio · 14 déc.<b>Payé</b></div><div>Guidance écrite · 19 déc.<b class="w hid" id="fow">Relancé 1 fois</b></div></div></div>
  <div class="fo25 hid" id="fo3" style="top:780px"><div class="hd">🧾 Factures 2026<small>Illustration</small></div></div>
  <div class="cpt25 hid" id="cpt">En cas de doute&nbsp;: votre comptable</div>''' + tracker(2))
js += head_js("g3", a)
for k, ph in ((1, "Un :"), (2, "Deux :"), (3, "Trois :")):
    js += pop(f"#k{k}", tm(P, ph), "back.out(1.6)", 40) + pop(f"#fo{k}", tm(P, ph) + .25, E, 40)
    js += f'tl.to("#k{k}i",{{background:"#16A34A",borderColor:"#16A34A",duration:.3}},{r2(tm(P, ph) + 1.4)});\n'
    js += f'tl.set("#k{k}i",{{innerHTML:"✓"}},{r2(tm(P, ph) + 1.4)});\n'
js += pop("#fow", tm(P, "une seule fois"), "back.out(2)")
js += pop("#cpt", tm(P, "En cas de doute"), "back.out(2)")

# ---------- 5 : message de voeux + commode rangée
P, a = 5, B[5]
body += clip("vx", "cream", a, B[6], '''
  <div class="vt25"><div class="k hid" id="vk">✓ Les 3 tiroirs sont rangés</div>
    <div class="t hid" id="vt">Un message<br/>de <span>vœux</span>,<br/>sans rien vendre</div></div>
  <div class="ae25"><div class="x hid" id="vx1"><small>À éviter</small><s>« 2027 sera votre année »</s></div>
    <div class="y hid" id="vy1"><small>Préférez</small>Vos consultations, jamais un résultat</div></div>
  <div class="ph25 hid" id="vp"><div class="sc"><div class="tp">Message à vos clientes<b>3 lignes</b></div>
    <div class="bb hid" id="vbb"><p class="hid" id="v1">Merci pour votre confiance en 2026.</p>
      <p class="hid" id="v2">Je reprends les consultations le lundi 4&nbsp;janvier.</p>
      <p class="hid" id="v3">Pour réserver&nbsp;: <u>le lien de votre page</u></p></div>
    <div class="n">Exemple</div></div></div>''')
js += pop("#vk", a + .05, "back.out(2)") + pop("#vt", a + .3, E, 40) + pop("#vp", a + .7, E, 60)
js += pop("#vbb", tm(P, "merci pour") - .2, E) + pop("#v1", tm(P, "merci pour"), "back.out(1.8)") + pop("#v2", tm(P, "votre date de reprise"), "back.out(1.8)") + pop("#v3", tm(P, "et le lien"), "back.out(1.8)")
js += pop("#vx1", tm(P, "Aucune promesse"), "back.out(1.8)") + pop("#vy1", tm(P, "vous parlez"), "back.out(1.8)")

# ---------- 6 : dans GuidPilot
P, a = 6, B[6]
fr = 820 / 1270  # finance.png et guid.png -> 820 px
body += clip("gp", "light", a, B[7], f'''
  <div class="hdr" style="top:100px"><div class="chap hid" id="gpk"><b>✓</b>Dans GuidPilot</div>
    <div class="h hid" id="gph" style="color:#0F172A">Les 3 tiroirs, <span>au même endroit</span></div></div>
  <div class="gl25"><div class="hid" id="l1"><i>1</i><span><b>Vos prestations, sur votre page</b><small>Format, durée, tarif, déroulé</small></span></div>
    <div class="hid" id="l2"><i>2</i><span><b>Vos disponibilités</b><small>Jours et horaires</small></span></div>
    <div class="hid" id="l3"><i>3</i><span><b>Guidances écrites et vocales</b><small>Dans la fiche cliente et son espace privé</small></span></div>
    <div class="hid" id="l4"><i>€</i><span><b>Factures numérotées, à encaisser</b><small>Rappel de paiement en un clic</small></span></div></div>
  <div class="sv25 hid" id="sv"><div class="hd">Vos prestations<small>Illustration</small></div>
    <div class="rw">Tirage en visio<span>45 min · Visio</span></div>
    <div class="rw">Guidance écrite de l'année<span>Écrite</span></div>
    <div class="rw">Guidance vocale<span>Audio</span></div></div>
  <div class="cp25 hid" id="cgu" style="top:300px;height:{r2(500 * fr)}px"><img src="assets/guid.png" alt="" /><span class="dm">Compte de démonstration</span>
    <div class="ring25 hid" id="rg1" style="left:{r2(210 * fr)}px;top:{r2(248 * fr)}px;width:{r2(190 * fr)}px;height:{r2(40 * fr)}px"></div></div>
  <div class="cp25 hid" id="cfi" style="top:660px"><img src="assets/finance.png" alt="" /><span class="dm">Compte de démonstration</span>
    <div class="ring25 hid" id="rg2" style="left:{r2(336 * fr)}px;top:{r2(90 * fr)}px;width:{r2(290 * fr)}px;height:{r2(104 * fr)}px"></div></div>
  <div class="rp25 hid" id="rp">🔔 Envoyer un rappel de paiement</div>''')
js += pop("#gpk", a + .05) + pop("#gph", a + .25, E, 40)
js += pop("#l1", tm(P, "Chaque prestation"), "back.out(1.6)", 40) + pop("#sv", tm(P, "Chaque prestation") + .2, E, 50)
js += pop("#l2", tm(P, "Vos jours"), "back.out(1.6)", 40)
js += f'tl.to("#sv",{{opacity:0,y:-30,duration:.35}},{r2(tm(P, "Les guidances") - .15)});\n'
js += pop("#l3", tm(P, "Les guidances"), "back.out(1.6)", 40) + pop("#cgu", tm(P, "Les guidances") + .1, E, 50)
js += f'tl.fromTo("#rg1",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{r2(tm(P, "vocales") + .1)});\n'
js += pop("#l4", tm(P, "Les factures"), "back.out(1.6)", 40) + pop("#cfi", tm(P, "le tableau de bord"), E, 50)
js += f'tl.fromTo("#rg2",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{r2(tm(P, "ce qui reste") + .1)});\n'
js += pop("#rp", tm(P, "avec un rappel"), "back.out(2)")

# ---------- 7 : récap
P, a = 7, B[7]
rc = [("Des formats écrits<br/><span>avec leur délai de livraison</span>", "des formats", ""),
      ("Un agenda<br/><span>qui garde du temps pour rédiger</span>", "Un agenda", ""),
      ("Votre année 2026 rangée<br/><span>avant le 1er janvier</span>", "Et une année", " g")]
rcs = "".join(f'<div class="rcard{c} hid" id="rc{i}"><b>{i + 1}</b><div>{t}</div></div>' for i, (t, _, c) in enumerate(rc))
body += clip("r", "cream", a, B[8], f'''
  <div class="hdr" style="top:130px"><div class="chap hid" id="rk"><b>✓</b>En résumé · Votre activité prête pour janvier</div></div>
  <div class="rc">{rcs}</div>''')
js += pop("#rk", a + .05, E) + "".join(pop(f"#rc{i}", tm(P, k) - .05, y=50) for i, (_, k, _) in enumerate(rc))

# ---------- 8 : offre de Noël puis écran de fin
P, a = 8, B[8]
tz = r2(EN[8] + .3)
body += clip("o", "navy", a, tz, '''
  <img src="assets/logo_blanc.png" alt="GuidPilot" style="position:absolute;left:50%;top:40px;width:280px;margin-left:-140px" />
  <div class="top14 hid" id="o14" style="top:140px"><div>Pour commencer&nbsp;: 14 jours gratuits · sans carte bancaire</div></div>
  <div class="xm hid" id="ox" style="top:250px"><div class="k">🎁 OFFRE DE NOËL · JUSQU'AU 31 DÉCEMBRE</div>
    <div class="p">1 an pour <span>99&nbsp;€</span></div>
    <div class="s">payé une seule fois</div>
    <div class="c hid" id="oc">au lieu de 29&nbsp;€/mois, soit 348&nbsp;€ sur un an</div>
    <div class="ch hid" id="oe">Possible pendant l'essai : les 12 mois démarrent à la fin de l'essai</div>
    <div class="np hid" id="on">✓ Aucun prélèvement automatique · au bout d'un an, vous choisissez</div></div>
  <div class="dsc hid" id="od" style="top:950px">↓ <span><b>Le lien</b> est dans la description</span></div>''', logo="")
js += pop("#o14", tm(P, "démarrez par"), "back.out(2)") + pop("#ox", tm(P, "Et jusqu'au"), E, 40)
js += pop("#oc", tm(P, "au lieu de"), "back.out(1.8)") + pop("#oe", tm(P, "Vous pouvez la prendre"), "back.out(1.8)")
js += pop("#on", tm(P, "Aucun prélèvement"), "back.out(1.8)")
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
<script src="vendor/gsap.min.js"></script><style>{CSS}{EXTRAS}{EXTRA13}{EXTRA08}{EXTRA}</style></head><body>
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
d = ATELIER / "build" / "yt-janvier-guidance"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png", "finance.png", "guid.png"): shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(WAV, d / "assets" / "voix.wav")
(d / "index.html").write_text(html)
print("ok", d, DUR, "CTA", r2(ST[3]), f"({ST[3] / total:.0%})", "fin", tz)
