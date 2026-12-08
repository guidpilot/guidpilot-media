"""Vidéo YouTube 1920x1080 : « Carte cadeau sophrologie, Reiki : comment proposer une séance à offrir à Noël »
(CONSEIL + offre de Noël · public thérapeutes, mardi 08/12/2026 — programme du 17/11 au 31/12/2026).
Usage : python3 gen_carte_cadeau_therapeutes.py <voix.wav> [DUR]  -> build/yt-carte-cadeau-therapeutes/
Voix : UN fichier (voix/2026-12-08_yt-carte-cadeau-therapeutes.mp3), 11 paragraphes séparés par <break time="1.1s" />
(texte : carte_cadeau_therapeutes_paras.py) ; découpage sur les 10 plus longs silences + tm() (repris de gen_carte_cadeau_guidance.py).
Structure NOUVELLE « les 4 questions de celle qui offre » : accroche = grande bulle « Vous faites des cartes cadeaux ? »
lisible dès l'image 0 -> 2 issues barrées -> pour chaque question : bulle de question pleine largeur + bandeau « Question x sur 4 »,
réponses à gauche, carte cadeau illustrée (en-tête bleu) qui se remplit à droite, suivi 4 pastilles en bas ; question 3 =
e-mail illustré du 25 décembre ; question 4 = verso « Comment l'utiliser » (où réserver, durée, cabinet ou distance) ->
CTA oral d'abonnement + offre ~30 % -> message prêt à copier -> « la séance, jamais un effet » -> Dans GuidPilot (faits
vérifiés en base le 08/12 : gift_card_settings services/montants/validité/envoi programmé) -> récap -> offre -> fin.
Aucune personne, aucun vocabulaire médical, aucun superlatif, jamais 49 ni 69 €.
"""
import ast, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from carte_cadeau_therapeutes_paras import PARAS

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

