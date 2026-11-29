"""Carrousels (1080x1350) et stories (1080x1920) de la semaine du 30/11 au 06/12/2026 — NOUVEL HABILLAGE (demande de
Normane du 29/11 : « des posts vraiment différents en termes d'images » + thématique de Noël).
Deux habillages : "papier" (fond sable, carte crème, onglet or — carrousel conseil) et "noel" (sapin / rouge, neige, guirlande,
étiquette cadeau — carrousel promo, stories de l'offre et calendrier de l'Avent). Aucune personne. Logo officiel uniquement.
Usage : python3 carrousels/gen_semaine_2026-11-30.py <dossier_sortie>   → <nom>-NN.jpg et stories/<nom>.jpg
Stories : contenu entre y=250 et y=1580 (contrôle automatique « OK » / « HORS ZONE »).
"""
import base64, pathlib, random, sys
from playwright.sync_api import sync_playwright
from PIL import Image

A = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
LW, LC = b64(A / "assets" / "logo_blanc.png"), b64(A / "assets" / "logo_couleur.png")
FONT = "".join(f'@font-face{{font-family:Inter;src:url(data:font/woff2;base64,{b64(A / "kit" / "fonts" / f"inter-latin-{w}-normal.woff2")}) format("woff2");font-weight:{w}}}' for w in (400, 600, 700, 800))

def mk(t):  # [mot] = mis en valeur
    t = t.replace("[", "<em>").replace("]", "</em>")
    for a, b in (("« ", "«&nbsp;"), (" »", "&nbsp;»"), (" :", "&nbsp;:"), (" ?", "&nbsp;?"), (" !", "&nbsp;!"), (" €", "&nbsp;€")):
        t = t.replace(a, b)
    return t

def snow(w, h, seed, n=46):
    r = random.Random(seed)
    return "".join(f'<i class="fl" style="left:{r.randint(0, w)}px;top:{r.randint(0, h)}px;width:{s}px;height:{s}px;opacity:{r.uniform(.35, .9):.2f}"></i>' for s in (r.choice((6, 8, 10, 14, 18)) for _ in range(n)))

def garland(w, y):
    cols = ("#E9C46A", "#EF4444", "#22C55E", "#F8FAFC")
    n = w // 100 + 1
    path = "M 0 20 " + " ".join(f"Q {k * 100 + 50} 62 {k * 100 + 100} 20" for k in range(n))
    bulbs = "".join(f'<i class="bu" style="left:{k * 100 + 37}px;top:{y + 38}px;background:{cols[k % 4]};box-shadow:0 0 24px {cols[k % 4]}"></i>' for k in range(n))
    return f'<svg style="position:absolute;left:0;top:{y}px" width="{w}" height="70"><path d="{path}" fill="none" stroke="rgba(255,255,255,.45)" stroke-width="4"/></svg>{bulbs}'

