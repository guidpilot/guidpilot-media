"""Vidéo YouTube 1920x1080 : « Logiciel pour thérapeute et praticien en guidance : agenda, paiement, factures, relances »
(PRÉSENTATION + NOUVEAUTÉS + TARIF + OFFRE DE NOËL · les deux publics · demande de Normane du 30/11/2026, hors programme).
Usage : python3 gen_outils_nouveautes.py text            -> texte de la voix (un seul appel generate-voiceover)
        python3 gen_outils_nouveautes.py <voix.wav>      -> build/yt-outils-nouveautes/
Voix : UN fichier, paragraphes séparés par <break time="1.1s" /> ; découpage sur les 10 plus longs silences ;
dans un paragraphe, chaque apparition est calée sur la position du mot-clé dans le texte.
Structure : accroche-question « combien d'outils pour une séance ? » -> le problème en 3 cartes -> « tout dans un seul espace »
-> coffret en 3 temps (avant la séance · pendant et après · gestion) avec CTA oral d'abonnement vers 30 % ->
nouveauté 1 : relances (captures démo) -> nouveauté 2 : studio de numérologie (capture démo) -> tarif en 3 cartes
(14 jours gratuits · 29 €/mois sans engagement · offre de Noël 1 an pour 99 €) -> offre -> écran de fin.
Faits vérifiés le 30/11/2026 : relances et numérologie en production (tutos/specs/t21 et t22) ; faits de l'offre figés
(youtube/prochains-sujets.md). Aucune personne, aucun superlatif, aucun vocabulaire médical, jamais 49 ni 69 €.
Réutilise CSS et helpers de gen_offre_noel_therapeutes.py (et sa chaîne).
"""
import ast, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent

PARAS = [
    # 0 accroche
    "Pour une seule séance, combien d'outils ouvrez-vous ? Un agenda, une messagerie, une application de paiement, un tableur pour les factures. Et le soir, il reste encore tout à recopier.",
    # 1 problème
    "Ce n'est pas un manque d'organisation. C'est un manque d'outil adapté à votre métier. Résultat : des messages pour caler un créneau, des paiements à vérifier, et des factures faites à la main.",
    # 2 transition
    "GuidPilot réunit tout cela dans un seul espace, conçu pour les thérapeutes et les praticiens en guidance. Voici ce qu'il contient, les deux nouveautés du moment, et son tarif.",
    # 3 avant
    "Avant la séance : votre page à votre nom, la réservation en ligne, le paiement ou l'acompte réglé dès la réservation, et un rappel par e-mail la veille.",
    # 4 CTA oral
    "Si ces vidéos vous aident, abonnez-vous à la chaîne. Et jusqu'au trente et un décembre, l'offre de Noël est en première ligne de la description.",
    # 5 pendant et après
    "Pendant et après : le lien de la visio, la fiche de chaque client avec vos notes privées, un compte rendu ou une guidance, par écrit ou en audio, déposé dans son espace sécurisé.",
    # 6 gestion
    "Côté gestion : des factures numérotées, créées automatiquement, un tableau de bord de vos encaissements, les demandes d'avis, les cartes cadeaux et les forfaits de séances.",
    # 7 nouveauté 1
    "Première nouveauté : les relances. Vous choisissez un délai : trente, soixante ou quatre-vingt-dix jours. Quand un client n'a pas repris rendez-vous, un message part en votre nom, avec votre lien de réservation. Et rien ne part sans votre accord.",
    # 8 nouveauté 2
    "Deuxième nouveauté : le studio de numérologie. Vous saisissez les prénoms, le nom et la date de naissance : les nombres sont calculés pour vous. Vous personnalisez les textes, puis vous partagez le rapport en PDF, à votre nom.",
    # 9 tarif
    "Le tarif, maintenant. Vous commencez par quatorze jours gratuits, sans carte bancaire. Ensuite, c'est vingt-neuf euros par mois, sans engagement. Ou bien l'offre de Noël : un an pour quatre-vingt-dix-neuf euros, payés une seule fois, jusqu'au trente et un décembre, sans prélèvement automatique.",
    # 10 fin
    "Pour essayer, créez votre compte sur guidpilot point F R : le lien est dans la description. Et abonnez-vous pour les prochaines vidéos.",
]

