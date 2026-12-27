"""Carrousels (1080x1350) et stories (1080x1920) de la semaine du 28/12/2026 au 03/01/2027 (lot automatique du 27/12).
Dernières heures de l'offre de Noël (28 → 31/12), plus aucune mention à partir du 01/01/2027.
Mardi 29 : le Reel partenaires de 12h15 occupe déjà le créneau Instagram → pas de carrousel ce jour-là.

 jeu 31 10h · CONSEIL thérapeutes · réflexologue (+ sophrologue, hypnothérapeute) · « Agenda plein jusqu'au 20 janvier. Elle veut
              une place cette semaine. » · pilier organisation de l'agenda · contexte : premier contact par téléphone / message,
              cliente PRESSÉE · accroche SITUATION VÉCUE · 3 réponses prêtes à copier + à éviter / préférez · papier ·
              dernière ligne = dernier jour de l'offre
 sam 02 10h · PROMO série « Pensé pour votre métier » · THÉRAPEUTE HOLISTIQUE · plusieurs approches, une cliente qui hésite ·
              accroche QUESTION · parcours en 4 étapes sur captures réelles (finance, guid, avis) · papier · SANS offre ·
              fin : 14 jours gratuits sans carte + « Commentez THÉRAPEUTE »
Stories : 12h30 en rotation (question → THÉRAPEUTE → fonction → conseil express → vœux → THÉRAPEUTE → question),
16h00 offre de Noël du 28 au 31 (dernières heures), 20h00 = teaser du post du jour (mardi : conseil express).
À partir du 01/01 : habillage sans neige ni guirlande (st2).
Usage : python3 carrousels/gen_semaine_2026-12-28.py <dossier_sortie>
"""
import base64, importlib.util, pathlib, sys
P = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("base", P / "gen_semaine_2026-11-30.py"); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
mk, no, pa, st, offre, teaser = b.mk, b.no, b.pa, b.st, b.offre, b.teaser
KIT = P.parent / "kit" / "assets"
b.CSS += """
.cap{margin-top:30px;background:#F6F8FC;border-radius:26px;padding:16px;box-shadow:0 20px 50px rgba(15,23,42,.18)}
.cap img{display:block;width:100%;border-radius:14px}
.cap small{display:block;text-align:right;font-weight:700;font-size:22px;color:#64748B;margin-top:8px;letter-spacing:.06em}
.sy .cap small{font-size:28px}
.kw{margin-top:34px;display:inline-block;background:#0F172A;color:#fff;font-weight:800;font-size:40px;padding:20px 34px;border-radius:999px}
.kw b{color:#E9C46A}
"""
def cap(name):
    d = base64.b64encode(open(KIT / name, "rb").read()).decode()
    return f'<div class="cap"><img src="data:image/png;base64,{d}"><small>Compte de démonstration · données fictives</small></div>'

OF_LAST = '<div class="of">🎁 Dernier jour : <b>1 an de GuidPilot pour 99 €</b>, payé une fois, après 14 jours d’essai sans carte. Jusqu’à ce soir minuit, lien en bio.</div>'
T1, T2 = 9, 8