CSS = FONT + """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter,sans-serif;overflow:hidden}
.s{position:relative;overflow:hidden;color:#0F172A}
em{font-style:normal}
.fl{position:absolute;border-radius:50%;background:#fff;box-shadow:0 0 12px rgba(255,255,255,.7)}
.bu{position:absolute;width:26px;height:34px;border-radius:50%/60% 60% 40% 40%}
.pg{position:absolute;right:70px;top:64px;font-weight:800;font-size:30px;letter-spacing:.08em;opacity:.6}
.lg{position:absolute;left:70px;bottom:60px;height:46px}
.sw{position:absolute;right:70px;bottom:62px;font-weight:800;font-size:32px;opacity:.75}
/* ---- habillage papier ---- */
.pa{background:#F1E4CF}
.pa .card{position:absolute;left:60px;right:60px;top:150px;bottom:150px;background:#FFFDF6;border-radius:44px;box-shadow:0 30px 70px rgba(120,90,40,.22);padding:70px 70px;display:flex;flex-direction:column;justify-content:center}
.pa .tab{position:absolute;left:130px;top:104px;background:#E9C46A;color:#0F172A;font-weight:800;font-size:30px;letter-spacing:.12em;text-transform:uppercase;padding:18px 34px;border-radius:18px 18px 0 0;height:60px}
.pa h1{font-weight:800;font-size:104px;line-height:1.04;letter-spacing:-.03em}
.pa h1 em{background:#E9C46A;padding:0 .12em;border-radius:.14em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.pa h2{font-weight:800;font-size:82px;line-height:1.08;letter-spacing:-.025em}
.pa h2 em{color:#B45309}
.pa p{margin-top:44px;font-weight:600;font-size:50px;line-height:1.34;color:#334155}
.pa .q{margin-top:0;font-weight:800;font-size:84px;line-height:1.15;color:#0F172A;border-left:12px solid #E9C46A;padding-left:36px}
.pa .no{margin-top:46px;background:#FEF2F2;border:3px solid #FECACA;border-radius:28px;padding:34px 38px;font-weight:700;font-size:48px;line-height:1.3;color:#7F1D1D}
.pa .yes{margin-top:28px;background:#F0FDF4;border:3px solid #BBF7D0;border-radius:28px;padding:34px 38px;font-weight:700;font-size:48px;line-height:1.3;color:#14532D}
.pa .no b,.pa .yes b{display:block;font-size:28px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px;opacity:.8}
.pa .msg{margin-top:40px;background:#0F172A;color:#F8FAFC;border-radius:34px 34px 34px 8px;padding:50px 50px;font-weight:600;font-size:48px;line-height:1.4}
.pa .msg u{text-decoration:none;color:#E9C46A;font-weight:800}
.pa ul{list-style:none;margin-top:40px}
.pa li{display:flex;gap:26px;align-items:center;font-weight:700;font-size:52px;line-height:1.2;padding:24px 0;border-bottom:3px dashed #E2D4B7}
.pa li:last-child{border:0}
.pa li i{flex:none;width:64px;height:64px;border-radius:18px;background:#0F172A;color:#E9C46A;font-style:normal;font-weight:800;font-size:38px;display:grid;place-items:center}
.pa .gp{margin-top:60px;background:#0F172A;color:#fff;border-radius:30px;padding:36px 40px;font-weight:600;font-size:42px;line-height:1.32}
.pa .gp b{display:block;color:#E9C46A;font-weight:800;font-size:28px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px}
.pa .of{margin-top:50px;background:#0F3D2E;color:#FDF6E3;border-radius:30px;padding:36px 40px;font-weight:700;font-size:40px;line-height:1.3}
.pa .of b{color:#E9C46A}
/* ---- habillage Noël ---- */
.no1{background:#0F3D2E;color:#FDF6E3}.no2{background:#7F1D1D;color:#FFF7ED}.no3{background:#0B1026;color:#fff}
.nz{position:absolute;left:80px;right:80px;top:210px;bottom:170px;display:flex;flex-direction:column;justify-content:center}
.nk{align-self:flex-start;background:#E9C46A;color:#0F172A;font-weight:800;font-size:30px;letter-spacing:.12em;text-transform:uppercase;padding:14px 30px;border-radius:999px;margin-bottom:40px}
.nz h1{font-weight:800;font-size:96px;line-height:1.04;letter-spacing:-.03em}
.nz h1 em,.nz h2 em{color:#E9C46A}
.nz h2{font-weight:800;font-size:70px;line-height:1.1;letter-spacing:-.025em}
.nz p{margin-top:36px;font-weight:600;font-size:44px;line-height:1.34;opacity:.92}
.bub{align-self:flex-start;max-width:860px;background:#FFFDF6;color:#0F172A;border-radius:44px 44px 44px 10px;padding:40px 46px;font-weight:800;font-size:62px;line-height:1.15;box-shadow:0 24px 60px rgba(0,0,0,.3)}
.bub small{display:block;font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;color:#B45309;margin-bottom:12px}
.ans{margin-top:44px;border:4px dashed #E9C46A;border-radius:34px;padding:38px 42px;font-weight:700;font-size:46px;line-height:1.3}
.ans b{display:block;color:#E9C46A;font-weight:800;font-size:28px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:12px}
.tag{align-self:center;position:relative;background:#FFFDF6;color:#0F172A;border-radius:40px;padding:60px 70px 54px;text-align:center;transform:rotate(-3deg);box-shadow:0 30px 70px rgba(0,0,0,.35);margin-top:30px}
.tag::before{content:"";position:absolute;left:50%;top:22px;margin-left:-14px;width:28px;height:28px;border-radius:50%;background:#7F1D1D}
.tag .pr{font-weight:800;font-size:210px;line-height:1;letter-spacing:-.05em}
.tag .old{font-weight:700;font-size:44px;color:#64748B;margin-top:8px}.tag .old s{color:#B91C1C}
.tag .li{font-weight:800;font-size:38px;margin-top:14px;color:#0F3D2E}
.door{align-self:flex-start;display:flex;align-items:center;gap:30px;margin-bottom:44px}
.door .n{width:200px;height:230px;border-radius:26px;background:#7F1D1D;border:8px solid #E9C46A;color:#E9C46A;font-weight:800;font-size:130px;display:grid;place-items:center;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.no2 .door .n{background:#0F3D2E}
.door .l{font-weight:800;font-size:36px;letter-spacing:.12em;text-transform:uppercase;line-height:1.25}
.door .l b{display:block;color:#E9C46A;font-size:30px}
.cta{margin-top:50px;align-self:flex-start;background:#E9C46A;color:#0F172A;font-weight:800;font-size:42px;padding:26px 40px;border-radius:999px}
.foot{margin-top:46px;font-weight:700;font-size:36px;line-height:1.3;color:#E9C46A}
.rep{margin-top:50px;border:4px dashed #E9C46A;border-radius:34px;padding:36px 40px;font-weight:800;font-size:50px;line-height:1.2}
.rep small{display:block;font-weight:600;font-size:36px;opacity:.85;margin-top:12px}
.sy .nz p{font-size:50px;margin-top:40px}.sy .nk{font-size:36px}.sy .foot{font-size:40px;margin-top:56px}.sy .cta{font-size:48px;margin-top:60px}.sy .rep{font-size:56px;margin-top:60px}.sy .rep small{font-size:40px}.sy .door .n{width:200px;height:220px;font-size:130px}.sy .door .l{font-size:42px}.sy .door .l b{font-size:34px}
"""