if len(sys.argv) > 1 and sys.argv[1] == "text":
    print(' <break time="1.1s" /> '.join(PARAS))
    sys.exit(0)

VOIX = sys.argv[1]
src = (HERE / "gen_offre_noel_therapeutes.py").read_text()
ns = {"__file__": str(HERE / "gen_offre_noel_therapeutes.py")}
_argv = sys.argv[:]
sys.argv = sys.argv[:2]
exec(src.split("\nT = {")[0], ns)
sys.argv = _argv
for node in ast.parse(src).body:  # clip, qcard, coffret sont définies après T dans le modèle
    if isinstance(node, ast.FunctionDef) and node.name in ("clip", "qcard", "coffret"):
        exec(ast.get_source_segment(src, node), ns)
CSS, EXTRAS, EXTRA13, ATELIER, KIT, E, LOCK = (ns[k] for k in ("CSS", "EXTRAS", "EXTRA13", "ATELIER", "KIT", "E", "LOCK"))
clip, qcard, coffret, pop, setv, r2 = (ns[k] for k in ("clip", "qcard", "coffret", "pop", "setv", "r2"))

# ---------- temps : découpage sur les silences
out = subprocess.run(["ffmpeg", "-i", VOIX, "-af", "silencedetect=noise=-35dB:d=0.45", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VOIX], capture_output=True, text=True).stdout)
gaps = [(e - s, s, e) for s, e in zip(st, en) if s > 0.5 and e < total - 0.3]
n = len(PARAS)
assert len(gaps) >= n - 1, f"{len(gaps)} silences pour {n} paragraphes"
cut = sorted(sorted(gaps, reverse=True)[: n - 1], key=lambda g: g[1])
S = [0.15] + [g[2] for g in cut]            # début de la parole de chaque paragraphe
Ee = [g[1] for g in cut] + [total - 0.2]    # fin de la parole
B = [0.0] + [round((g[1] + g[2]) / 2, 2) for g in cut]  # frontière de scène
DUR = round(total + 4.0, 2)
B.append(round(total + 0.3, 2))
print("silences :", [round(g[0], 2) for g in cut]); print("scènes :", B)


def A(i, key, d=-0.1):
    """Instant où le mot-clé est prononcé dans le paragraphe i (position dans le texte)."""
    p = PARAS[i]; k = p.index(key)
    return r2(S[i] + (Ee[i] - S[i]) * k / len(p) + d)