b.CAR = {
 "jeu-31_carrousel-agenda-plein-elle-veut-une-place": [
  pa("Situation vécue", f'<h1>{mk("Agenda plein jusqu’au 20 janvier. [Elle veut une place cette semaine.]")}</h1><p>Réflexologue, sophrologue, hypnothérapeute : trois réponses prêtes à copier.</p>', 1, T1),
  pa("Ce qu’elle écrit", f'<div class="q">{mk("« Vous n’auriez pas un petit créneau, même tard ? »")}</div><p>Dire oui à tout, c’est finir la semaine épuisée. Répondre sèchement, c’est la perdre. Il existe un entre-deux.</p>', 2, T1),
  pa("Avant tout", f'<h2>{mk("Les séances en plus : [oui ou non ?]")}</h2><p>Décidez-le une fois, à tête reposée. Pas au cas par cas, à 21&nbsp;h, avec la culpabilité de dire non.</p>', 3, T1),
  pa("Réponse 1 · La date ferme", f'<h2>{mk("Une date, [pas un « peut-être »]")}</h2><div class="msg">Bonjour <u>[prénom]</u>,<br>cette semaine est complète.<br>Ma première disponibilité&nbsp;: <u>mardi 20 janvier, 10&nbsp;h</u>.<br>Je vous la réserve&nbsp;?</div>', 4, T1),
  pa("Réponse 2 · Le format court", f'<h2>{mk("Si vous en proposez [un]")}</h2><div class="msg">Je peux vous proposer une séance de <u>30 minutes</u> jeudi à 18&nbsp;h, pour commencer.<br>La séance complète suivra en janvier.</div>', 5, T1),
  pa("Réponse 3 · Le lien", f'<h2>{mk("Elle choisit [elle-même]")}</h2><div class="msg">Mes créneaux sont à jour sur ma page.<br>Choisissez celui qui vous convient&nbsp;: <u>[votre lien]</u>.</div>', 6, T1),
  pa("Le piège", f'<h2>{mk("La promesse [floue]")}</h2><div class="no"><b>À éviter</b>{mk("« Je vais essayer de vous caser… »")}</div><div class="yes"><b>Préférez</b>{mk("« Ma première disponibilité est le … »")}</div>', 7, T1,
     gp="Disponibilités réglées une fois : votre page n’affiche que vos créneaux libres."),
  pa("À enregistrer", f'<h2>{mk("Agenda plein : [mes 3 réponses]")}</h2><ul><li><i>1</i>Une date ferme, proposée tout de suite</li><li><i>2</i>Un format court, si je le propose</li><li><i>3</i>Le lien vers mes créneaux</li><li><i>✓</i>Jamais « je vais essayer »</li></ul>', 8, T1),
  pa("Et vous ?", f'<h1>{mk("Vous dites oui [aux séances en plus ?]")}</h1><p>Enregistrez ce post pour votre prochaine semaine pleine.</p>{OF_LAST}', 9, T1),
 ],
 "sam-02_carrousel-therapeute-holistique-plusieurs-approches": [
  pa("Pensé pour votre métier", f'<h1>{mk("Thérapeute holistique : plusieurs approches, [votre cliente s’y retrouve ?]")}</h1><p>Elle hésite entre trois séances. Le parcours en 4 étapes, sur de vrais écrans.</p>', 1, T2),
  pa("Ce qu’elle vous écrit", f'<div class="q">{mk("« Je prends laquelle, entre les trois ? »")}</div><p>Elle hésite, elle vous écrit, elle attend votre réponse. Chaque prestation peut répondre avant elle.</p>', 2, T2),
  pa("Étape 1", f'<h2>{mk("Une prestation [par approche]")}</h2><p>Chacune avec son descriptif, sa durée et son tarif, au cabinet ou en visio. Elle lit, elle compare, elle choisit sur votre page.</p>', 3, T2),
  pa("Étape 2", f'<h2>{mk("Elle réserve [et règle]")}</h2><p>En ligne, par carte ou PayPal, ou au cabinet si vous préférez. Confirmation et rappel partent par e-mail.</p>{cap("finance.png")}', 4, T2),
  pa("Étape 3", f'<h2>{mk("Après la séance, [son compte rendu]")}</h2><p>Écrit ou audio, dans son espace sécurisé. Vos notes privées restent dans sa fiche, pour vous seule.</p>{cap("guid.png")}', 5, T2),
  pa("Étape 4", f'<h2>{mk("Sa facture, [puis son avis]")}</h2><p>La facture est numérotée automatiquement. La demande d’avis part après la séance, et l’avis s’affiche sur votre page.</p>{cap("avis.png")}', 6, T2),
  pa("En résumé", f'<h2>{mk("Un outil pensé pour votre métier, [pas un agenda de plus]")}</h2><ul><li><i>1</i>Une prestation par approche</li><li><i>2</i>Réservation et règlement en ligne</li><li><i>3</i>Compte rendu dans son espace</li><li><i>4</i>Facture et avis, sans y penser</li></ul>', 7, T2),
  pa("Et vous ?", f'<h1>{mk("Vos clientes hésitent [entre quelles séances ?]")}</h1><p>Enregistrez ce post. 14 jours gratuits, sans carte bancaire.</p><div class="kw">💬 Commentez <b>THÉRAPEUTE</b></div>', 8, T2),
 ],
}

def rep(cls, kicker, title, sub, reply, small, seed, size=104, xmas=True):
    inner = f'<div class="nk">{kicker}</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">{reply}<small>{small}</small></div>'
    return st(cls, inner, seed) if xmas else st2(cls, inner)

def st2(cls, inner):  # story sans neige ni guirlande (à partir du 01/01)
    return (f'<div class="s sy {cls}" style="width:1080px;height:1920px">'
            f'<div class="nz" id="zone" style="top:330px;bottom:400px;left:90px;right:90px">{inner}</div>'
            f'<img class="lg" id="logo" style="left:50%;margin-left:-110px;bottom:360px;height:50px" src="data:image/png;base64,{b.LW}"></div>')
def teaser2(cls, kind, title, sub):
    return st2(cls, f'<div class="nk">Nouveau {kind}</div><h1 style="font-size:104px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">Nouveau {kind} sur le profil 👆</div>')
def express(cls, title, sub, seed, size=104):
    return st(cls, f'<div class="nk">Conseil express</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p>', seed)