W, H = 1080, 1350
def page(cls, inner, n=None, tot=None, logo="c", deco=""):
    pg = f'<div class="pg">{n}/{tot}</div>' if n else ""
    sw = '<div class="sw">Faites glisser →</div>' if n and n < tot else ""
    lg = f'<img class="lg" src="data:image/png;base64,{LC if logo == "c" else LW}">' if logo else ""
    return f'<div class="s {cls}" style="width:{W}px;height:{H}px">{deco}{inner}{pg}{lg}{sw}</div>'

# ---------- habillage papier ----------
def pa(tab, inner, n, tot, gp=None):
    g = f'<div class="gp"><b>Dans GuidPilot</b>{mk(gp)}</div>' if gp else ""
    return page("pa", f'<div class="tab">{tab}</div><div class="card">{inner}{g}</div>', n, tot, logo="c")

# ---------- habillage Noël ----------
def no(cls, inner, n, tot, seed):
    return page(cls, f'<div class="nz">{inner}</div>', n, tot, logo="w", deco=snow(W, H, seed) + garland(W, 96))

T1, T2 = 9, 8
CAR = {
 # Jeudi 03/12 10h — CONSEIL thérapeutes — messages prêts à copier — pilier argent — contexte : avant janvier, cliente fidèle
 "jeu-03_carrousel-tarifs-janvier-message": [
  pa("Le message prêt à copier", f'<h1>{mk("Vos tarifs changent en janvier ? [Dites-le en décembre.]")}</h1><p>Sophrologue, réflexologue, praticienne Reiki : un message, trois lignes, zéro excuse.</p>', 1, T1),
  pa("Le 6 janvier, à la fin de la séance", f'<div class="q">{mk("« Ah… ça a augmenté ? »")}</div><p>Une cliente qui découvre un nouveau tarif au moment de régler se sent prise de court. Prévenue un mois avant, elle le comprend très bien.</p>', 2, T1),
  pa("1 · Quand", f'<h2>{mk("[Trois à quatre semaines] avant")}</h2><p>Assez tôt pour qu’elle s’organise. Assez tard pour qu’elle s’en souvienne.</p><p>Début décembre, c’est le bon moment pour un changement au 1er janvier.</p>', 3, T1),
  pa("2 · Le ton", f'<h2>{mk("Une information, [pas une excuse]")}</h2><div class="no"><b>À éviter</b>{mk("« Je suis vraiment désolée, mais je vais devoir augmenter un peu… »")}</div><div class="yes"><b>Préférez</b>{mk("« À partir du 1er janvier, la séance sera à … €. »")}</div>', 4, T1),
  pa("3 · Le message", f'<h2>{mk("À [copier]")}</h2><div class="msg">Bonjour <u>[prénom]</u>,<br>à partir du 1er janvier, la séance d’une heure sera à <u>…&nbsp;€</u>.<br>Les séances réservées avant cette date restent au tarif actuel.<br>Merci pour votre confiance.</div>', 5, T1),
  pa("4 · Où l’écrire", f'<h2>{mk("[Trois endroits,] le même jour")}</h2><ul><li><i>1</i>Un message à vos clientes régulières</li><li><i>2</i>Votre page de réservation</li><li><i>3</i>Une story, sans commentaire</li></ul>', 6, T1),
  pa("5 · Le jour J", f'<h2>{mk("Le tarif est [affiché avant] qu’elle réserve")}</h2><p>Elle le voit en choisissant sa séance, pas en sortant son moyen de paiement.</p>', 7, T1,
     gp="Le tarif et la durée de chaque prestation sont affichés sur votre page de réservation. Vous les modifiez à un seul endroit."),
  pa("À enregistrer", f'<h2>{mk("Mon annonce de tarif, [en 4 points]")}</h2><ul><li><i>✓</i>3 à 4 semaines avant</li><li><i>✓</i>Une information, pas une excuse</li><li><i>✓</i>Les séances déjà réservées au tarif actuel</li><li><i>✓</i>Message, page, story : le même jour</li></ul>', 8, T1),
  pa("Et vous ?", f'<h1>{mk("Vos tarifs bougent-ils [en 2027 ?]")}</h1><p>Enregistrez ce post pour le jour où vous écrirez votre message.</p><div class="of">🎁 Jusqu’au 31 décembre : <b>1 an de GuidPilot pour 99 €</b>, payé une fois, après 14 jours d’essai sans carte. Lien en bio.</div>', 9, T1),
 ],
 # Samedi 05/12 10h — PROMO série « Pensé pour votre métier » : PRATICIENNE REIKI — « elle demande / elle trouve seule » — Noël
 "sam-05_carrousel-noel-reiki-5-messages": [
  no("no1", f'<div class="nk">Pensé pour votre métier</div><h1>{mk("Praticienne Reiki : [5 messages] que vos clientes ne vous envoient plus")}</h1><p>Et ce qu’elles trouvent seules, à la place.</p>', 1, T2, 1),
  no("no2", f'<div class="bub"><small>Message n° 1</small>{mk("« Vous avez une place samedi ? »")}</div><div class="ans"><b>Elle le trouve seule</b>Vos créneaux libres sont sur votre page. Elle choisit, c’est réservé.</div>', 2, T2, 2),
  no("no1", f'<div class="bub"><small>Message n° 2</small>{mk("« Je vous règle comment ? »")}</div><div class="ans"><b>Elle le trouve seule</b>En ligne, par carte ou PayPal, au moment de réserver. Ou au cabinet, si vous préférez.</div>', 3, T2, 3),
  no("no2", f'<div class="bub"><small>Message n° 3</small>{mk("« C’est à quelle heure, déjà ? »")}</div><div class="ans"><b>Elle le trouve seule</b>Confirmation par e-mail, puis rappel la veille. Avec le lien Google Meet pour une séance à distance.</div>', 4, T2, 4),
  no("no1", f'<div class="bub"><small>Message n° 4</small>{mk("« Vous pouvez m’envoyer la facture ? »")}</div><div class="ans"><b>Elle le trouve seule</b>Numérotée automatiquement, elle l’attend en PDF dans son espace client.</div>', 5, T2, 5),
  no("no2", f'<div class="bub"><small>Message n° 5</small>{mk("« On avait dit quoi, la dernière fois ? »")}</div><div class="ans"><b>Elle le trouve seule</b>Votre compte rendu, écrit ou audio, reste dans son espace sécurisé. Vos notes privées, elles, restent pour vous.</div>', 6, T2, 6),
  no("no3", f'<div class="nk">Offre de Noël</div><h2>{mk("Un outil pensé pour votre métier, [pas un agenda de plus]")}</h2><div class="tag"><div class="pr">99&nbsp;€</div><div class="old">au lieu de <s>348&nbsp;€</s> · 1 an, payé une fois</div><div class="li">Aucun prélèvement automatique</div></div>', 7, T2, 7),
  no("no1", f'<h1>{mk("Lequel recevez-vous [le plus souvent ?]")}</h1><p>14 jours d’essai sans carte bancaire, puis 1 an pour 99 €.</p><div class="cta">guidpilot.fr/offre-fondatrice</div><div class="foot">Lien en bio · jusqu’au 31 décembre</div>', 8, T2, 8),
 ],
}