NV = """
.nvL{position:absolute;left:100px;top:150px;width:640px}
.nvL .tg{display:inline-flex;align-items:center;gap:14px;padding:12px 30px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:30px;letter-spacing:.08em}
.nvL .h{font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.035em;color:#0F172A;margin-top:34px}
.nvL .h span{color:#2563EB}
.nvL .li{display:flex;align-items:center;gap:20px;font-weight:800;font-size:38px;line-height:1.2;color:#0F172A;margin-top:30px}
.nvL .li i{font-style:normal;flex:none;display:flex;width:58px;height:58px;border-radius:50%;background:#16A34A;color:#fff;align-items:center;justify-content:center;font-size:32px}
.nvR{position:absolute;left:800px;right:80px;top:150px}
.nvS{position:relative;border-radius:26px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 30px 80px rgba(15,23,42,.14);overflow:hidden;margin-bottom:34px}
.nvS img{display:block;width:100%}
.nvS.nar{width:760px}
.nvS .dm{position:absolute;right:14px;top:10px;font-size:18px;font-weight:600;color:#64748B;background:#fff;border:2px solid #E2E8F0;border-radius:999px;padding:3px 14px}
.nvN{border-radius:26px;background:#0F172A;color:#CBD5E1;font-weight:700;font-size:28px;line-height:1.35;padding:26px 34px}
.nvN b{color:#E9C46A}
.pb{position:absolute;left:110px;right:110px;top:360px;display:flex;gap:34px}
.pb .c{flex:1;height:420px;border-radius:34px;background:#1E293B;border:3px solid #475569;padding:44px 40px;display:flex;flex-direction:column}
.pb .c i{font-style:normal;display:flex;width:100px;height:100px;border-radius:28px;background:#0F172A;color:#E9C46A;align-items:center;justify-content:center;font-size:52px}
.pb .c b{font-weight:800;font-size:50px;line-height:1.1;color:#fff;margin-top:40px}
.pb .c small{font-weight:600;font-size:30px;line-height:1.3;color:#CBD5E1;margin-top:16px}
.pbf{position:absolute;left:0;right:0;top:840px;text-align:center}
.pbf div{display:inline-block;padding:22px 46px;border-radius:999px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:40px}
.tools{position:absolute;left:0;right:0;top:520px;display:flex;justify-content:center;gap:26px}
.tools div{padding:26px 40px;border-radius:26px;background:#1E293B;border:3px dashed #64748B;color:#E2E8F0;font-weight:800;font-size:40px}
.tools div small{display:block;font-weight:700;font-size:24px;color:#94A3B8;letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px}
.tar{position:absolute;left:100px;right:100px;top:300px;display:flex;align-items:stretch;gap:28px}
.tar .t{flex:1;border-radius:34px;background:#fff;border:3px solid #E2E8F0;box-shadow:0 24px 60px rgba(15,23,42,.08);padding:40px 42px;display:flex;flex-direction:column}
.tar .t small{font-weight:800;font-size:28px;letter-spacing:.08em;text-transform:uppercase;color:#64748B}
.tar .t b{font-weight:800;font-size:92px;letter-spacing:-.04em;line-height:1;color:#0F172A;margin-top:26px}
.tar .t b em{font-style:normal;font-size:40px;letter-spacing:0;color:#475569}
.tar .t span{font-weight:700;font-size:32px;line-height:1.3;color:#475569;margin-top:22px}
.tar .t.g{background:#FFFBEF;border-color:#E9C46A}
.tar .t.g small{color:#B7791F}
.tar .t.g b{color:#B7791F}
"""

body, js = "", ""

# ---------- 0 : accroche (question lisible dès l'image 0)
body += clip("a", "navy", 0, B[1], '''
  <div class="hk13"><div class="tg">Thérapeutes · Praticiens en guidance</div>
    <div class="q">Pour une seule séance,<br/><span>combien d'outils&nbsp;?</span></div></div>
  <div class="tools"><div class="hid" id="a1"><small>Outil 1</small>Un agenda</div><div class="hid" id="a2"><small>Outil 2</small>Une messagerie</div>
    <div class="hid" id="a3"><small>Outil 3</small>Un paiement</div><div class="hid" id="a4"><small>Outil 4</small>Un tableur</div></div>
  <div class="chips13"><div class="hid" id="a5"><i>↻</i>Et le soir, tout recopier</div></div>''')
js += pop("#a1", A(0, "Un agenda"), "back.out(1.8)") + pop("#a2", A(0, "une messagerie"), "back.out(1.8)")
js += pop("#a3", A(0, "une application"), "back.out(1.8)") + pop("#a4", A(0, "un tableur"), "back.out(1.8)") + pop("#a5", A(0, "Et le soir"))

# ---------- 1 : le problème
body += clip("p", "navy", B[1], B[2], '''
  <div class="hd13"><div class="h hid" id="ph">Pas un manque d'organisation. <span>Un manque d'outil adapté.</span></div></div>
  <div class="pb"><div class="c hid" id="p1"><i>💬</i><b>Des messages</b><small>pour caler un créneau</small></div>
    <div class="c hid" id="p2"><i>€</i><b>Des paiements</b><small>à vérifier un par un</small></div>
    <div class="c hid" id="p3"><i>🧾</i><b>Des factures</b><small>faites à la main</small></div></div>''')
js += pop("#ph", B[1] + .15, E, 40) + pop("#p1", A(1, "des messages"), "back.out(1.8)", 40)
js += pop("#p2", A(1, "des paiements"), "back.out(1.8)", 40) + pop("#p3", A(1, "et des factures"), "back.out(1.8)", 40)