EXTRA += """
/* accroche thérapeutes */
.hk08{position:absolute;left:0;right:0;top:90px;text-align:center}
.hk08 .tg{display:inline-block;padding:12px 32px;border-radius:999px;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35);color:#fff;font-weight:800;font-size:32px}
.bb08{position:absolute;left:260px;right:260px;top:200px;border-radius:48px 48px 48px 12px;background:#fff;padding:44px 60px;box-shadow:0 30px 80px rgba(0,0,0,.35);text-align:center}
.bb08 small{display:block;font-weight:700;font-size:28px;color:#64748B}
.bb08 b{display:block;font-weight:800;font-size:100px;line-height:1.05;letter-spacing:-.035em;color:#0F172A;margin-top:12px}
.bb08 b span{color:#2563EB}
/* bulle de question pleine largeur */
.qh08{position:absolute;left:110px;right:110px;top:80px;display:flex;align-items:center;gap:34px}
.qh08 .n{flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;width:190px;height:190px;border-radius:50%;font-weight:800}
.qh08 .n b{font-size:86px;line-height:1}.qh08 .n small{font-size:24px;letter-spacing:.08em;text-transform:uppercase;margin-top:4px}
.qh08 .q{flex:1;border-radius:44px 44px 44px 10px;padding:30px 46px}
.qh08 .q small{display:block;font-weight:800;font-size:26px;letter-spacing:.1em;text-transform:uppercase}
.qh08 .q b{display:block;font-weight:800;font-size:68px;line-height:1.08;letter-spacing:-.03em;margin-top:8px}
.light .qh08 .n,.cream .qh08 .n{background:#0F172A;color:#E9C46A}
.light .qh08 .q,.cream .qh08 .q{background:#fff;border:3px solid #2563EB;box-shadow:0 18px 44px rgba(37,99,235,.14)}
.light .qh08 .q small,.cream .qh08 .q small{color:#2563EB}.light .qh08 .q b,.cream .qh08 .q b{color:#0F172A}
.blue .qh08 .n,.navy .qh08 .n{background:#E9C46A;color:#0F172A}
.blue .qh08 .q,.navy .qh08 .q{background:#fff}
.blue .qh08 .q small,.navy .qh08 .q small{color:#2563EB}.blue .qh08 .q b,.navy .qh08 .q b{color:#0F172A}
.op04.t08{top:370px}
.gc04.c08{top:350px}
.gc04.c08 .hd{background:#2563EB;color:#fff}.gc04.c08 .hd small{background:#fff;color:#2563EB}
.gc04.c08 .nm{color:#1E3A8A}
.stp08{position:absolute;padding:14px 26px;border-radius:16px;border:4px solid #16A34A;color:#15803D;background:#F0FDF4;font-weight:800;font-size:32px;transform:rotate(-6deg)}
/* question 3 : e-mail illustré */
.ml08{position:absolute;left:110px;top:350px;width:900px;border-radius:30px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.3);overflow:hidden}
.ml08 .bar{display:flex;justify-content:space-between;padding:22px 34px;background:#F1F5F9;font-weight:700;font-size:26px;color:#64748B}
.ml08 .sj{padding:26px 34px 6px;font-weight:800;font-size:40px;color:#0F172A}
.ml08 .fr{padding:0 34px;font-weight:700;font-size:27px;color:#64748B}
.ml08 .mn{margin:22px 34px;padding:24px 30px;border-radius:20px;background:#FFFBEF;border:2px solid #E9C46A;font-style:italic;font-weight:700;font-size:34px;color:#334155}
.ml08 .cd{margin:0 34px 30px;padding:16px;border-radius:18px;background:#0F172A;color:#E9C46A;font-weight:800;font-size:34px;letter-spacing:.12em;text-align:center}
.sd04.s08{left:1080px;top:380px}
/* question 4 : verso */
.vr08{position:absolute;left:1110px;top:350px;width:700px;border-radius:34px;background:#fff;border:4px solid #2563EB;box-shadow:0 30px 80px rgba(15,23,42,.18);overflow:hidden}
.vr08 .hd{padding:26px 36px;background:#EFF6FF;font-weight:800;font-size:36px;color:#1D4ED8}
.vr08 .rw{display:flex;align-items:center;gap:22px;padding:24px 36px;border-top:2px solid #E2E8F0;font-size:32px}
.vr08 .rw i{font-style:normal;flex:none;display:flex;width:60px;height:60px;border-radius:16px;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:30px}
.vr08 .rw u{text-decoration:none;font-weight:700;color:#64748B;width:170px;flex:none}
.vr08 .rw b{font-weight:800;color:#0F172A}
.ok08{position:absolute;left:1110px;top:830px;width:700px;padding:22px 30px;border-radius:24px;background:#DCFCE7;border:2px solid #86EFAC;color:#15803D;font-weight:800;font-size:34px;text-align:center}
"""


body, js = "", ""


def clip(id_, cls, a, b, inner, logo=None):
    lg = logo if logo is not None else (LOGOW if cls in ("navy", "blue") else LOGO)
    return f'''
<div id="{id_}" class="clip {cls}" data-start="{r2(a)}" data-duration="{r2(b - a)}" data-track-index="1">
  {lg}
{inner}
</div>'''


def tracker(cur):
    h = "".join(f'<div class="{"ok" if k < cur else ("on" if k == cur else "")}"><i>{"✓" if k < cur else k + 1}</i>{t}</div>'
                for k, t in enumerate(TRK))
    return f'<div class="tr04">{h}</div>'


def card8(id_, nm, rows, extra=""):
    rw = "".join(f'<div class="rw"><u>{lab}</u>{"<b class=hid id=" + id_ + str(k) + ">" + val + "</b>" if val else "<em></em>"}</div>'
                 for k, (lab, val) in enumerate(rows))
    return f'''<div class="gc04 c08" id="{id_}"><div class="hd"><b>🎁 CARTE CADEAU</b><small>Séance</small></div>
    <div class="nm" id="{id_}n">{nm}</div>{rw}{extra}</div>'''


TRK = ["Quoi offrir", "La validité", "La remise", "Elle réserve"]


def qhead(id_, num, q):
    return f'''<div class="qh08"><div class="n hid" id="{id_}n"><b>{num}</b><small>sur 4</small></div>
    <div class="q hid" id="{id_}q"><small>Celle qui offre vous demande</small><b>{q}</b></div></div>'''