# ---------- stories ----------
def st(cls, inner, seed):
    return (f'<div class="s sy {cls}" style="width:1080px;height:1920px">{snow(1080, 1920, seed, 60)}{garland(1080, 250)}'
            f'<div class="nz" id="zone" style="top:330px;bottom:400px;left:90px;right:90px">{inner}</div>'
            f'<img class="lg" id="logo" style="left:50%;margin-left:-110px;bottom:360px;height:50px" src="data:image/png;base64,{LW}"></div>')

OFF = "🎁 1 an de GuidPilot pour 99 € · jusqu’au 31 décembre · lien en bio"
def avent(n, cls, label, title, sub):
    return st(cls, f'<div class="door"><div class="n">{n}</div><div class="l">Calendrier de l’Avent<b>{label}</b></div></div><h2 style="font-size:112px">{mk(title)}</h2><p>{mk(sub)}</p><div class="foot">{OFF}</div>', 100 + n)
def offre(cls, title, sub, seed, size=112):
    return st(cls, f'<div class="nk">Offre de Noël 🎁</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="cta">Lien en bio · guidpilot.fr</div>', seed)
def teaser(cls, kind, title, sub, seed):
    return st(cls, f'<div class="nk">Nouveau {kind}</div><h1 style="font-size:104px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">Nouveau {kind} sur le profil 👆</div>', seed)