# ---------- 2 : transition
body += clip("t", "blue", B[2], B[3], '''
  <div class="qz"><div class="n hid" id="tn"><b>1</b>Un seul espace</div>
    <div class="q hid" id="tq">Tout réuni, <span>pour votre métier</span></div></div>
  <div class="chips13" style="top:780px"><div class="hid" id="t1"><i>1</i>Ce qu'il contient</div><div class="hid" id="t2"><i>2</i>Les 2 nouveautés</div>
    <div class="hid" id="t3"><i>3</i>Le tarif</div></div>''')
js += pop("#tn", B[2] + .1, E) + pop("#tq", B[2] + .35, E, 40)
js += pop("#t1", A(2, "Voici ce qu'il")) + pop("#t2", A(2, "les deux nouveautés")) + pop("#t3", A(2, "et son tarif"))

# ---------- 3 : avant la séance
h, j = coffret("g1", B[3], B[4], 1, "Avant <span>la séance</span>", [
    ("🔗", "Votre page à votre nom", "Vos prestations, au cabinet ou en visio", A(3, "votre page")),
    ("📅", "Réservation en ligne", "Votre client choisit son créneau", A(3, "la réservation en ligne")),
    ("💳", "Paiement ou acompte", "Réglé dès la réservation", A(3, "le paiement")),
    ("✉", "Rappel par e&#8209;mail", "Envoyé la veille", A(3, "et un rappel"))], 0)
body += h; js += j

# ---------- 4 : CTA oral (abonnement + offre)
body += clip("cta", "navy", B[4], B[5], '''
  <div class="ctaC" style="top:110px"><div class="k hid" id="ck">CES VIDÉOS VOUS AIDENT&nbsp;?</div>
    <div class="b hid" id="cb2">Des vidéos chaque semaine<br/><span>pour votre activité</span></div>
    <div class="ytb hid" id="cy"><i></i>Abonnez-vous</div></div>
  <div class="gift hid" id="cg"><div>🎁 Jusqu'au 31 décembre&nbsp;: 1 an pour 99&nbsp;€, payé une fois</div></div>
  <div class="dsc hid" id="cd" style="top:820px">↓ <span><b>Le lien</b> est en 1re ligne de la description</span></div>''')
js += pop("#ck", B[4] + .1, E) + pop("#cb2", B[4] + .5, E, 40) + pop("#cy", A(4, "abonnez-vous"), "back.out(2)")
js += f'tl.to("#cy",{{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{r2(A(4, "abonnez-vous") + .8)});\n'
js += pop("#cg", A(4, "Et jusqu'au"), "back.out(1.8)") + pop("#cd", A(4, "en première ligne"))

# ---------- 5 : pendant et après
h, j = coffret("g2", B[5], B[6], 2, "Pendant <span>et après</span>", [
    ("🎥", "Lien de la visio", "Google Meet, pour vos séances à distance", A(5, "le lien de la visio")),
    (LOCK.format(s=44, c="#B7791F"), "Fiche et notes privées", "Tout l'historique de votre client", A(5, "la fiche")),
    ("🎙", "Compte rendu ou guidance", "Par écrit ou en audio", A(5, "un compte rendu")),
    (LOCK.format(s=44, c="#2563EB"), "Espace client sécurisé", "Avec la messagerie", A(5, "déposé dans"))], 4)
body += h; js += j

# ---------- 6 : gestion (tuiles compactes + captures démo)
h, j = coffret("g3", B[6], B[7], 3, "Côté <span>gestion</span>", [
    ("🧾", "Factures numérotées", "Créées automatiquement", A(6, "des factures")),
    ("📊", "Tableau de bord", "Vos encaissements", A(6, "un tableau de bord")),
    ("★", "Demandes d'avis", "L'avis peut s'afficher sur votre page", A(6, "les demandes d'avis")),
    ("🎁", "Cartes cadeaux et forfaits", "À vendre sur votre page", A(6, "les cartes cadeaux"))], 8, small=True,
    extra='''<div class="shot13 hid" id="g3f"><img src="assets/finance.png" alt="" /><span class="dm">Compte de démonstration</span></div>
  <div class="shot13 hid" id="g3a"><img src="assets/avis.png" alt="" /><span class="dm">Compte de démonstration</span></div>''')
