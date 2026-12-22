"""Vidéo YouTube 1920x1080 : « Thérapeute : préparer votre cabinet pour janvier (agenda, tarifs, factures) »
(CONSEIL + offre de Noël · public thérapeutes, mardi 22/12/2026 — programme du 17/11 au 31/12/2026).
Usage : python3 gen_janvier_therapeutes.py <voix.wav> [DUR]  -> build/yt-janvier-therapeutes/
Voix : UN fichier (voix/2026-12-22_yt-janvier-therapeutes.mp3), 9 paragraphes séparés par <break time="1.1s" />
(texte : janvier_therapeutes_paras.py) ; découpage sur les 8 plus longs silences + tm() (repris de gen_carte_cadeau_therapeutes.py).
Structure NOUVELLE « les 3 messages du 2 janvier » : accroche = « Le 2 janvier, 3 messages. » lisible dès l'image 0 + téléphone
où arrivent 3 messages de clientes (reprise, tarif, facture) -> 3 réglages, chacun relié à un des messages (« Réponse prête »
à la fin) : 1 agenda = calendrier de janvier qui se remplit (repos bloqués d'abord, créneaux ouverts, 1 créneau libre par
semaine, message d'absence) · 2 tarifs = annonce écrite puis fiche de prestation en 4 lignes · CTA oral + offre (~37 %) ·
3 factures = 3 cases cochées + dossier de l'année + numérotation qui se suit -> « le cadeau que vous vous faites » = rendez-vous
du 28 décembre avec son cabinet -> Dans GuidPilot (disponibilités illustrées + capture démo finance.png) -> récap -> offre -> fin.
Faits vérifiés en base le 22/12 : availability_rules (jour + horaires), services (durée, format, tarif, description,
déroulé), invoice_counters (numérotation à la suite). Aucune fonction « congés » citée (n'existe pas en base).
Aucune personne, aucun vocabulaire médical, aucun superlatif, jamais 49 ni 69 €.
"""
import pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from janvier_therapeutes_paras import PARAS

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
.hk22{position:absolute;left:110px;top:120px;width:820px}
.hk22 .tg{display:inline-block;padding:12px 30px;border-radius:999px;background:#1E293B;border:2px solid #475569;color:#E2E8F0;font-weight:800;font-size:28px}
.hk22 .t{font-weight:800;font-size:120px;line-height:1.02;letter-spacing:-.04em;color:#fff;margin-top:34px}
.hk22 .t span{color:#E9C46A}
.hk22 .s{font-weight:700;font-size:36px;color:#CBD5E1;margin-top:30px;line-height:1.3}
.ph22{position:absolute;left:1050px;top:110px;width:720px;height:860px;border-radius:64px;background:#1E293B;border:3px solid #475569;padding:26px}
.ph22 .sc{width:100%;height:100%;border-radius:44px;background:#F6F8FC;padding:34px 30px;position:relative;overflow:hidden}
.ph22 .tp{display:flex;justify-content:space-between;font-weight:800;font-size:28px;color:#0F172A}
.ph22 .tp span{color:#64748B;font-weight:700}
.nt22{margin-top:26px;border-radius:28px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 14px 34px rgba(15,23,42,.1);padding:24px 28px}
.nt22 small{display:flex;justify-content:space-between;font-weight:700;font-size:24px;color:#64748B}
.nt22 b{display:block;font-weight:800;font-size:40px;line-height:1.15;color:#0F172A;margin-top:10px}
.nt22 i{font-style:normal;display:inline-flex;padding:4px 14px;border-radius:999px;font-size:22px;font-weight:800}
.nt22 .c1{background:#EFF6FF;color:#2563EB}.nt22 .c2{background:#FBF3DC;color:#6B4E16}.nt22 .c3{background:#DCFCE7;color:#15803D}
.ch22{position:absolute;left:110px;top:760px;display:flex;gap:20px}
.ch22 div{display:flex;align-items:center;gap:14px;padding:18px 32px;border-radius:999px;background:#fff;color:#0F172A;font-weight:800;font-size:34px}
.ch22 div.g{background:#E9C46A}
/* liste à gauche, compacte */
.st22{position:absolute;left:110px;top:380px;width:880px;display:flex;flex-direction:column;gap:18px}
.st22 .o{display:flex;align-items:center;gap:24px;padding:18px 28px;border-radius:26px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 12px 30px rgba(15,23,42,.06)}
.st22 .o i{font-style:normal;flex:none;display:flex;width:68px;height:68px;border-radius:20px;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:36px;font-weight:800}
.st22 .o b{display:block;font-weight:800;font-size:38px;color:#0F172A;line-height:1.1}
.st22 .o small{display:block;font-weight:700;font-size:27px;color:#64748B;margin-top:4px}
.st22 .o.on{border-color:#2563EB}
/* message relié en haut à droite */
.rq22{position:absolute;left:1050px;top:120px;width:760px;justify-content:flex-end;display:flex;align-items:center;gap:16px}
.rq22 .b{white-space:nowrap;padding:16px 24px;border-radius:30px 30px 30px 8px;background:#fff;border:2px solid #E2E8F0;font-weight:800;font-size:28px;color:#0F172A;box-shadow:0 12px 30px rgba(15,23,42,.08)}
.rq22 .k{flex:none;padding:12px 20px;border-radius:16px;border:4px solid #16A34A;color:#15803D;background:#F0FDF4;font-weight:800;font-size:22px;transform:rotate(-5deg)}
/* calendrier de janvier */
.cal22{position:absolute;left:1110px;top:230px;width:700px;border-radius:30px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.12);overflow:hidden}
.cal22 .hd{display:flex;justify-content:space-between;align-items:center;padding:20px 28px;background:#0F172A;color:#fff;font-weight:800;font-size:32px}
.cal22 .hd small{font-size:22px;color:#E9C46A;font-weight:700}
.cal22 .dw{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;padding:14px 20px 4px;font-weight:800;font-size:22px;color:#64748B;text-align:center}
.cal22 .gr{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;padding:6px 20px 20px}
.cal22 .d{position:relative;height:82px;border-radius:14px;background:#F1F5F9;color:#334155;font-weight:800;font-size:26px;padding:8px 10px}
.cal22 .d u{text-decoration:none;position:absolute;left:8px;right:8px;bottom:8px;height:26px;border-radius:8px;opacity:0;font-size:17px;line-height:26px;text-align:center;font-weight:800}
.cal22 .d u.r{background:repeating-linear-gradient(45deg,#CBD5E1 0 6px,#E2E8F0 6px 12px);color:#475569}
.cal22 .d u.o{background:#2563EB;color:#fff}
.cal22 .d u.l{background:#E9C46A;color:#0F172A}
.ab22{position:absolute;left:1110px;top:760px;width:700px;padding:20px 26px;border-radius:24px;background:#FFFBEF;border:2px solid #E9C46A;font-weight:700;font-size:28px;color:#334155}
.ab22 b{color:#0F172A}
.lg22{position:absolute;left:1110px;top:880px;display:flex;gap:16px;font-weight:700;font-size:22px;color:#64748B}
.lg22 span{display:inline-flex;align-items:center;gap:8px}.lg22 em{display:inline-block;width:22px;height:22px;border-radius:6px}
/* tarifs */
.an22{position:absolute;left:1110px;top:250px;width:700px;border-radius:30px;background:#fff;border:3px solid #E9C46A;box-shadow:0 24px 60px rgba(15,23,42,.12);padding:30px 34px}
.an22 small{display:block;font-weight:800;font-size:24px;letter-spacing:.1em;text-transform:uppercase;color:#B7791F}
.an22 p{margin:14px 0 0;font-weight:700;font-size:33px;line-height:1.35;color:#0F172A;font-style:italic}
.an22 .ok{display:inline-block;margin-top:18px;padding:8px 18px;border-radius:999px;background:#DCFCE7;color:#15803D;font-weight:800;font-size:24px;font-style:normal}
.fi22{position:absolute;left:1110px;top:250px;width:700px;border-radius:30px;background:#fff;border:3px solid #2563EB;box-shadow:0 24px 60px rgba(15,23,42,.14);overflow:hidden}
.fi22 .hd{padding:24px 32px;background:#EFF6FF;font-weight:800;font-size:36px;color:#1D4ED8}
.fi22 .hd small{display:block;font-size:22px;color:#64748B;font-weight:700;margin-top:4px}
.fi22 .rw{display:flex;align-items:center;gap:20px;padding:22px 32px;border-top:2px solid #E2E8F0;font-size:31px}
.fi22 .rw i{font-style:normal;flex:none;display:flex;width:56px;height:56px;border-radius:16px;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:28px}
.fi22 .rw u{text-decoration:none;font-weight:700;color:#64748B;width:150px;flex:none}
.fi22 .rw b{font-weight:800;color:#0F172A}
/* factures */
.ck22{position:absolute;left:110px;top:380px;width:880px;display:flex;flex-direction:column;gap:22px}
.ck22 div{display:flex;align-items:center;gap:26px;padding:24px 30px;border-radius:28px;background:#fff;color:#0F172A;font-weight:800;font-size:38px;line-height:1.15;box-shadow:0 20px 50px rgba(0,0,0,.18)}
.ck22 div i{font-style:normal;flex:none;display:flex;width:72px;height:72px;border-radius:20px;border:4px solid #CBD5E1;color:#fff;align-items:center;justify-content:center;font-size:42px}
.ck22 div small{display:block;font-weight:700;font-size:27px;color:#64748B;margin-top:4px}
.fd22{position:absolute;left:1110px;top:240px;width:700px;border-radius:30px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.3);overflow:hidden}
.fd22 .hd{display:flex;justify-content:space-between;align-items:center;padding:22px 30px;background:#FBF3DC;font-weight:800;font-size:34px;color:#0F172A}
.fd22 .hd small{font-size:22px;color:#6B4E16;font-weight:700}
.fd22 .ls{padding:14px 30px 22px}
.fd22 .ls div{display:flex;justify-content:space-between;padding:12px 0;border-bottom:2px dashed #E2E8F0;font-weight:700;font-size:27px;color:#334155}
.fd22 .ls div b{color:#15803D}.fd22 .ls div b.w{color:#B45309}
.nb22{position:absolute;left:1110px;top:640px;width:700px}
.nb22 .row{display:flex;align-items:center;gap:12px}
.nb22 .row div{flex:1;padding:16px 10px;border-radius:20px;background:#fff;text-align:center;font-weight:800;font-size:28px;color:#0F172A}
.nb22 .row div small{display:block;font-size:20px;color:#64748B;font-weight:700;margin-top:4px}
.nb22 .row div.j{background:#E9C46A}
.nb22 .row s{text-decoration:none;color:#BFDBFE;font-weight:800;font-size:34px}
.nb22 .lb{margin-top:16px;text-align:center;font-weight:800;font-size:30px;color:#fff}
.nb22 .cm22{margin-top:14px;text-align:center;font-weight:800;font-size:26px;color:#DBEAFE}
/* le cadeau */
.gt22{position:absolute;left:110px;top:170px;width:760px}
.gt22 .k{display:inline-block;padding:12px 28px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:28px}
.gt22 .t{font-weight:800;font-size:96px;line-height:1.04;letter-spacing:-.035em;color:#0F172A;margin-top:30px}
.gt22 .t span{color:#2563EB}
.ev22{position:absolute;left:960px;top:150px;width:850px;border-radius:34px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 30px 80px rgba(15,23,42,.16);overflow:hidden}
.ev22 .bd{height:16px;background:#E9C46A}
.ev22 .dt{display:flex;align-items:center;gap:24px;padding:28px 36px 10px}
.ev22 .dt .dd{flex:none;width:120px;border-radius:22px;background:#0F172A;color:#fff;text-align:center;padding:12px 0}
.ev22 .dt .dd small{display:block;font-weight:700;font-size:22px;color:#E9C46A}.ev22 .dt .dd b{display:block;font-weight:800;font-size:56px;line-height:1}
.ev22 .dt .tt b{display:block;font-weight:800;font-size:42px;color:#0F172A}.ev22 .dt .tt small{display:block;font-weight:700;font-size:30px;color:#2563EB;margin-top:6px}
.ev22 .it{display:flex;align-items:center;gap:20px;margin:14px 36px;padding:18px 24px;border-radius:20px;background:#F6F8FC;font-weight:800;font-size:32px;color:#0F172A}
.ev22 .it i{font-style:normal;flex:none;display:flex;width:50px;height:50px;border-radius:14px;background:#DCFCE7;color:#15803D;align-items:center;justify-content:center;font-size:28px}
.ev22 .ft{height:24px}
.sm22{position:absolute;left:110px;top:720px;display:flex;flex-direction:column;gap:18px}
.sm22 div{display:inline-flex;align-items:center;gap:16px;padding:18px 30px;border-radius:999px;background:#fff;border:2px solid #E2E8F0;font-weight:800;font-size:34px;color:#0F172A;width:fit-content}
/* dans GuidPilot */
.gl22{position:absolute;left:110px;top:330px;width:820px;display:flex;flex-direction:column;gap:18px}
.gl22 div{display:flex;align-items:center;gap:24px;padding:20px 28px;border-radius:26px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 12px 30px rgba(15,23,42,.06)}
.gl22 div i{font-style:normal;flex:none;display:flex;width:66px;height:66px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:32px;font-weight:800}
.gl22 div b{display:block;font-weight:800;font-size:36px;color:#0F172A;line-height:1.1}
.gl22 div small{display:block;font-weight:700;font-size:26px;color:#64748B;margin-top:4px}
.dp22{position:absolute;left:1010px;top:280px;width:800px;border-radius:28px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.1);overflow:hidden}
.dp22 .hd{display:flex;justify-content:space-between;align-items:center;padding:20px 30px;background:#F1F5F9;font-weight:800;font-size:30px;color:#0F172A}
.dp22 .hd small{font-weight:700;font-size:20px;color:#64748B}
.dp22 .rw{display:flex;justify-content:space-between;align-items:center;padding:12px 30px;border-top:2px solid #E2E8F0;font-weight:700;font-size:28px;color:#334155}
.dp22 .rw b{padding:6px 18px;border-radius:999px;background:#EFF6FF;color:#2563EB;font-size:26px}
.dp22 .rw b.x{background:#F1F5F9;color:#94A3B8}
.fc22{position:absolute;left:1010px;top:705px;width:800px;border-radius:24px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 18px 50px rgba(15,23,42,.14);overflow:hidden}
.fc22 img{display:block;width:100%}
.fc22 .dm{position:absolute;right:14px;bottom:6px;font-size:17px;font-weight:600;color:#64748B;background:#fff;border:2px solid #E2E8F0;border-radius:999px;padding:3px 14px}
.ring22{position:absolute;border:5px solid #2563EB;border-radius:22px}
.tr04 div{align-self:stretch;margin:0!important;transform:none}
.rp22{position:absolute;left:1010px;top:890px;padding:14px 26px;border-radius:999px;background:#2563EB;color:#fff;font-weight:800;font-size:28px}
"""

body, js = "", ""


def clip(id_, cls, a, b, inner, logo=None):
    lg = logo if logo is not None else (LOGOW if cls in ("navy", "blue") else LOGO)
    return f'''
<div id="{id_}" class="clip {cls}" data-start="{r2(a)}" data-duration="{r2(b - a)}" data-track-index="1">
  {lg}
{inner}
</div>'''


TRK = ["Votre agenda", "Vos tarifs", "Vos factures"]


def tracker(cur):
    h = "".join(f'<div class="{"ok" if k < cur else ("on" if k == cur else "")}"><i>{"✓" if k < cur else k + 1}</i>{t}</div>'
                for k, t in enumerate(TRK))
    return f'<div class="tr04">{h}</div>'


def head(id_, num, title):
    return f'''<div class="dh04"><div class="k hid" id="{id_}k"><b>{num}</b>Réglage {num} sur 3</div>
    <div class="t hid" id="{id_}t">{title}</div></div>'''


def head_js(id_, a):
    return (f'tl.fromTo("#{id_}k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n'
            + pop(f"#{id_}t", a + .2, E, 40))


def item(id_, ic, t, s):
    return f'<div class="o hid" id="{id_}"><i>{ic}</i><div><b>{t}</b><small>{s}</small></div></div>'


def reply(id_, q):
    return f'<div class="rq22"><div class="b hid" id="{id_}b">{q}</div><div class="k hid" id="{id_}s">✓ Réponse prête</div></div>'


# ---------- 0 : accroche (lisible dès l'image 0)
P = 0
body += clip("a", "navy", 0, B[1], '''
  <div class="hk22"><div class="tg">Sophrologue · Praticienne Reiki · Réflexologue</div>
    <div class="t" id="at">Le 2 janvier,<br/><span>3 messages.</span></div>
    <div class="s hid" id="as">Avant même votre première séance.</div></div>
  <div class="ph22"><div class="sc"><div class="tp">Messages<span>2 janv. · 8:47</span></div>
    <div class="nt22" id="n1"><small><i class="c1">Cliente</i>8:41</small><b>« Vous reprenez quand ? »</b></div>
    <div class="nt22 hid" id="n2"><small><i class="c2">Cliente</i>8:44</small><b>« C'est toujours le même tarif ? »</b></div>
    <div class="nt22 hid" id="n3"><small><i class="c3">Cliente</i>8:47</small><b>« Vous pouvez me renvoyer ma facture ? »</b></div>
  </div></div>
  <div class="ch22"><div class="hid" id="c1">▦ Agenda</div><div class="hid" id="c2">€ Tarifs</div><div class="hid" id="c3">🧾 Factures</div></div>
  <div class="ch22" style="top:870px"><div class="g hid" id="c4">⏱ 1 heure en décembre</div></div>''')
js += f'tl.to("#n1",{{scale:1.04,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},0.3);\n'
js += pop("#n2", tm(P, "« C'est toujours") - .1, "back.out(1.8)", 40) + pop("#n3", tm(P, "« Vous pouvez") - .1, "back.out(1.8)", 40)
js += pop("#as", tm(P, "avant votre"), E)
js += pop("#c1", tm(P, "votre agenda"), "back.out(2)") + pop("#c2", tm(P, "vos tarifs"), "back.out(2)") + pop("#c3", tm(P, "et vos factures"), "back.out(2)")
js += pop("#c4", tm(P, "Une heure"), "back.out(2)")

# ---------- 1 : agenda
P, a = 1, B[1]
days = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam"]
weeks = [4, 11, 18, 25]
cells, rep, opn, lib = "", [], [], []
for w, d0 in enumerate(weeks):
    for k in range(6):
        cid = f"d{w}{k}"
        if k == 2 or k == 5:
            kind, lab = "r", "Repos"; rep.append(cid)
        elif (w, k) in ((0, 4), (1, 0), (2, 3), (3, 1)):
            kind, lab = "l", "Libre"; lib.append(cid)
        else:
            kind, lab = "o", "Ouvert"; opn.append(cid)
        cells += f'<div class="d">{d0 + k}<u class="{kind}" id="{cid}">{lab}</u></div>'
body += clip("g1", "light", a, B[2], head("g1", 1, "Votre <span>agenda</span>") + '''
  <div class="st22">''' + item("g1a", "⛔", "Bloquez d'abord", "Vos jours de repos et vos congés")
    + item("g1b", "▦", "Ouvrez 4 semaines", "Les créneaux de janvier, visibles dès maintenant")
    + item("g1c", "★", "1 créneau libre par semaine", "Pour les imprévus")
    + item("g1d", "✉", "Votre date de reprise", "Dans votre message d'absence") + '''</div>
  ''' + reply("g1r", "« Vous reprenez quand ? »") + f'''
  <div class="cal22 hid" id="cal"><div class="hd">Janvier 2027<small>Illustration</small></div>
    <div class="dw">{"".join(f"<div>{d}</div>" for d in days)}</div><div class="gr">{cells}</div></div>
  <div class="ab22 hid" id="abs">✉ Message d'absence&nbsp;: <b>«&nbsp;De retour le lundi 4&nbsp;janvier. Réservez sur ma page.&nbsp;»</b></div>''' + tracker(0))
js += head_js("g1", a) + pop(".tr04", a + .3, E, 20) + pop("#g1rb", a + .5, "back.out(1.8)")
js += pop("#cal", a + .7, E, 50)
js += pop("#g1a", tm(P, "Commencez")) + "".join(f'tl.to("#{c}",{{opacity:1,duration:.25}},{r2(tm(P, "vos jours de repos") + .05 * i)});\n' for i, c in enumerate(rep))
js += pop("#g1b", tm(P, "Ensuite seulement")) + "".join(f'tl.to("#{c}",{{opacity:1,duration:.25}},{r2(tm(P, "ouvrez vos créneaux") + .04 * i)});\n' for i, c in enumerate(opn))
js += f'tl.to("#cal",{{scale:1.03,duration:.4,yoyo:true,repeat:1,ease:"sine.inOut"}},{tm(P, "Début janvier")});\n'
js += pop("#g1c", tm(P, "Gardez aussi")) + "".join(f'tl.to("#{c}",{{opacity:1,duration:.3}},{r2(tm(P, "un créneau libre") + .15 * i)});\n' for i, c in enumerate(lib))
js += pop("#g1d", tm(P, "Et écrivez")) + pop("#abs", tm(P, "Et écrivez") + .4, "back.out(1.6)")
js += pop("#g1rs", tm(P, "message d'absence") + .4, "back.out(2.2)")

# ---------- 2 : tarifs
P, a = 2, B[2]
body += clip("g2", "cream", a, B[3], head("g2", 2, "Vos <span>tarifs</span>") + '''
  <div class="st22">''' + item("g2a", "✓", "Décidez-les maintenant", "Pas le 5 janvier au téléphone")
    + item("g2b", "📣", "Un changement ? Annoncez-le", "À l'avance, par écrit, avec sa date")
    + item("g2c", "🔒", "Séances déjà réservées", "Elles restent au tarif prévu")
    + item("g2d", "📝", "Relisez chaque prestation", "4 informations écrites") + '''</div>
  ''' + reply("g2r", "« C'est toujours le même tarif ? »") + '''
  <div class="an22 hid" id="ann"><small>📣 Annonce à vos clientes</small>
    <p>« À partir du 1er février, le tarif de la séance change. Les séances déjà réservées restent au tarif prévu. »</p>
    <span class="ok hid" id="annk">✓ Écrit, daté, envoyé à l'avance</span></div>
  <div class="fi22 hid" id="fi"><div class="hd">Séance de sophrologie<small>Votre fiche de prestation · Illustration</small></div>
    <div class="rw"><i>⏱</i><u>Durée</u><b class="hid" id="f1">1 heure</b></div>
    <div class="rw"><i>☰</i><u>Déroulé</u><b class="hid" id="f2">Accueil, échange, pratique guidée</b></div>
    <div class="rw"><i>📍</i><u>Lieu</u><b class="hid" id="f3">Cabinet ou visio</b></div>
    <div class="rw"><i>€</i><u>Tarif</u><b class="hid" id="f4">Affiché, sans surprise</b></div></div>''' + tracker(1))
js += head_js("g2", a) + pop("#g2rb", a + .5, "back.out(1.8)")
js += pop("#g2a", tm(P, "Décidez-les"))
js += pop("#g2b", tm(P, "Si un tarif")) + pop("#ann", tm(P, "Si un tarif") + .3, E, 50) + pop("#annk", tm(P, "avec sa date"), "back.out(2)")
js += pop("#g2c", tm(P, "Les séances déjà"))
js += f'tl.to("#ann",{{opacity:0,y:-30,duration:.35}},{r2(tm(P, "Puis relisez") - .1)});\n'
js += pop("#g2d", tm(P, "Puis relisez")) + pop("#fi", tm(P, "Puis relisez") + .2, E, 50)
js += pop("#f1", tm(P, "sa durée"), "back.out(2)") + pop("#f2", tm(P, "son déroulé"), "back.out(2)")
js += pop("#f3", tm(P, "le lieu"), "back.out(2)") + pop("#f4", tm(P, "et son tarif"), "back.out(2)")
js += pop("#g2rs", tm(P, "Quatre informations") + .3, "back.out(2.2)")

# ---------- 3 : CTA oral + offre
P, a = 3, B[3]
body += clip("cta", "navy", a, B[4], '''
  <div class="ctaC" style="top:110px"><div class="k hid" id="ck">CES CONSEILS VOUS AIDENT&nbsp;?</div>
    <div class="b hid" id="cb2">2 vidéos par semaine<br/><span>pour les thérapeutes du bien-être</span></div>
    <div class="ytb hid" id="cy"><i></i>Abonnez-vous</div></div>
  <div class="gift hid" id="cg" style="top:680px"><div>🎁 Jusqu'au 31 décembre&nbsp;: 1 an de GuidPilot pour 99&nbsp;€, payé une fois</div></div>
  <div class="dsc hid" id="cd" style="top:840px">↓ <span><b>Le lien</b> est en 1re ligne de la description</span></div>''')
js += pop("#ck", a + .1, E) + pop("#cb2", a + .4, E, 40) + pop("#cy", tm(P, "abonnez-vous"), "back.out(2)")
js += f'tl.to("#cy",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(tm(P, "abonnez-vous") + .8)});\n'
js += pop("#cg", tm(P, "Et jusqu'au") - .1, "back.out(1.8)") + pop("#cd", tm(P, "Le lien"))

# ---------- 4 : factures
P, a = 4, B[4]
body += clip("g3", "blue", a, B[5], head("g3", 3, "Vos <span>factures</span>") + '''
  <div class="ck22"><div class="hid" id="k1"><i id="k1i"></i><span>Chaque paiement de l'année noté<small>Au même endroit</small></span></div>
    <div class="hid" id="k2"><i id="k2i"></i><span>Paiements en attente : 1 relance<small>Une seule fois, un message court</small></span></div>
    <div class="hid" id="k3"><i id="k3i"></i><span>Factures de l'année rangées<small>Prêtes pour votre comptable</small></span></div></div>
  <div class="fd22 hid" id="fd"><div class="hd">📁 Factures 2026<small>Illustration</small></div>
    <div class="ls"><div>Séance · 14 déc.<b>Payée</b></div><div>Séance · 17 déc.<b class="w hid" id="fdw">Relancée</b></div><div>Séance · 21 déc.<b>Payée</b></div></div></div>
  <div class="nb22 hid" id="nb"><div class="row"><div>N° 0147<small>décembre</small></div><s>→</s><div>N° 0148<small>décembre</small></div><s>→</s><div class="j">N° 0149<small>janvier</small></div></div>
    <div class="lb">Une suite, sans trou ni doublon</div><div class="cm22 hid" id="nbt">En cas de doute&nbsp;: votre comptable</div></div>''' + tracker(2))
js += head_js("g3", a) + pop("#fd", a + .5, E, 50)
for k, ph in ((1, "Un :"), (2, "Deux :"), (3, "Trois :")):
    js += pop(f"#k{k}", tm(P, ph), "back.out(1.6)", 40)
    js += f'tl.to("#k{k}i",{{background:"#16A34A",borderColor:"#16A34A",duration:.3}},{r2(tm(P, ph) + 1.4)});\n'
    js += f'tl.set("#k{k}i",{{innerHTML:"✓"}},{r2(tm(P, ph) + 1.4)});\n'
js += pop("#fdw", tm(P, "relancés"), "back.out(2)")
js += f'tl.to("#fd",{{scale:1.03,duration:.35,yoyo:true,repeat:1}},{tm(P, "vos factures de l")});\n'
js += pop("#nb", tm(P, "Et en janvier"), E, 40) + pop("#nbt", tm(P, "En cas de doute"), "back.out(2)")

# ---------- 5 : le cadeau que vous vous faites
P, a = 5, B[5]
body += clip("gf", "cream", a, B[6], '''
  <div class="gt22"><div class="k hid" id="gfk">🎁 Avant le 31 décembre</div>
    <div class="t hid" id="gft">Le cadeau<br/>que <span>vous vous faites</span></div></div>
  <div class="ev22 hid" id="ev"><div class="bd"></div>
    <div class="dt"><div class="dd"><small>DÉC.</small><b>28</b></div><div class="tt"><b>Rendez-vous avec mon cabinet</b><small>Lundi · 10:00 – 11:00</small></div></div>
    <div class="it hid" id="e1"><i>✓</i>Agenda de janvier</div>
    <div class="it hid" id="e2"><i>✓</i>Tarifs et prestations</div>
    <div class="it hid" id="e3"><i>✓</i>Factures de l'année</div><div class="ft"></div></div>
  <div class="sm22"><div class="hid" id="s1">📵 Téléphone en silencieux</div><div class="hid" id="s2">☕ Un café</div><div class="hid" id="s3">✓ Cette liste</div></div>
  <span class="il04" style="left:960px;top:700px">Exemple</span>''')
js += pop("#gfk", a + .05, "back.out(2)") + pop("#gft", a + .25, E, 40)
js += pop("#ev", tm(P, "Notez-le"), E, 60)
js += pop("#e1", tm(P, "une heure"), "back.out(1.8)") + pop("#e2", tm(P, "le vingt-huit"), "back.out(1.8)") + pop("#e3", tm(P, "avec votre cabinet"), "back.out(1.8)")
js += pop("#s1", tm(P, "Téléphone"), "back.out(1.8)") + pop("#s2", tm(P, "un café"), "back.out(1.8)") + pop("#s3", tm(P, "et cette liste"), "back.out(1.8)")

# ---------- 6 : dans GuidPilot
P, a = 6, B[6]
# finance.png 1270x240 -> 800 px de large (ratio 0.63) ; carte « À encaisser » ~ x 342-617, y 96-186
fr = 800 / 1270
body += clip("gp", "light", a, B[7], f'''
  <div class="hdr" style="top:100px"><div class="chap hid" id="gpk"><b>✓</b>Dans GuidPilot</div>
    <div class="h hid" id="gph" style="color:#0F172A">Les 3 réglages, <span>au même endroit</span></div></div>
  <div class="gl22"><div class="hid" id="l1"><i>1</i><span><b>Vos disponibilités</b><small>Jours et horaires de séance</small></span></div>
    <div class="hid" id="l2"><i>2</i><span><b>Vos prestations, sur votre page</b><small>Durée, déroulé, format, tarif</small></span></div>
    <div class="hid" id="l3"><i>3</i><span><b>Factures numérotées à la suite</b><small>Et rangées au même endroit</small></span></div>
    <div class="hid" id="l4"><i>€</i><span><b>Ce qui reste à encaisser</b><small>Rappel de paiement en un clic</small></span></div></div>
  <div class="dp22 hid" id="dp"><div class="hd">Disponibilités<small>Illustration</small></div>
    <div class="rw">Lundi<b>9:00 – 18:00</b></div><div class="rw">Mardi<b>9:00 – 18:00</b></div>
    <div class="rw">Mercredi<b class="x">Repos</b></div><div class="rw">Jeudi<b>13:00 – 20:00</b></div></div>
  <div class="fc22 hid" id="fc"><img src="assets/finance.png" alt="" /><span class="dm">Compte de démonstration</span>
    <div class="ring22 hid" id="rg" style="left:{r2(336 * fr)}px;top:{r2(90 * fr)}px;width:{r2(290 * fr)}px;height:{r2(104 * fr)}px"></div></div>
  <div class="rp22 hid" id="rp">🔔 Envoyer un rappel de paiement</div>''')
js += pop("#gpk", a + .05) + pop("#gph", a + .25, E, 40)
js += pop("#l1", tm(P, "Vos jours"), "back.out(1.6)", 40) + pop("#dp", tm(P, "Vos jours") + .2, E, 50)
js += pop("#l2", tm(P, "Chaque prestation"), "back.out(1.6)", 40)
js += pop("#l3", tm(P, "Les factures"), "back.out(1.6)", 40)
js += pop("#l4", tm(P, "Et le tableau"), "back.out(1.6)", 40) + pop("#fc", tm(P, "Et le tableau") + .1, E, 50)
js += f'tl.fromTo("#rg",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{r2(tm(P, "ce qui reste") + .1)});\n'
js += pop("#rp", tm(P, "avec un rappel"), "back.out(2)")

# ---------- 7 : récap
P, a = 7, B[7]
rc = [("Un agenda ouvert<br/><span>vos repos bloqués d'abord</span>", "un agenda", ""),
      ("Des tarifs décidés<br/><span>et écrits sur chaque prestation</span>", "Des tarifs", ""),
      ("Des factures vérifiées<br/><span>avant le 1er janvier</span>", "Et des factures", " g")]
rcs = "".join(f'<div class="rcard{c} hid" id="rc{i}"><b>{i + 1}</b><div>{t}</div></div>' for i, (t, _, c) in enumerate(rc))
body += clip("r", "cream", a, B[8], f'''
  <div class="hdr" style="top:130px"><div class="chap hid" id="rk"><b>✓</b>En résumé · Votre cabinet prêt pour janvier</div></div>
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
d = ATELIER / "build" / "yt-janvier-therapeutes"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png", "finance.png"): shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(WAV, d / "assets" / "voix.wav")
(d / "index.html").write_text(html)
print("ok", d, DUR, "CTA", r2(ST[3]), f"({ST[3] / total:.0%})", "fin", tz)