def qhead_js(id_, a):
    return (f'tl.fromTo("#{id_}n",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{r2(a + .05)});\n'
            + f'tl.fromTo("#{id_}q",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.6,ease:"{E}"}},{r2(a + .2)});\n')


def scn(i):
    return B[i], (B[i + 1] if i + 1 < n else None)


# ---------- 0 : accroche (bulle lisible dès l'image 0)
P = 0
t_dv = tm(P, "Dans cette vidéo")
body += clip("a", "blue", 0, B[1], '''
  <div class="hk08"><div class="tg">Sophrologue · Praticienne Reiki · Réflexologue</div></div>
  <div class="bb08" id="am"><small>Au cabinet ou par message · décembre</small>
    <b>« Vous faites des <span>cartes cadeaux</span>&nbsp;? »</b></div>
  <div class="bad04" id="ab" style="top:660px"><div class="hid" id="ab1">Un bon bricolé le soir<s id="ab1s"></s></div>
    <div class="hid" id="ab2">Le cadeau part ailleurs<s id="ab2s"></s></div></div>
  <div class="go04" style="top:660px"><div class="hid" id="ag1"><i>4</i>questions de celle qui offre</div><div class="hid" id="ag2"><i>✎</i>1 message prêt à copier</div></div>''')
js += f'tl.from("#am",{{scale:.97,duration:.6,ease:"{E}"}},0.05);\n'
js += f'tl.to("#am",{{scale:1.03,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{tm(P, "En décembre")});\n'
js += pop("#ab1", tm(P, "vous bricolez"), "back.out(1.8)") + pop("#ab2", tm(P, "ou le cadeau"), "back.out(1.8)")
js += f'tl.fromTo("#ab1s",{{scaleX:0}},{{scaleX:1,duration:.35}},{r2(tm(P, "ou le cadeau") - .2)});\n'
js += f'tl.fromTo("#ab2s",{{scaleX:0}},{{scaleX:1,duration:.35}},{r2(t_dv - .3)});\n'
js += f'tl.to("#ab",{{opacity:0,y:-30,duration:.4}},{r2(t_dv)});\n'
js += pop("#ag1", tm(P, "quatre questions"), "back.out(1.8)") + pop("#ag2", tm(P, "un message"), "back.out(1.8)")

# ---------- 1 : question 1
P, a = 1, B[1]
body += clip("q1", "light", a, B[2], qhead("q1", 1, "« Qu'est-ce que je peux <span style='color:#2563EB'>offrir</span>&nbsp;? »") + '''
  <div class="op04 t08"><div class="o hid" id="q1a"><i>1</i><div><b>Une 1re séance de sophrologie</b><small>1 heure · au cabinet ou en visio</small></div></div>
    <div class="o hid" id="q1b"><i>2</i><div><b>Une séance de Reiki</b><small>Une prestation simple à recevoir</small></div></div>
    <div class="o hid" id="q1c"><i>€</i><div><b>Un montant</b><small>À utiliser comme elle veut</small></div></div></div>
  ''' + card8("g1", "Votre nom · Sophrologue", [("Offre", "1re séance · 1 h"), ("Valable", ""), ("Utilisation", "")])
  + '<span class="il04" style="left:1130px;top:905px">Illustration</span>'
  + '<div class="stp08 hid" id="q1s" style="left:640px;top:838px">Séance découverte ✓</div>' + tracker(0))
js += qhead_js("q1", a) + pop(".tr04", a + .3, E, 20)
js += f'tl.fromTo("#g1",{{opacity:0,y:60,rotation:4}},{{opacity:1,y:0,rotation:2,duration:.7,ease:"{E}"}},{r2(a + .4)});\n'
js += pop("#q1a", tm(P, "une première séance")) + pop("#g10", tm(P, "une première séance") + .4, "back.out(2)")
js += pop("#q1b", tm(P, "ou une séance de Reiki"))
js += f'tl.to("#q1a",{{borderColor:"#2563EB",duration:.3}},{tm(P, "Une séance découverte")});\n'
js += pop("#q1s", tm(P, "Une séance découverte") + .3, "back.out(2.2)")
js += pop("#q1c", tm(P, "Vous pouvez aussi"))