body += h; js += j
js += pop("#g3f", A(6, "un tableau de bord") + .4, E, 60) + f'tl.to("#g3f",{{opacity:0,duration:.4}},{r2(A(6, "les demandes d'avis") + .2)});\n'
js += pop("#g3a", A(6, "les demandes d'avis") + .4, E, 60)

# ---------- 7 : nouveauté 1, les relances
body += clip("n1", "light", B[7], B[8], '''
  <div class="nvL"><div class="tg hid" id="n1t">✨ NOUVEAUTÉ 1</div>
    <div class="h hid" id="n1h">Les <span>relances</span></div>
    <div class="li hid" id="n1a"><i>✓</i>Un délai de 30, 60 ou 90 jours</div>
    <div class="li hid" id="n1b"><i>✓</i>Un message en votre nom</div>
    <div class="li hid" id="n1c"><i>✓</i>Votre accord avant chaque envoi</div></div>
  <div class="nvR"><div class="nvS hid" id="n1s"><img src="assets/yt_relance_delai.png" alt="" /><span class="dm">Compte de démonstration</span></div>
    <div class="nvS hid" id="n1v"><img src="assets/yt_relance_valider.png" alt="" /><span class="dm">Compte de démonstration</span></div>
    <div class="nvN hid" id="n1n">Un client qui a <b>déjà repris rendez-vous</b> n'est jamais relancé.</div></div>''')
js += pop("#n1t", B[7] + .1, "back.out(2)") + pop("#n1h", B[7] + .35, E, 40)
js += pop("#n1a", A(7, "Vous choisissez")) + pop("#n1s", A(7, "Vous choisissez") + .2, E, 50)
js += pop("#n1b", A(7, "un message part")) + pop("#n1v", A(7, "Quand un client"), E, 50)
js += pop("#n1c", A(7, "Et rien ne part")) + pop("#n1n", A(7, "Et rien ne part") + .5)

# ---------- 8 : nouveauté 2, le studio de numérologie
body += clip("n2", "cream", B[8], B[9], '''
  <div class="nvL"><div class="tg hid" id="n2t">✨ NOUVEAUTÉ 2</div>
    <div class="h hid" id="n2h">Le studio de <span>numérologie</span></div>
    <div class="li hid" id="n2a"><i>✓</i>Les nombres calculés pour vous</div>
    <div class="li hid" id="n2b"><i>✓</i>Des textes à personnaliser</div>
    <div class="li hid" id="n2c"><i>✓</i>Un rapport PDF à votre nom</div></div>
  <div class="nvR"><div class="nvS nar hid" id="n2s"><img src="assets/yt_numerologie.png" alt="" /><span class="dm">Compte de démonstration</span></div>
    <div class="nvN hid" id="n2n">La numérologie est une <b>pratique symbolique</b>, un support de réflexion.</div></div>''')
js += pop("#n2t", B[8] + .1, "back.out(2)") + pop("#n2h", B[8] + .35, E, 40)
js += pop("#n2s", A(8, "Vous saisissez"), E, 50) + pop("#n2a", A(8, "les nombres sont"))
js += pop("#n2b", A(8, "Vous personnalisez")) + pop("#n2c", A(8, "puis vous partagez")) + pop("#n2n", A(8, "à votre nom") - .3)

# ---------- 9 : le tarif
body += clip("tf", "light", B[9], B[10], '''
  <div class="hdr" style="top:120px"><div class="chap hid" id="fc"><b>€</b>Le tarif</div></div>
  <div class="tar"><div class="t hid" id="f1"><small>Pour commencer</small><b>14 jours <em>gratuits</em></b><span>Sans carte bancaire</span></div>
    <div class="t hid" id="f2"><small>Ensuite</small><b>29&nbsp;€ <em>par mois</em></b><span>Sans engagement</span></div>
    <div class="t g hid" id="f3"><small>🎁 Ou l'offre de Noël</small><b>99&nbsp;€ <em>pour 1 an</em></b><span id="f3s" class="hid">Payés une seule fois · jusqu'au 31 décembre</span></div></div>
  <div class="np13" style="top:850px"><div class="a hid" id="fn">✓ Aucun prélèvement automatique</div></div>''')