b.STO = {
 # lundi 28 — guidance
 "lun-28_1230_question-outil-le-plus-use": rep("no2", "Question du lundi", "Votre outil de travail [le plus usé ?]", "Le carnet, le téléphone, l’agenda papier, le jeu de cartes…", "Répondez à cette story 💬", "Je lis toutes les réponses.", 161),
 "lun-28_1600_noel-ce-que-vous-aurez": offre("no1", "Ce que vous aurez [le 1er janvier]", "Une page de réservation, le paiement en ligne, des factures numérotées. 1 an pour 99 €, payé une fois, jusqu’au 31 décembre.", 162, 108),
 "lun-28_2000_teaser-retirer-les-cartes": teaser("no3", "Reel", "Elle veut qu’on [retire les cartes]", "L’erreur, et les 3 temps pour répondre.", 163),
 # mardi 29 — thérapeutes (créneau Instagram occupé par le Reel partenaires)
 "mar-29_1230_motcle-therapeute": rep("no3", "Réflexologie, hypnose…", "Moins d’onglets ouverts [en 2027 ?]", "Rendez-vous, règlements, factures et comptes rendus au même endroit.", "Répondez THÉRAPEUTE à cette story 💬", "Je vous envoie la présentation en message privé.", 164, 100),
 "mar-29_1600_noel-une-question": offre("no2", "Une question [à vous poser]", "En 2027, combien d’outils pour gérer vos séances ? 1 an de GuidPilot pour 99 €, payé une fois, jusqu’au 31 décembre.", 165, 108),
 "mar-29_2000_express-ranger-le-bureau": express("no1", "Avant une pause, [rangez votre bureau le dernier soir]", "Pas le premier matin. Le jour de la reprise, tout sera prêt.", 166, 100),
 # mercredi 30 — guidance
 "mer-30_1230_fonction-avis": st("no2", f'<div class="nk">Une vraie fonction</div><h1 style="font-size:104px">{mk("Vos avis, [sur votre page]")}</h1>{cap("avis.png")}<p>Demandés après la séance, affichés à côté de vos créneaux.</p>', 167),
 "mer-30_1600_noel-demain-soir": offre("no3", "[Demain soir,] c’est fini", "1 an de GuidPilot pour 99 €, payé une fois. Le 1er janvier, l’offre n’est plus proposée.", 168, 120),
 "mer-30_2000_teaser-energeticienne": teaser("no1", "Reel", "Énergéticienne : votre séance à distance, [côté cliente]", "Le parcours en 4 étapes.", 169),
 # jeudi 31 — thérapeutes
 "jeu-31_1230_express-carnets": express("no3", "Photographiez [vos carnets de notes]", "Une photo par page, rangée dans un dossier. Un carnet se perd, un dossier se retrouve.", 170),
 "jeu-31_1600_noel-dernier-jour": offre("no1", "[Dernier jour.] Jusqu’à minuit.", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Demain, l’offre n’existe plus.", 171, 120),
 "jeu-31_2000_teaser-agenda-plein": teaser("no2", "post", "Agenda plein. [Elle veut une place cette semaine.]", "Trois réponses prêtes à copier.", 172),
 # vendredi 01 — guidance (plus d'offre)
 "ven-01_1230_bonne-annee": st2("no3", f'<div class="nk">1er janvier</div><h1 style="font-size:150px">{mk("[Bonne année] 2027 ✨")}</h1><p>Des séances qui vous ressemblent, et du temps pour vous. De la part de GuidPilot.</p>'),
 "ven-01_2000_teaser-2026-mon-annee": teaser2("no1", "Reel", "« Vous m’aviez dit que 2026 [serait mon année.] »", "La réponse, sans vous justifier."),
 # samedi 02 — thérapeutes
 "sam-02_1230_motcle-therapeute": rep("no2", "Sophrologue, Reiki…", "Vous reprenez [cette semaine ?]", "Réservation, paiement, factures, comptes rendus : 14 jours pour essayer, sans carte bancaire.", "Répondez THÉRAPEUTE à cette story 💬", "Je vous envoie la présentation en message privé.", 0, 112, xmas=False),
 "sam-02_2000_teaser-therapeute-holistique": teaser2("no3", "post", "Thérapeute holistique : [plusieurs approches]", "Votre cliente s’y retrouve ? Le parcours en 4 étapes."),
 # dimanche 03 — guidance
 "dim-03_1230_question-premiere-seance": rep("no1", "Question du dimanche", "Votre première séance de 2027, [c’est quel jour ?]", "Lundi ? Plus tard ? Déjà faite ?", "Répondez à cette story 💬", "Je lis toutes les réponses.", 0, xmas=False),
}

def _nb(h):
    for a, c in ((" ?", "&nbsp;?"), (" !", "&nbsp;!"), (" :", "&nbsp;:"), (" ;", "&nbsp;;"), (" €", "&nbsp;€"), ("« ", "«&nbsp;"), (" »", "&nbsp;»")):
        h = h.replace(a, c)
    return h
b.CAR = {k: [_nb(x) for x in v] for k, v in b.CAR.items()}
b.STO = {k: _nb(v) for k, v in b.STO.items()}

if __name__ == "__main__":
    b.main(sys.argv[1])