STO = {
 "lun-30_1230_avent-demain": st("no3", f'<div class="nk">Demain, 1er décembre</div><h1 style="font-size:112px">{mk("Le [calendrier de l’Avent] commence ici")}</h1><p>Une astuce par jour pour votre activité, en story, jusqu’au 24.</p><div class="rep">À demain, 12 h 30 🎄<small>Tarologues, voyantes, sophrologues, praticiennes Reiki…</small></div>', 30),
 "lun-30_1600_noel-j-31": offre("no2", "[31 jours] pour en profiter", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 31),
 "lun-30_2000_teaser-retard-visio": teaser("no3", "Reel", "Visio à 14:00. Elle se connecte [à 14:20.]", "Vous faites quoi ? La règle à écrire avant.", 32),
 "mar-01_1230_avent-j1": avent(1, "no1", "Jour 1 · thérapeutes", "Votre lien de réservation [dans votre signature d’e-mail]", "Chaque e-mail que vous envoyez devient une porte d’entrée vers vos créneaux."),
 "mar-01_1600_noel-combien-de-seances": offre("no1", "99 €, c’est [combien de vos séances ?]", "Une ? Deux ? Faites le calcul : c’est le prix d’une année entière de GuidPilot.", 33),
 "mar-01_2000_teaser-voeux": teaser("no2", "Reel", "Vos vœux à vos clientes : [3 lignes,] pas une de plus", "Avec le message prêt à copier.", 34),
 "mer-02_1230_avent-j2": avent(2, "no2", "Jour 2 · guidance", "Une story à la une : [« Comment réserver »]", "Trois écrans : vos prestations, votre lien, ce qui se passe ensuite. Elle répond à votre place."),
 "mer-02_1600_noel-sans-carte": offre("no3", "On ne vous demande [aucune carte] pour essayer", "14 jours pour tout paramétrer. Ensuite seulement, vous décidez : 1 an pour 99 €, jusqu’au 31 décembre.", 35),
 "mer-02_2000_teaser-paye-une-fois": teaser("no1", "Reel", "99 €. Payés [une seule fois.]", "Et après ? Rien ne se prélève. On vous montre.", 36),
 "jeu-03_1230_avent-j3": avent(3, "no1", "Jour 3 · thérapeutes", "Bloquez [aujourd’hui] vos jours de repos des fêtes", "Dans votre agenda, avant que les créneaux ne soient réservés. Se reposer se planifie aussi."),
 "jeu-03_1600_noel-dans-un-an": offre("no2", "Et dans un an ? [C’est vous qui choisissez]", "Renouveler au tarif fondateur (149 € l’année), passer à 29 € par mois, ou arrêter. Rien n’est prélevé automatiquement.", 37, 100),
 "jeu-03_2000_teaser-tarifs-janvier": teaser("no3", "post", "Vos tarifs changent en janvier ? [Dites-le en décembre]", "Le message prêt à copier.", 38),
 "ven-04_1230_avent-j4": avent(4, "no2", "Jour 4 · guidance", "Après chaque guidance, [deux lignes de notes]", "La question posée, et ce que vous avez conseillé. Dans six mois, vous saurez où vous en étiez."),
 "ven-04_1600_noel-question": st("no1", f'<div class="nk">Offre de Noël 🎁</div><h1 style="font-size:108px">{mk("Qu’est-ce qui vous fait [encore hésiter ?]")}</h1><p>1 an de GuidPilot pour 99 €, jusqu’au 31 décembre.</p><div class="rep">Répondez à cette story 💬<small>Je lis toutes les réponses.</small></div>', 39),
 "ven-04_2000_teaser-tirage-2027": teaser("no2", "Reel", "« Vous faites un tirage [pour 2027 ?] »", "La prestation à créer avant la mi-décembre.", 40),
 "sam-05_1230_avent-j5": avent(5, "no1", "Jour 5 · thérapeutes", "Relisez votre confirmation [comme une cliente]", "L’adresse, l’heure, comment régler : tout y est ?"),
 "sam-05_1600_noel-cadeau-utile": offre("no3", "Un cadeau qui ne finit pas [au fond d’un placard]", "12 mois de réservations, de paiements et de factures qui se font sans vous. 99 €, payé une fois.", 41, 100),
 "sam-05_2000_teaser-reiki": teaser("no2", "post", "Praticienne Reiki : [5 messages] que vos clientes ne vous envoient plus", "Et ce qu’elles trouvent seules, à la place.", 42),
 "dim-06_1230_avent-j6": avent(6, "no2", "Jour 6 · guidance", "Demandez un avis à votre cliente [la plus enthousiaste]", "Une seule, aujourd’hui, avec son prénom."),
 "dim-06_1600_noel-10-minutes": offre("no1", "Ce soir, [10 minutes] : créez votre compte", "1. Votre compte, sans carte bancaire. 2. Vos prestations. 3. Votre lien de réservation. L’offre à 99 € court jusqu’au 31 décembre.", 43, 100),
}