js += pop("#fc", B[9] + .1, E) + pop("#f1", A(9, "Vous commencez"), "back.out(1.8)", 40)
js += pop("#f2", A(9, "Ensuite"), "back.out(1.8)", 40) + pop("#f3", A(9, "Ou bien"), "back.out(1.8)", 40)
js += pop("#f3s", A(9, "payés une seule")) + pop("#fn", A(9, "sans prélèvement"), "back.out(2)")

# ---------- 10 : offre + lien (jusqu'à l'écran de fin)
z = r2(Ee[10] - 3.2)
body += clip("o", "navy", B[10], z, '''
  <img src="assets/logo_blanc.png" alt="GuidPilot" style="position:absolute;left:50%;top:40px;width:280px;margin-left:-140px" />
  <div class="top14 hid" id="o14" style="top:140px"><div>Pour commencer&nbsp;: 14 jours gratuits · sans carte bancaire</div></div>
  <div class="xm" style="top:250px"><div class="k">🎁 OFFRE DE NOËL · JUSQU'AU 31 DÉCEMBRE</div>
    <div class="p">1 an pour <span>99&nbsp;€</span></div>
    <div class="s">payé une seule fois</div>
    <div class="c">au lieu de 29&nbsp;€/mois, soit 348&nbsp;€ sur un an</div>
    <div class="np">✓ Aucun prélèvement automatique</div></div>
  <div class="dsc hid" id="od" style="top:900px">↓ <span><b>Le lien</b> est dans la description</span></div>''', logo="")
js += pop("#o14", B[10] + .1, "back.out(2)") + pop("#od", A(10, "le lien est"), "back.out(2)")

# ---------- écran de fin
body += f'''
<div id="z" class="clip navy" data-start="{z}" data-duration="{r2(DUR - z)}" data-track-index="1">
  <div class="center hid" id="z6" style="top:220px"><img src="assets/logo_blanc.png" alt="GuidPilot" style="width:380px;display:block" />
    <div class="endo">🎁 1 an pour 99&nbsp;€</div>
    <div class="endd">Jusqu'au 31 décembre · payé une fois</div>
    <div class="url" style="font-size:44px">guidpilot.fr/offre-fondatrice</div>
    <div class="sub hid" id="z9"><i></i>Abonnez-vous à la chaîne</div>
  </div>
</div>'''
js += f'tl.fromTo("#z6",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.6,ease:"back.out(1.5)"}},{r2(z + .05)});\n'
js += pop("#z9", z + .5) + f'tl.to("#z9",{{scale:1.06,duration:.45,yoyo:true,repeat:2,ease:"sine.inOut"}},{r2(z + 1.1)});\n'

html = f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="vendor/gsap.min.js"></script><style>{CSS}{EXTRAS}{EXTRA13}{NV}</style></head><body>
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

d = ATELIER / "build" / "yt-outils-nouveautes"
if d.exists(): shutil.rmtree(d)
(d / "assets").mkdir(parents=True)
for sub in ("fonts", "vendor"): shutil.copytree(KIT / sub, d / sub)
for f in ("hyperframes.json", "meta.json"): shutil.copy(KIT / f, d / f)
for f in ("logo_blanc.png", "favicon.png", "finance.png", "avis.png", "yt_relance_delai.png", "yt_relance_valider.png", "yt_numerologie.png"):
    shutil.copy(KIT / "assets" / f, d / "assets" / f)
shutil.copy(ATELIER / "assets" / "logo_couleur.png", d / "assets" / "logo_couleur.png")
shutil.copy(VOIX, d / "assets" / "voix.wav")
html = html.replace("🎁 COMPRIS DANS L'ANNÉE", "TOUT DANS UN SEUL ESPACE").replace("<b>🎁</b>Compris · ", "<b>✓</b>Les outils · ")
(d / "index.html").write_text(html)
(d / "bounds.txt").write_text(" ".join(str(x) for x in B) + f"\n{DUR}\n")
print("ok", d, DUR)