# ---------- 2 : question 2
P, a = 2, B[2]
body += clip("q2", "cream", a, B[3], qhead("q2", 2, "« Elle est valable <span style='color:#2563EB'>combien de temps</span>&nbsp;? »") + '''
  <div class="op04 t08"><div class="o hid" id="q2a"><i>📅</i><div><b>Une durée de validité</b><small>Par exemple 6 mois ou 1 an</small></div></div>
    <div class="o hid" id="q2b"><i>#</i><div><b>Comment l'utiliser</b><small>On réserve avec un code</small></div></div>
    <div class="o hid" id="q2c"><i>↻</i><div><b>Séance déplacée</b><small>Une règle simple, écrite</small></div></div></div>
  ''' + card8("g2", "1re séance de sophrologie · 1 h", [("Valable", "1 an"), ("Utilisation", "Code à la réservation"), ("Déplacée", "Prévenir 48 h avant")],
              '<div class="cd hid" id="g2c">CODE · SEANCE-4R8T</div>')
  + '<div class="stp08 hid" id="q2s" style="left:640px;top:838px">✓ Écrit dès le départ</div>' + tracker(1))
js += qhead_js("q2", a) + f'tl.set("#g2",{{rotation:2}},{r2(a)});\n'
js += pop("#q2a", tm(P, "Écrivez une durée")) + pop("#g20", tm(P, "six mois") + .3, "back.out(2)")
js += pop("#q2b", tm(P, "Précisez")) + pop("#g21", tm(P, "on réserve"), "back.out(2)") + pop("#g2c", tm(P, "avec un code"), "back.out(2)")
js += pop("#q2c", tm(P, "Et ajoutez")) + pop("#g22", tm(P, "si la séance"), "back.out(2)")
js += pop("#q2s", tm(P, "Ces trois lignes"), "back.out(2.2)")

# ---------- 3 : CTA oral + offre (~30 %)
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

# ---------- 4 : question 3, la remise (e-mail illustré)
P, a = 4, B[4]
body += clip("q3", "blue", a, B[5], qhead("q3", 3, "« Comment <span style='color:#2563EB'>je la donne</span>&nbsp;? »") + '''
  <div class="ml08 hid" id="q3m"><div class="bar"><span>✉ Boîte de réception</span><span class="hid" id="q3d">25 décembre · 8:00</span></div>
    <div class="sj">🎁 Une carte cadeau pour vous</div><div class="fr">De la part de Claire · Votre nom, sophrologue</div>
    <div class="mn hid" id="q3w">« Joyeux Noël Sophie, un moment rien que pour toi. »</div>
    <div class="cd">CODE · SEANCE-4R8T</div></div>
  <span class="il04 hid" id="q3i" style="left:110px;top:900px">Illustration · prénoms fictifs</span>
  <div class="sd04 s08"><div class="hid" id="q3a"><i>✨</i>Une carte à votre nom</div>
    <div class="hid" id="q3b"><i>✎</i>Un petit mot personnel</div>
    <div class="g hid" id="q3c"><i>📅</i>Le jour de Noël</div>
    <div class="hid" id="q3e"><i>✉</i>Directement à la personne</div></div>''' + tracker(2))
js += qhead_js("q3", a) + pop("#q3m", a + .45, E, 60) + pop("#q3i", a + .7)
js += pop("#q3a", tm(P, "une carte à votre nom"), "back.out(1.8)")
js += pop("#q3b", tm(P, "avec un petit mot"), "back.out(1.8)") + pop("#q3w", tm(P, "avec un petit mot") + .2, "back.out(1.8)")
js += pop("#q3c", tm(P, "le jour de Noël") - .2, "back.out(1.8)") + pop("#q3d", tm(P, "le jour de Noël"), "back.out(2)")
js += pop("#q3e", tm(P, "directement chez"), "back.out(1.8)")