def main(out):
    out = pathlib.Path(out); (out / "stories").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        for name, slides in CAR.items():
            for i, s in enumerate(slides, 1):
                pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{s}</body></html>"); pg.wait_for_timeout(150)
                over = pg.evaluate("(()=>{const c=document.querySelector('.card,.nz');const g=document.querySelector('.gp');let m=0;for(const e of c.children){if(e===g)continue;m=Math.max(m,e.getBoundingClientRect().bottom)};let top=1e9;for(const e of c.children){top=Math.min(top,e.getBoundingClientRect().top);m=Math.max(m,e.getBoundingClientRect().bottom)};const r=c.getBoundingClientRect();return Math.round(Math.max(m-(r.bottom-40),(r.top+40)-top))})()")
                f = out / f"{name}-{i:02d}.png"; pg.screenshot(path=str(f))
                Image.open(f).convert("RGB").save(f.with_suffix(".jpg"), quality=90); f.unlink()
                print(("OK " if over <= 0 else f"DÉBORDE {over}px ") + f"{name}-{i:02d}")
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for name, s in STO.items():
            pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{s}</body></html>"); pg.wait_for_timeout(150)
            r = pg.evaluate("(()=>{const z=document.getElementById('zone');let t=1e9,b=0;for(const e of z.children){const q=e.getBoundingClientRect();t=Math.min(t,q.top);b=Math.max(b,q.bottom)};return [t,b,document.getElementById('logo').getBoundingClientRect().bottom, z.getBoundingClientRect().bottom]})()")
            ok = r[0] >= 250 and r[1] <= r[3] + 1 and r[2] <= 1580
            f = out / "stories" / f"{name}.png"; pg.screenshot(path=str(f))
            Image.open(f).convert("RGB").save(f.with_suffix(".jpg"), quality=92); f.unlink()
            print(("OK " if ok else "HORS ZONE ") + name, [round(x) for x in r])
        b.close()

if __name__ == "__main__":
    main(sys.argv[1])
