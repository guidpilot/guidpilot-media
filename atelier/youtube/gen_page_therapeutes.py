"""Vidéo YouTube 1920x1080 : « Créer sa page de thérapeute et son lien de réservation »
(PRÉSENTATION + offre de Noël · public thérapeutes, mardi 15/12/2026 ; variante de gen_page_guidance.py, texte réécrit — programme du 17/11 au 31/12/2026).
Usage : python3 gen_page_therapeutes.py <voix.wav> [DUR]  -> build/yt-page-guidance/
Voix : UN fichier (voix/2026-12-15_yt-page-therapeutes.mp3), 10 paragraphes séparés par <break time="1.1s" />
(texte : page_guidance_paras.py) ; découpage sur les 9 plus longs silences + tm() (repris de gen_carte_cadeau_therapeutes.py).
Structure NOUVELLE « la page qui se construit sous vos yeux » : accroche = message privé « c'est combien un tirage, et comment
je réserve ? » lisible dès l'image 0 -> 3 questions qui suivent -> pourquoi une page (4 questions cochées + flux) -> étape 1
présentation (fenêtre « Votre page » illustrée qui se remplit à droite, suivi 3 pastilles en bas) -> CTA oral + offre ~30 %
-> étape 2 prestations (une par format : visio, écrite, vocale) -> paiement (Stripe, PayPal, virement, acompte, conditions,
disponibilités — faits vérifiés en base le 11/12 : services.format ecrite/vocale/visio/cabinet, deposit_*, cancellation_policy_*,
practitioner_payment_settings stripe/paypal/bank) -> étape 3 partager le lien -> côté cliente (parcours 5 temps + capture avis.png)
-> récap -> offre de Noël -> fin. Aucune personne (pas de page*.png : photo), aucun superlatif, jamais 49 ni 69 €.
"""
import pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from page_therapeutes_paras import PARAS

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
/* en-tête d'étape */
.dh11{position:absolute;left:110px;top:110px;width:860px}
.dh11 .k{display:inline-flex;align-items:center;gap:16px;font-weight:800;font-size:30px;letter-spacing:.12em;text-transform:uppercase}
.dh11 .k b{display:inline-flex;width:62px;height:62px;border-radius:50%;align-items:center;justify-content:center;font-size:34px;letter-spacing:0}
.dh11 .t{font-weight:800;font-size:80px;line-height:1.04;letter-spacing:-.035em;margin-top:20px}
.light .dh11 .k,.cream .dh11 .k{color:#2563EB}.light .dh11 .k b,.cream .dh11 .k b{background:#0F172A;color:#E9C46A}
.light .dh11 .t,.cream .dh11 .t{color:#0F172A}.light .dh11 .t span,.cream .dh11 .t span{color:#2563EB}
.blue .dh11 .k,.navy .dh11 .k{color:#BFDBFE}.blue .dh11 .k b,.navy .dh11 .k b{background:#fff;color:#1D4ED8}
.blue .dh11 .t,.navy .dh11 .t{color:#fff}.blue .dh11 .t span,.navy .dh11 .t span{color:#FDE68A}
/* liste compacte à gauche */
.ls11{position:absolute;left:110px;top:400px;width:840px;display:flex;flex-direction:column;gap:18px}
.ls11 .o{display:flex;align-items:center;gap:24px;padding:18px 28px;border-radius:24px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 12px 30px rgba(15,23,42,.06)}
.ls11 .o i{font-style:normal;flex:none;display:flex;width:64px;height:64px;border-radius:18px;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:34px;font-weight:800}
.ls11 .o b{display:block;font-weight:800;font-size:36px;color:#0F172A;line-height:1.12}
.ls11 .o small{display:block;font-weight:700;font-size:26px;color:#64748B;margin-top:4px}
.ls11 .o.g{background:#FFFBEF;border-color:#E9C46A}.ls11 .o.g i{background:#0F172A;color:#E9C46A}
.ls11 .o .k11{margin-left:auto;font-style:normal;width:48px;height:48px;border-radius:50%;background:#16A34A;color:#fff;font-size:28px}
/* fenêtre « Votre page » illustrée */
.bw11{position:absolute;left:1010px;top:140px;width:800px;height:780px;border-radius:28px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 30px 80px rgba(15,23,42,.18);overflow:hidden}
.bw11 .bar{display:flex;align-items:center;gap:10px;padding:16px 24px;background:#F1F5F9;border-bottom:2px solid #E2E8F0}
.bw11 .bar i{width:14px;height:14px;border-radius:50%;background:#CBD5E1}
.bw11 .bar span{margin-left:16px;flex:1;padding:6px 18px;border-radius:999px;background:#fff;font-weight:700;font-size:22px;color:#64748B}
.bw11 .in{padding:26px 34px}
.bw11 .hd{display:flex;align-items:center;gap:26px}
.bw11 .av{flex:none;width:104px;height:104px;border-radius:50%;background:#0F172A;color:#E9C46A;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:40px}
.bw11 .nm{font-weight:800;font-size:40px;color:#0F172A;line-height:1.1}
.bw11 .sp{font-weight:700;font-size:26px;color:#2563EB;margin-top:6px}
.bw11 .bio{margin-top:20px;padding:18px 24px;border-radius:18px;background:#F6F8FC;font-style:italic;font-weight:700;font-size:26px;line-height:1.35;color:#334155}
.bw11 .soc{display:flex;gap:14px;margin-top:16px}
.bw11 .soc div{padding:8px 20px;border-radius:999px;background:#EFF6FF;color:#1D4ED8;font-weight:800;font-size:22px}
.bw11 .sv{margin-top:22px;display:flex;flex-direction:column;gap:12px}
.bw11 .sv .r{display:flex;align-items:center;gap:18px;padding:14px 20px;border-radius:18px;border:2px solid #E2E8F0}
.bw11 .sv .r i{font-style:normal;flex:none;width:52px;height:52px;border-radius:14px;background:#0F172A;color:#E9C46A;display:flex;align-items:center;justify-content:center;font-size:26px}
.bw11 .sv .r b{display:block;font-weight:800;font-size:27px;color:#0F172A}
.bw11 .sv .r small{display:block;font-weight:700;font-size:21px;color:#64748B;margin-top:2px}
.bw11 .sv .r em{margin-left:auto;font-style:normal;padding:6px 16px;border-radius:999px;background:#EFF6FF;color:#2563EB;font-weight:800;font-size:20px;white-space:nowrap}
.bw11 .ph{height:64px;border-radius:18px;background:repeating-linear-gradient(90deg,#F1F5F9 0 18px,#F8FAFC 18px 36px);border:2px dashed #E2E8F0;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:22px;color:#94A3B8}
.bw11 .bk{margin-top:18px;display:flex;align-items:center;gap:14px}
.bw11 .bk .b{padding:14px 30px;border-radius:16px;background:#2563EB;color:#fff;font-weight:800;font-size:26px}
.bw11 .bk .p{padding:8px 16px;border-radius:999px;background:#DCFCE7;color:#15803D;font-weight:800;font-size:20px}
.il11{position:absolute;padding:6px 18px;border-radius:999px;background:#fff;border:2px solid #E2E8F0;color:#64748B;font-weight:700;font-size:22px}
/* suivi 3 étapes */
.tr11{position:absolute;left:110px;width:840px;top:952px;display:flex;gap:16px}
.tr11 div{flex:1;display:flex;align-items:center;gap:12px;padding:14px 20px;border-radius:999px;font-weight:800;font-size:25px;white-space:nowrap}
.tr11 div i{font-style:normal;flex:none;display:flex;width:40px;height:40px;border-radius:50%;align-items:center;justify-content:center;font-size:22px}
.light .tr11 div,.cream .tr11 div{background:#fff;border:2px solid #E2E8F0;color:#94A3B8}.light .tr11 div i,.cream .tr11 div i{background:#E2E8F0;color:#64748B}
.light .tr11 div.on,.cream .tr11 div.on{border-color:#2563EB;color:#0F172A}.light .tr11 div.on i,.cream .tr11 div.on i{background:#2563EB;color:#fff}
.light .tr11 div.ok,.cream .tr11 div.ok{color:#15803D}.light .tr11 div.ok i,.cream .tr11 div.ok i{background:#DCFCE7;color:#15803D}
.blue .tr11 div{background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);color:#BFDBFE}.blue .tr11 div i{background:rgba(255,255,255,.2);color:#fff}
.blue .tr11 div.on{background:#fff;color:#1D4ED8}.blue .tr11 div.on i{background:#1D4ED8;color:#fff}
.blue .tr11 div.ok{color:#fff}.blue .tr11 div.ok i{background:#16A34A;color:#fff}
/* accroche */
.hk11{position:absolute;left:0;right:0;top:100px;text-align:center}
.hk11 .tg{display:inline-block;padding:12px 32px;border-radius:999px;background:#1E293B;border:2px solid #475569;color:#E2E8F0;font-weight:800;font-size:32px}
.dm11{position:absolute;left:230px;right:230px;top:210px;border-radius:44px 44px 44px 10px;background:#fff;padding:38px 56px;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.dm11 small{display:flex;align-items:center;gap:14px;font-weight:700;font-size:28px;color:#64748B}
.dm11 small i{font-style:normal;display:inline-flex;width:40px;height:40px;border-radius:50%;background:#EFF6FF;color:#2563EB;align-items:center;justify-content:center;font-size:22px}
.dm11 b{display:block;font-weight:800;font-size:70px;line-height:1.1;letter-spacing:-.03em;color:#0F172A;margin-top:14px}
.dm11 b span{color:#2563EB}
.fq11{position:absolute;left:0;right:0;top:650px;display:flex;justify-content:center;gap:26px}
.fq11 div{padding:22px 36px;border-radius:28px 28px 28px 8px;background:#1E293B;border:2px solid #475569;color:#E2E8F0;font-weight:800;font-size:38px}
.fq11 .w{background:transparent;border:2px dashed #64748B;color:#94A3B8;border-radius:999px;font-size:32px}
.go11{position:absolute;left:0;right:0;top:650px;display:flex;justify-content:center;gap:26px}
.go11 div{display:flex;align-items:center;gap:16px;padding:22px 38px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:40px}
.go11 div i{font-style:normal;display:flex;width:54px;height:54px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:28px}
/* flux à droite */
.fl11{position:absolute;left:1060px;width:750px;top:400px;display:flex;flex-direction:column;gap:22px}
.fl11 div{display:flex;align-items:center;gap:26px;padding:26px 32px;border-radius:26px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 14px 36px rgba(15,23,42,.07)}
.fl11 div i{font-style:normal;flex:none;display:flex;width:70px;height:70px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:34px;font-weight:800}
.fl11 div b{display:block;font-weight:800;font-size:40px;color:#0F172A;line-height:1.1}
.fl11 div small{display:block;font-weight:700;font-size:26px;color:#64748B;margin-top:4px}
.fl11 div.g{background:#FFFBEF;border-color:#E9C46A}
/* paiement : réglages + disponibilités */
.pm11{position:absolute;left:110px;top:360px;width:840px;border-radius:30px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.1);overflow:hidden}
.pm11 .hd{display:flex;justify-content:space-between;align-items:center;padding:22px 32px;background:#F1F5F9;font-weight:800;font-size:32px;color:#0F172A}
.pm11 .hd small{font-weight:700;font-size:22px;color:#64748B}
.pm11 .rw{display:flex;align-items:center;justify-content:space-between;padding:20px 32px;border-top:2px solid #E2E8F0;font-weight:700;font-size:32px;color:#334155}
.pm11 .rw i{font-style:normal;display:flex;width:50px;height:50px;border-radius:14px;background:#DCFCE7;color:#15803D;align-items:center;justify-content:center;font-size:28px;font-weight:800}
.pm11 .rw b{padding:8px 20px;border-radius:999px;background:#EFF6FF;color:#2563EB;font-size:26px}
.cd11{position:absolute;left:1010px;width:800px;top:360px;padding:26px 32px;border-radius:28px;background:#FFFBEF;border:3px solid #E9C46A}
.cd11 small{display:block;font-weight:800;font-size:24px;letter-spacing:.1em;text-transform:uppercase;color:#B7791F}
.cd11 b{display:block;font-weight:800;font-size:32px;line-height:1.25;color:#0F172A;margin-top:8px}
.av11{position:absolute;left:1010px;width:800px;top:600px;padding:24px 30px;border-radius:28px;background:#fff;border:3px solid #E2E8F0}
.av11 small{display:block;font-weight:800;font-size:24px;letter-spacing:.1em;text-transform:uppercase;color:#64748B;margin-bottom:14px}
.av11 .g{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.av11 .g span{display:flex;align-items:center;justify-content:center;height:46px;border-radius:12px;background:#F1F5F9;color:#94A3B8;font-weight:800;font-size:20px}
.av11 .g span.d{background:transparent;color:#0F172A;font-size:22px;height:30px}
.av11 .g span.on{background:#2563EB;color:#fff}
/* étape 3 : lien */
.lk11{position:absolute;left:110px;top:380px;width:840px;border-radius:30px;background:#fff;padding:30px 34px;box-shadow:0 26px 70px rgba(0,0,0,.25)}
.lk11 small{display:block;font-weight:800;font-size:24px;letter-spacing:.1em;text-transform:uppercase;color:#64748B}
.lk11 .u{display:flex;align-items:center;gap:18px;margin-top:14px}
.lk11 .u span{flex:1;padding:16px 22px;border-radius:16px;background:#F1F5F9;font-weight:800;font-size:30px;color:#0F172A}
.lk11 .u b{padding:16px 26px;border-radius:16px;background:#2563EB;color:#fff;font-weight:800;font-size:28px;white-space:nowrap}
.ds11{position:absolute;left:1010px;width:800px;top:380px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.ds11 div{display:flex;align-items:center;gap:18px;padding:26px 26px;border-radius:26px;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35);color:#fff;font-weight:800;font-size:32px;line-height:1.15}
.ds11 div i{font-style:normal;flex:none;display:flex;width:60px;height:60px;border-radius:16px;background:#fff;color:#1D4ED8;align-items:center;justify-content:center;font-size:30px}
.ch11{position:absolute;left:110px;top:600px;width:840px;display:flex;flex-direction:column;gap:18px}
.ch11 .in{align-self:flex-start;padding:18px 28px;border-radius:26px 26px 26px 8px;background:rgba(255,255,255,.16);color:#fff;font-weight:700;font-size:30px}
.ch11 .out{align-self:flex-end;max-width:720px;padding:20px 30px;border-radius:26px 26px 8px 26px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:32px;line-height:1.25}
.ms11{position:absolute;left:1010px;width:800px;top:790px;padding:22px 28px;border-radius:24px;background:#fff;color:#1D4ED8;font-weight:800;font-size:32px;text-align:center}
/* côté cliente */
.pt11{position:absolute;left:110px;right:110px;top:300px;display:flex;gap:16px}
.pt11 div{flex:1;padding:22px 20px;border-radius:24px;background:#fff;border:3px solid #E2E8F0;text-align:center;box-shadow:0 12px 30px rgba(15,23,42,.06)}
.pt11 div i{font-style:normal;display:flex;margin:0 auto;width:62px;height:62px;border-radius:50%;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:30px;font-weight:800}
.pt11 div b{display:block;font-weight:800;font-size:28px;line-height:1.2;color:#0F172A;margin-top:12px}
.pt11 div.on{border-color:#2563EB}
.es11{position:absolute;left:110px;top:540px;width:760px;border-radius:30px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.1);overflow:hidden}
.es11 .hd{display:flex;justify-content:space-between;align-items:center;padding:20px 30px;background:#EFF6FF;font-weight:800;font-size:30px;color:#1D4ED8}
.es11 .hd small{font-weight:700;font-size:20px;color:#64748B}
.es11 .rw{display:flex;align-items:center;gap:20px;padding:20px 30px;border-top:2px solid #E2E8F0;font-weight:700;font-size:28px;color:#334155}
.es11 .rw i{font-style:normal;flex:none;display:flex;width:52px;height:52px;border-radius:14px;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:26px}
.es11 .rw em{margin-left:auto;font-style:normal;padding:6px 16px;border-radius:999px;background:#DCFCE7;color:#15803D;font-weight:800;font-size:22px}
.cap11{position:absolute;left:940px;width:870px;top:560px;border-radius:24px;background:#fff;border:2px solid #E2E8F0;box-shadow:0 26px 70px rgba(15,23,42,.12);overflow:hidden}
.cap11 img{display:block;width:100%}
.cap11 .dm{position:absolute;right:14px;bottom:10px;font-size:18px;font-weight:600;color:#64748B;background:#fff;border:2px solid #E2E8F0;border-radius:999px;padding:3px 14px}
.cpt11{position:absolute;left:940px;width:870px;top:870px;font-weight:800;font-size:30px;color:#0F172A;text-align:center}
.cpt11 span{color:#2563EB}
"""

body, js = "", ""


def clip(id_, cls, a, b, inner, logo=None):
    lg = logo if logo is not None else (LOGOW if cls in ("navy", "blue") else LOGO)
    return f'''
<div id="{id_}" class="clip {cls}" data-start="{r2(a)}" data-duration="{r2(b - a)}" data-track-index="1">
  {lg}
{inner}
</div>'''


TRK = ["Présentation", "Prestations", "Votre lien"]


def tracker(cur):
    h = "".join(f'<div class="{"ok" if k < cur else ("on" if k == cur else "")}"><i>{"✓" if k < cur else k + 1}</i>{t}</div>'
                for k, t in enumerate(TRK))
    return f'<div class="tr11">{h}</div>'


SERV = [("①", "Première séance", "1 h 15 · au cabinet"),
        ("↻", "Séance de suivi", "1 h · au cabinet"),
        ("🎥", "Séance à distance", "1 h · lien Google Meet")]


def page(p, head=True, hid_head=False, serv="ph", hid_serv=False, book=False, hid_book=False):
    """Fenêtre « Votre page » illustrée. p = préfixe d'identifiants."""
    h = lambda on: " hid" if on else ""
    hd = f'''<div class="hd"><div class="av{h(hid_head)}" id="{p}av">VN</div><div><div class="nm{h(hid_head)}" id="{p}nm">Votre nom</div>
      <div class="sp{h(hid_head)}" id="{p}sp">Sophrologue · au cabinet et à distance</div></div></div>
      <div class="bio{h(hid_head)}" id="{p}bio">« Sophrologue, je vous reçois au cabinet ou à distance. »</div>
      <div class="soc{h(hid_head)}" id="{p}soc"><div>Instagram</div><div>TikTok</div></div>'''
    if serv == "ph":
        sv = '<div class="sv"><div class="ph">Vos prestations</div><div class="ph">…</div></div>'
    else:
        sv = '<div class="sv">' + "".join(
            f'<div class="r{h(hid_serv)}" id="{p}s{k}"><i>{ic}</i><span><b>{t}</b><small>{d}</small></span><em>Votre tarif</em></div>'
            for k, (ic, t, d) in enumerate(SERV)) + '</div>'
    bk = (f'<div class="bk{h(hid_book)}" id="{p}bk"><div class="b">Réserver</div><div class="p">Paiement en ligne</div>'
          f'<div class="p" style="background:#EFF6FF;color:#1D4ED8">Créneaux disponibles</div></div>') if book else ""
    return f'''<div class="bw11" id="{p}w"><div class="bar"><i></i><i></i><i></i><span>Votre page · réservation en ligne</span></div>
    <div class="in">{hd}{sv}{bk}</div></div><span class="il11" style="left:1030px;top:935px">Illustration</span>'''


# ---------- 0 : accroche (message lisible dès l'image 0)
P = 0
t_dv = tm(P, "Dans cette vidéo")
body += clip("a", "navy", 0, B[1], '''
  <div class="hk11"><div class="tg">Sophrologue · Reiki · Hypnose · Réflexologie</div></div>
  <div class="dm11" id="am"><small><i>✉</i>Message · 13:05</small>
    <b>« Bonjour, vous avez <span>de la place</span> cette semaine&nbsp;? Et c'est <span>combien</span>, la séance&nbsp;? »</b></div>
  <div class="fq11" id="aq"><div class="hid" id="aq1">Le créneau&nbsp;?</div><div class="hid" id="aq2">Le paiement&nbsp;?</div>
    <div class="hid" id="aq3">L'adresse du cabinet&nbsp;?</div></div>
  <div class="go11"><div class="hid" id="ag1"><i>3</i>étapes pour votre page</div><div class="hid" id="ag2"><i>👁</i>Ce que voit votre cliente</div></div>''')
js += f'tl.from("#am",{{scale:.97,duration:.6,ease:"{E}"}},0.05);\n'
js += f'tl.to("#am",{{scale:1.03,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{tm(P, "Vous recevez")});\n'
js += pop("#aq1", tm(P, "le créneau"), "back.out(1.8)") + pop("#aq2", tm(P, "le paiement"), "back.out(1.8)") + pop("#aq3", tm(P, "l'adresse du cabinet"), "back.out(1.8)")
js += f'tl.to("#aq",{{opacity:0,y:-30,duration:.4}},{r2(t_dv)});\n'
js += f'tl.to("#am",{{y:-40,scale:.9,duration:.5,ease:"{E}"}},{r2(t_dv)});\n'
js += pop("#ag1", tm(P, "en trois étapes"), "back.out(1.8)") + pop("#ag2", tm(P, "Et vous verrez"), "back.out(1.8)")

# ---------- 1 : pourquoi une page
P, a = 1, B[1]
qs = [("?", "Qui êtes-vous&nbsp;?", "qui vous êtes"), ("✦", "Que proposez-vous&nbsp;?", "ce que vous proposez"),
      ("€", "Combien&nbsp;?", "combien cela"), ("📅", "Quand êtes-vous disponible&nbsp;?", "et quand")]
body += clip("w", "cream", a, B[2], '''<div class="dh11"><div class="k hid" id="wk"><b>✓</b>Pourquoi une page</div>
  <div class="t hid" id="wt">Elle répond <span>avant</span><br/>qu'on vous écrive</div></div>
  <div class="ls11">''' + "".join(f'<div class="o hid" id="wq{k}"><i>{ic}</i><b>{t}</b><i class="k11 hid" id="wc{k}">✓</i></div>' for k, (ic, t, _) in enumerate(qs)) + '''</div>
  <div class="fl11"><div class="hid" id="wf1"><i>1</i><span><b>Elle choisit</b><small>La prestation et le créneau</small></span></div>
    <div class="hid" id="wf2"><i>2</i><span><b>Elle règle</b><small>En ligne, au moment de réserver</small></span></div>
    <div class="g hid" id="wf3"><i>📅</i><span><b>Le rendez-vous arrive</b><small>Dans votre agenda</small></span></div></div>''')
js += f'tl.fromTo("#wk",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n' + pop("#wt", a + .2, E, 40)
for k, (_, _, ph) in enumerate(qs):
    js += pop(f"#wq{k}", tm(P, ph) - .1, "back.out(1.6)", 30) + pop(f"#wc{k}", tm(P, ph) + .35, "back.out(2.5)", 0)
js += pop("#wf1", tm(P, "Votre cliente choisit"), "back.out(1.6)", 40) + pop("#wf2", tm(P, "règle,"), "back.out(1.6)", 40)
js += pop("#wf3", tm(P, "et le rendez-vous"), "back.out(1.6)", 40)

# ---------- 2 : étape 1 présentation
P, a = 2, B[2]
fs = [("👤", "Votre nom et votre spécialité", "Sophrologue, Reiki, hypnose…", "votre nom"),
      ("◐", "Une photo ou un logo", "Celui de votre activité", "une photo"),
      ("✎", "3 ou 4 lignes", "Qui vous recevez", "et trois ou quatre"),
      ("🔗", "Instagram et TikTok", "Vos liens sur la page", "Ajoutez vos liens")]
body += clip("s1", "light", a, B[3], '''<div class="dh11"><div class="k hid" id="s1k"><b>1</b>Étape 1 sur 3</div>
  <div class="t hid" id="s1t">Votre <span>présentation</span></div></div>
  <div class="ls11" style="top:330px">''' + "".join(f'<div class="o hid" id="s1o{k}"><i>{ic}</i><div><b>{t}</b><small>{d}</small></div></div>' for k, (ic, t, d, _) in enumerate(fs)) + '''</div>
  ''' + page("p1", hid_head=True) + tracker(0))
js += f'tl.fromTo("#s1k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n' + pop("#s1t", a + .2, E, 40)
js += pop(".tr11", a + .3, E, 20) + f'tl.fromTo("#p1w",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.7,ease:"{E}"}},{r2(a + .35)});\n'
js += pop("#s1o0", tm(P, "votre nom")) + pop("#p1nm", tm(P, "votre nom") + .2, "back.out(2)") + pop("#p1sp", tm(P, "votre spécialité"), "back.out(2)")
js += pop("#s1o1", tm(P, "une photo")) + f'tl.fromTo("#p1av",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{r2(tm(P, "une photo") + .2)});\n'
js += pop("#s1o2", tm(P, "et trois ou quatre"))
js += pop("#s1o3", tm(P, "Ajoutez vos liens")) + pop("#p1soc", tm(P, "Instagram et TikTok"), "back.out(2)")
js += pop("#p1bio", tm(P, "Sophrologue, je"), "back.out(1.6)")
js += f'tl.to("#p1bio",{{backgroundColor:"#FFFBEF",duration:.4}},{r2(tm(P, "Sophrologue, je") + .6)});\n'

# ---------- 3 : CTA oral + offre (~30 %)
P, a = 3, B[3]
body += clip("cta", "navy", a, B[4], '''
  <div class="ctaC" style="top:110px"><div class="k hid" id="ck">CETTE VIDÉO VOUS AIDE&nbsp;?</div>
    <div class="b hid" id="cb2">2 vidéos par semaine<br/><span>pour les thérapeutes du bien-être</span></div>
    <div class="ytb hid" id="cy"><i></i>Abonnez-vous</div></div>
  <div class="gift hid" id="cg" style="top:680px"><div>🎁 Jusqu'au 31 décembre&nbsp;: 1 an de GuidPilot pour 99&nbsp;€, payé une fois</div></div>
  <div class="dsc hid" id="cd" style="top:840px">↓ <span><b>Le lien</b> est en 1re ligne de la description</span></div>''')
js += pop("#ck", a + .1, E) + pop("#cb2", a + .4, E, 40) + pop("#cy", tm(P, "abonnez-vous"), "back.out(2)")
js += f'tl.to("#cy",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(tm(P, "abonnez-vous") + .8)});\n'
js += pop("#cg", tm(P, "Et jusqu'au") - .1, "back.out(1.8)") + pop("#cd", tm(P, "Le lien"))

# ---------- 4 : étape 2 prestations
P, a = 4, B[4]
body += clip("s2", "cream", a, B[5], '''<div class="dh11"><div class="k hid" id="s2k"><b>2</b>Étape 2 sur 3</div>
  <div class="t hid" id="s2t">Vos prestations,<br/><span>une par type de séance</span></div></div>
  <div class="ls11" style="top:430px">
    <div class="o hid" id="s2a"><i>Aa</i><div><b>Un nom clair</b><small>« Séance de suivi », pas un code</small></div></div>
    <div class="o hid" id="s2b"><i>⏱</i><div><b>La durée et le tarif</b><small>Affichés avant la réservation</small></div></div>
    <div class="o hid" id="s2c"><i>✎</i><div><b>Le déroulé</b><small>Quelques lignes suffisent</small></div></div>
    <div class="o g hid" id="s2d"><i>📦</i><div><b>Cabinet ou distance&nbsp;: le lieu</b><small>Précisé sur chaque prestation</small></div></div></div>
  ''' + page("p2", serv="list", hid_serv=True) + tracker(1))
js += f'tl.fromTo("#s2k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n' + pop("#s2t", a + .2, E, 40)
js += pop("#p2s0", tm(P, "Une première séance"), "back.out(1.8)") + pop("#p2s1", tm(P, "Une séance de suivi"), "back.out(1.8)")
js += pop("#p2s2", tm(P, "Une séance à distance"), "back.out(1.8)")
js += pop("#s2a", tm(P, "un nom clair")) + pop("#s2b", tm(P, "la durée")) + pop("#s2c", tm(P, "quelques lignes"))
js += pop("#s2d", tm(P, "Et précisez"), "back.out(1.8)")
js += f'tl.to(["#p2s1","#p2s2"],{{borderColor:"#E9C46A",backgroundColor:"#FFFBEF",duration:.4}},{r2(tm(P, "au cabinet ou à distance"))});\n'

# ---------- 5 : paiement, conditions, disponibilités
P, a = 5, B[5]
days = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam"]
on = {(0, 1), (1, 0), (1, 2), (3, 1), (3, 2), (4, 0)}
grid = "".join(f'<span class="d">{d}</span>' for d in days) + "".join(
    f'<span id="av{r}{c}">{["10:00", "14:00", "18:00"][r]}</span>' for r in range(3) for c in range(6))
body += clip("pay", "light", a, B[6], '''<div class="dh11" style="width:1700px"><div class="k hid" id="pyk"><b>2</b>Étape 2 · suite</div>
  <div class="t hid" id="pyt">Le paiement, <span>puis vos créneaux</span></div></div>
  <div class="pm11 hid" id="pyp"><div class="hd">Paiement<small>Illustration</small></div>
    <div class="rw">Carte bancaire (Stripe)<i class="hid" id="py1">✓</i></div>
    <div class="rw">PayPal<i class="hid" id="py2">✓</i></div>
    <div class="rw">Virement<i class="hid" id="py3">✓</i></div>
    <div class="rw">Acompte<b class="hid" id="py4">Possible</b></div></div>
  <div class="cd11 hid" id="pyc"><small>Conditions d'annulation</small><b>Écrites une fois, visibles avant la réservation</b></div>
  <div class="av11 hid" id="pya"><small>Vos disponibilités · Illustration</small><div class="g">''' + grid + '''</div></div>''' + tracker(1))
js += f'tl.fromTo("#pyk",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n' + pop("#pyt", a + .2, E, 40)
js += pop("#pyp", a + .5, E, 50) + pop(".tr11", a + .3, E, 20)
js += pop("#py1", tm(P, "Vous connectez"), "back.out(2.5)", 0) + pop("#py2", tm(P, "PayPal"), "back.out(2.5)", 0)
js += pop("#py3", tm(P, "ou le virement"), "back.out(2.5)", 0) + pop("#py4", tm(P, "un acompte"), "back.out(2.5)", 0)
js += pop("#pyc", tm(P, "Écrivez vos conditions"), "back.out(1.6)", 40) + pop("#pya", tm(P, "puis vos disponibilités"), "back.out(1.6)", 40)
t_on = tm(P, "seulement les créneaux")
for k, (r, c) in enumerate(sorted(on)):
    js += f'tl.to("#av{r}{c}",{{backgroundColor:"#2563EB",color:"#fff",duration:.25}},{r2(t_on + k * .18)});\n'

# ---------- 6 : étape 3 partager le lien
P, a = 6, B[6]
body += clip("s3", "blue", a, B[7], '''<div class="dh11" style="width:1700px"><div class="k hid" id="s3k"><b>3</b>Étape 3 sur 3</div>
  <div class="t hid" id="s3t">Partagez <span>votre lien</span></div></div>
  <div class="lk11 hid" id="s3l"><small>Votre page</small><div class="u"><span>🔗 Votre lien de réservation</span><b id="s3cp">⧉ Copier</b></div></div>
  <div class="ch11"><div class="in hid" id="s3i">« C'est combien, et comment je réserve&nbsp;? »</div>
    <div class="out hid" id="s3o">« Tout est sur ma page, vous pouvez réserver directement. »</div></div>
  <div class="ds11"><div class="hid" id="s3d1"><i>◎</i>Bio Instagram</div><div class="hid" id="s3d2"><i>♪</i>Bio TikTok</div>
    <div class="hid" id="s3d3"><i>✉</i>Signature d'e-mail</div><div class="hid" id="s3d4"><i>💬</i>Messages privés</div></div>
  <div class="ms11 hid" id="s3m">Un seul lien, partout</div>''' + tracker(2))
js += f'tl.fromTo("#s3k",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n' + pop("#s3t", a + .2, E, 40)
js += pop(".tr11", a + .3, E, 20) + pop("#s3l", a + .6, E, 40)
js += f'tl.to("#s3cp",{{scale:1.1,duration:.3,yoyo:true,repeat:1}},{r2(tm(P, "partagez votre lien") + .3)});\n'
js += pop("#s3d1", tm(P, "Dans votre bio"), "back.out(1.8)") + pop("#s3d2", tm(P, "et TikTok"), "back.out(1.8)")
js += pop("#s3d3", tm(P, "dans votre signature"), "back.out(1.8)") + pop("#s3d4", tm(P, "et en réponse"), "back.out(1.8)")
js += pop("#s3i", tm(P, "Au lieu de"), "back.out(1.6)") + pop("#s3o", tm(P, "Tout est sur"), "back.out(1.6)")
js += pop("#s3m", tm(P, "Tout est sur") + 1.2, "back.out(2)")

# ---------- 7 : côté cliente
P, a = 7, B[7]
pts = [("1", "Elle ouvre<br/>votre page", "Elle ouvre"), ("2", "Choisit une<br/>séance de suivi", "choisit une séance"),
       ("3", "Règle<br/>en ligne", "règle en ligne"), ("4", "Confirmation<br/>par e-mail", "et reçoit"),
       ("5", "Compte rendu dans<br/>son espace", "Si vous rédigez")]
body += clip("cl", "light", a, B[8], '''
  <div class="hdr" style="top:100px"><div class="chap hid" id="clk"><b>👁</b>Côté cliente</div>
    <div class="h hid" id="clh" style="color:#0F172A">Ce que voit <span>votre cliente</span></div></div>
  <div class="pt11">''' + "".join(f'<div class="hid" id="clp{k}"><i>{n_}</i><b>{t}</b></div>' for k, (n_, t, _) in enumerate(pts)) + '''</div>
  <div class="es11 hid" id="cle"><div class="hd">Mon espace<small>Illustration</small></div>
    <div class="rw"><i>🎥</i>À distance · lien Google Meet<em class="hid" id="cle1">Prêt</em></div>
    <div class="rw"><i>✍</i>Votre compte rendu<em class="hid" id="cle2">Disponible</em></div>
    <div class="rw"><i>🧾</i>Facture<em class="hid" id="cle3">Générée</em></div>
    <div class="rw"><i>★</i>Votre avis sur la séance<em class="hid" id="cle4" style="background:#EFF6FF;color:#1D4ED8">Demandé</em></div></div>
  <div class="cap11 hid" id="clc"><img src="assets/avis.png" alt="" /><span class="dm">Compte de démonstration</span></div>
  <div class="cpt11 hid" id="clt">Les avis s'affichent <span>sur votre page</span></div>''')
js += pop("#clk", a + .05) + pop("#clh", a + .25, E, 40)
for k, (_, _, ph) in enumerate(pts):
    t = tm(P, ph)
    js += pop(f"#clp{k}", t - .1, "back.out(1.8)", 30)
    js += f'tl.to("#clp{k}",{{borderColor:"#2563EB",duration:.3}},{r2(t + .3)});\n'
js += pop("#cle", tm(P, "Pour une séance à distance") - .3, E, 50) + pop("#cle1", tm(P, "le lien Google Meet"), "back.out(2.5)", 0)
js += pop("#cle2", tm(P, "elle le retrouve"), "back.out(2.5)", 0) + pop("#cle3", tm(P, "La facture"), "back.out(2.5)", 0)
js += pop("#cle4", tm(P, "une demande d'avis"), "back.out(2.5)", 0)
js += pop("#clc", tm(P, "Les avis"), E, 50) + pop("#clt", tm(P, "Les avis") + .4, "back.out(1.8)")

# ---------- 8 : récap
P, a = 8, B[8]
rc = [("Une présentation courte<br/><span>qui dit qui vous recevez</span>", "une présentation", ""),
      ("Une prestation par type de séance<br/><span>tarif, durée, lieu</span>", "Une prestation", ""),
      ("Un seul lien<br/><span>partout où l'on vous écrit</span>", "Et un seul lien", " g")]
rcs = "".join(f'<div class="rcard{c} hid" id="rc{i}"><b>{i + 1}</b><div>{t}</div></div>' for i, (t, _, c) in enumerate(rc))
body += clip("r", "cream", a, B[9], f'''
  <div class="hdr" style="top:130px"><div class="chap hid" id="rk"><b>✓</b>En résumé · Votre page de réservation</div></div>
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
d = ATELIER / "build" / "yt-page-therapeutes"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png", "avis.png"): shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(WAV, d / "assets" / "voix.wav")
(d / "index.html").write_text(html)
print("ok", d, DUR, "CTA", r2(ST[3]), f"({ST[3] / total:.0%})", "fin", tz)