# ---------- 5 : question 4, elle réserve
P, a = 5, B[5]
body += clip("q4", "light", a, B[6], qhead("q4", 4, "« Et elle, <span style='color:#2563EB'>comment elle fait</span>&nbsp;? »") + '''
  <div class="op04 t08"><div class="o hid" id="q4a"><i>🔗</i><div><b>Où réserver</b><small>Un seul lien, écrit sur la carte</small></div></div>
    <div class="o hid" id="q4b"><i>⏱</i><div><b>Combien de temps</b><small>La durée de la séance</small></div></div>
    <div class="o hid" id="q4c"><i>📍</i><div><b>Où se passe la séance</b><small>Au cabinet ou à distance</small></div></div></div>
  <div class="vr08 hid" id="q4v"><div class="hd">Verso · Comment l'utiliser</div>
    <div class="rw"><i>🔗</i><u>Réserver</u><b class="hid" id="q4v1">sur votre page</b></div>
    <div class="rw"><i>⏱</i><u>Durée</u><b class="hid" id="q4v2">1 heure</b></div>
    <div class="rw"><i>📍</i><u>Lieu</u><b class="hid" id="q4v3">cabinet ou visio</b></div></div>
  <div class="ok08 hid" id="q4o">✓ Elle réserve sans vous écrire</div>''' + tracker(3))
js += qhead_js("q4", a) + pop("#q4v", tm(P, "La personne qui reçoit"), E, 50)
js += pop("#q4a", tm(P, "où réserver"), "back.out(1.8)") + pop("#q4v1", tm(P, "où réserver") + .3, "back.out(2)")
js += pop("#q4b", tm(P, "combien de temps"), "back.out(1.8)") + pop("#q4v2", tm(P, "combien de temps") + .3, "back.out(2)")
js += pop("#q4c", tm(P, "et si elle a lieu"), "back.out(1.8)") + pop("#q4v3", tm(P, "et si elle a lieu") + .4, "back.out(2)")
js += pop("#q4o", tm(P, "et elle réserve"), "back.out(2)")

# ---------- 6 : l'annoncer + message à copier
P, a = 6, B[6]
body += clip("an", "light", a, B[7], '''<div class="dh04" style="left:900px;width:900px"><div class="k hid" id="ank"><b>✎</b>Pour finir</div><div class="t hid" id="ant"><span>L'annoncer</span></div></div>
  <div class="ph04 hid" id="anp"><div class="sc"><div class="tp">Votre publication<span>À copier</span></div>
    <div class="tx">🎁 Cette année, <em>offrez une séance de Reiki ou de sophrologie.</em><br/>La carte cadeau s'achète en ligne, elle est valable un an.<br/>Le lien est dans ma bio.</div>
    <div class="cp">⧉ Message prêt à copier</div></div></div>
  <div class="rr04" style="top:400px"><div class="c hid" id="ana"><small>Où</small><b>Vos réseaux + vos clientes fidèles</b></div>
    <div class="c g hid" id="anb"><small>Date limite d'achat</small><b>Par exemple le 20 décembre</b>
      <div class="x hid" id="anx">Tout gérer le 24 au soir<s id="anxs"></s></div></div></div>''')
js += f'tl.fromTo("#ank",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:"{E}"}},{r2(a + .05)});\n' + pop("#ant", a + .2, E, 40)
js += pop("#ana", tm(P, "sur vos réseaux"), "back.out(1.8)")
js += pop("#anp", tm(P, "Par exemple") - .2, E, 60)
js += f'tl.to("#anp",{{scale:1.03,duration:.4,yoyo:true,repeat:1}},{tm(P, "Le lien est")});\n'
js += pop("#anb", tm(P, "Et fixez"), "back.out(1.8)") + pop("#anx", tm(P, "pour ne pas"))
js += f'tl.fromTo("#anxs",{{scaleX:0}},{{scaleX:1,duration:.35}},{r2(tm(P, "vingt-quatre") + .2)});\n'

# ---------- 7 : la séance, jamais un effet
P, a = 7, B[7]
body += clip("fm", "navy", a, B[8], '''
  <div class="vsT"><div class="k hid" id="fmk">Un point d'attention</div><div class="t hid" id="fmt">La séance, <span>jamais un effet</span></div></div>
  <div class="vs04"><div class="c no hid" id="fmn"><small>✕ À éviter</small><b>« Fini le stress »</b><em>Une promesse que la carte ne peut pas tenir</em></div>
    <div class="c ye hid" id="fmy"><small>✓ Préférez</small><b>« Une séance de sophrologie d'1 h, au cabinet ou en visio »</b><em>La durée et le déroulé</em></div></div>''')
js += pop("#fmk", a + .05, "back.out(2)") + pop("#fmt", a + .3, E, 40)
js += pop("#fmy", tm(P, "La durée"), E, 50) + pop("#fmn", tm(P, "pas une promesse"), E, 50)

# ---------- 8 : dans GuidPilot
P, a = 8, B[8]
body += clip("gp", "light", a, B[9], '''
  <div class="hdr" style="top:100px"><div class="chap hid" id="gpk"><b>✓</b>Dans GuidPilot</div>
    <div class="h hid" id="gph" style="color:#0F172A">Les cartes cadeaux <span>existent déjà</span></div></div>
  <div class="sg04 hid" id="gps"><div class="hd">Cartes cadeaux · réglages<small>Illustration</small></div>
    <div class="rw">Séances proposées<i class="hid" id="gs1">✓</i></div>
    <div class="rw">Montants proposés<i class="hid" id="gs2">✓</i></div>
    <div class="rw">Durée de validité<b class="hid" id="gs3">12 mois</b></div></div>
  <div class="fl04"><div class="hid" id="gf1"><i>1</i><span><b>Achetée depuis votre page</b><small>Réglée en ligne</small></span></div>
    <div class="hid" id="gf2"><i>2</i><span><b>Le code arrive par e-mail</b><small>Avec le petit mot de celle qui offre</small></span></div>
    <div class="g hid" id="gf3"><i>3</i><span><b>Envoi le jour choisi</b><small>Par exemple le 25 décembre</small></span></div>
    <div class="hid" id="gf4"><i>4</i><span><b>Elle réserve avec son code</b><small>Depuis votre page</small></span></div></div>''')
js += pop("#gpk", a + .05) + pop("#gph", a + .25, E, 40) + pop("#gps", tm(P, "Vous choisissez"), E, 50)
js += pop("#gs1", tm(P, "les séances"), "back.out(2.5)") + pop("#gs2", tm(P, "ou les montants"), "back.out(2.5)") + pop("#gs3", tm(P, "et la durée"), "back.out(2.5)")
js += pop("#gf1", tm(P, "La carte s'achète"), "back.out(1.6)", 40) + pop("#gf2", tm(P, "Le code arrive"), "back.out(1.6)", 40)
js += pop("#gf3", tm(P, "et peut être envoyé"), "back.out(1.6)", 40) + pop("#gf4", tm(P, "Ensuite"), "back.out(1.6)", 40)

# ---------- 9 : récap
P, a = 9, B[9]
rc = [("Une séance simple<br/><span>pour quelqu'un qui ne vous connaît pas</span>", "une séance simple", ""),
      ("Des conditions écrites,<br/><span>avec une durée de validité</span>", "Des conditions", ""),
      ("Un message court<br/><span>et une date limite</span>", "Et un message", " g")]
rcs = "".join(f'<div class="rcard{c} hid" id="rc{i}"><b>{i + 1}</b><div>{t}</div></div>' for i, (t, _, c) in enumerate(rc))
body += clip("r", "cream", a, B[10], f'''
  <div class="hdr" style="top:130px"><div class="chap hid" id="rk"><b>✓</b>En résumé · Votre carte cadeau de séance</div></div>
  <div class="rc">{rcs}</div>''')
js += pop("#rk", a + .05, E) + "".join(pop(f"#rc{i}", tm(P, k) - .05, y=50) for i, (_, k, _) in enumerate(rc))

# ---------- 10 : offre de Noël puis écran de fin
P, a = 10, B[10]
tz = r2(EN[10] + .3)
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
d = ATELIER / "build" / "yt-carte-cadeau-therapeutes"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png"): shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(WAV, d / "assets" / "voix.wav")
(d / "index.html").write_text(html)
print("ok", d, DUR, "CTA", r2(ST[3]), f"({ST[3] / total:.0%})", "fin", tz)
