"""Carrousels (1080x1350) et stories (1080x1920) de la semaine du 14 au 20/12/2026 (lot automatique du 13/12).
ElevenLabs bloqué le 13/12 (abonnement : paiement échoué) → aucune voix : les 3 Reels Instagram prévus sont remplacés par des
carrousels à 10h00 (règle du lot), en plus du carrousel du vendredi. Habillages du lot du 30/11 réutilisés en alternance
(papier / Noël). Captures réelles du compte de démonstration dans le carrousel de la série métier (format test du 01/12).

 lun 14 10h · CONSEIL guidance · médium · « Vous pouvez regarder pour ma fille ? » · posture / éthique · premier contact
              par message privé, cliente qui demande pour une autre · citation de cliente · règle + à éviter / préférez + message · papier
 mer 16 10h · PROMO série « Pensé pour votre métier » · CARTOMANCIENNE · tirage écrit à distance · question · parcours en
              4 étapes sur captures réelles (finance, guidances, avis) · Noël
 ven 18 10h · CONSEIL thérapeutes · coach de vie · votre présentation en 4 phrases · visibilité · avant la réservation (future
              cliente qui découvre la page) · « Et si » / modèle à remplir · papier
 dim 20 10h · OFFRE guidance · énergéticienne · « Le 2 janvier, vous ne ferez plus ça » · contre-pied · 3 tâches + étiquette · Noël
Stories : calendrier de l'Avent J14 → J20 (12h30), offre de Noël (16h00), 20h00 = teaser (jours de post) ou question /
fonction / mot-clé THÉRAPEUTE (jours sans post).
Usage : python3 carrousels/gen_semaine_2026-12-14.py <dossier_sortie>
"""
import base64, importlib.util, pathlib, sys
P = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("base", P / "gen_semaine_2026-11-30.py"); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
mk, no, pa, st, avent, offre, teaser = b.mk, b.no, b.pa, b.st, b.avent, b.offre, b.teaser
KIT = P.parent / "kit" / "assets"
b.CSS += """
.cap{margin-top:34px;background:#F6F8FC;border-radius:26px;padding:16px;box-shadow:0 20px 50px rgba(0,0,0,.3)}
.cap img{display:block;width:100%;border-radius:14px}
.cap small{display:block;text-align:right;font-weight:700;font-size:22px;color:#64748B;margin-top:8px;letter-spacing:.06em}
.sy .cap small{font-size:28px}
"""
def cap(name):
    d = base64.b64encode(open(KIT / name, "rb").read()).decode()
    return f'<div class="cap"><img src="data:image/png;base64,{d}"><small>Compte de démonstration · données fictives</small></div>'

OF = '<div class="of">🎁 Jusqu’au 31 décembre : <b>1 an de GuidPilot pour 99 €</b>, payé une fois, après 14 jours d’essai sans carte. Lien en bio.</div>'
T1, T2, T3, T4 = 9, 8, 10, 8

b.CAR = {
 "lun-14_carrousel-pour-ma-fille": [
  pa("Phrase de cliente", f'<h1>{mk("« Vous pouvez regarder [pour ma fille ?] »")}</h1><p>Médium, tarologue, voyante : elle a 24 ans et n’est pas au courant. Votre réponse se prépare avant.</p>', 1, T1),
  pa("Ce qui se joue", f'<div class="q">{mk("« Elle ne saura pas que c’est moi qui ai demandé. »")}</div><p>La demande part d’une vraie inquiétude. Mais la personne concernée n’a rien demandé, et elle n’est pas là.</p>', 2, T1),
  pa("1 · Votre règle", f'<h2>{mk("Décidez-la [une fois, par écrit]")}</h2><p>Par exemple : « Je consulte uniquement pour la personne présente. »</p><p>Ou une autre règle. L’important : qu’elle existe avant le message.</p>', 3, T1),
  pa("2 · La porte ouverte", f'<h2>{mk("Proposez [une séance pour elle-même]")}</h2><p>Sur ce qu’elle vit, elle : son inquiétude, sa place, ce qui dépend d’elle.</p>', 4, T1),
  pa("3 · Le ton", f'<h2>{mk("Calme, [sans jugement]")}</h2><div class="no"><b>À éviter</b>{mk("« Non, ça ne se fait pas. »")}</div><div class="yes"><b>Préférez</b>{mk("« Je comprends votre inquiétude. Voici ce que je peux vous proposer. »")}</div>', 5, T1),
  pa("Le message", f'<h2>{mk("À [copier]")}</h2><div class="msg">Bonjour <u>[prénom]</u>,<br>je comprends votre inquiétude.<br>Je consulte uniquement pour la personne présente.<br>Je peux vous recevoir, vous&nbsp;: voici mon lien pour réserver.</div>', 6, T1),
  pa("Avant qu’elle réserve", f'<h2>{mk("Votre règle, [lue avant] la réservation")}</h2><p>Écrite une fois, elle évite la moitié des messages délicats.</p>', 7, T1,
     gp="Chaque prestation a son descriptif sur votre page de réservation, et vos conditions sont acceptées avant le paiement."),
  pa("À enregistrer", f'<h2>{mk("Ma réponse, [en 4 points]")}</h2><ul><li><i>✓</i>Une règle écrite, décidée avant</li><li><i>✓</i>Une séance proposée pour elle</li><li><i>✓</i>Un ton calme, sans jugement</li><li><i>✓</i>Ma règle visible sur ma page</li></ul>', 8, T1),
  pa("Et vous ?", f'<h1>{mk("On vous a déjà demandé [pour quelqu’un d’autre ?]")}</h1><p>Enregistrez ce post pour le jour où le message arrivera.</p>{OF}', 9, T1),
 ],
 "mer-16_carrousel-cartomancienne-tirage-a-distance": [
  no("no3", f'<div class="nk">Pensé pour votre métier</div><h1>{mk("Cartomancienne : votre tirage écrit à distance, [il arrive comment ?]")}</h1><p>Un e-mail ? Un message ? Une pièce jointe ? Le parcours en 4 étapes, sur de vrais écrans.</p>', 1, T2, 21),
  no("no1", f'<div class="bub"><small>Ce qu’elle vous écrit</small>{mk("« Je peux avoir un tirage écrit ? J’habite à Lyon. »")}</div><div class="ans"><b>Le parcours</b>Elle réserve, elle règle, vous écrivez, elle lit. Sans un message de plus.</div>', 2, T2, 22),
  no("no2", f'<div class="nk">Étape 1</div><h2>{mk("Elle choisit [sa prestation] sur votre page")}</h2><p>Tirage écrit, audio ou visio : chacun avec son tarif, sa durée et son délai.</p>', 3, T2, 23),
  no("no3", f'<div class="nk">Étape 2</div><h2>{mk("Elle règle [en réservant]")}</h2><p>Par carte ou PayPal. Vous le voyez sur votre tableau de bord.</p>{cap("finance.png")}', 4, T2, 24),
  no("no1", f'<div class="nk">Étape 3</div><h2>{mk("Votre tirage arrive [dans son espace]")}</h2><p>Écrit, audio, ou les deux. Elle est prévenue.</p>{cap("guid.png")}', 5, T2, 25),
  no("no2", f'<div class="nk">Étape 4</div><h2>{mk("Puis [son avis]")}</h2><p>Vous envoyez la demande après la prestation ; l’avis s’affiche sur votre page.</p>{cap("avis.png")}', 6, T2, 26),
  no("no3", f'<div class="nk">Offre de Noël</div><h2>{mk("Un outil pensé pour votre métier, [pas un agenda de plus]")}</h2><div class="tag"><div class="pr">99&nbsp;€</div><div class="old">au lieu de <s>348&nbsp;€</s> · 1 an, payé une fois</div><div class="li">Aucun prélèvement automatique</div></div>', 7, T2, 27),
  no("no1", f'<h1>{mk("Vos tirages à distance, [ils arrivent comment ?]")}</h1><p>Enregistrez ce post. 14 jours d’essai sans carte bancaire, puis 1 an pour 99 €.</p><div class="cta">guidpilot.fr/offre-fondatrice</div><div class="foot">Lien en bio · jusqu’au 31 décembre</div>', 8, T2, 28),
 ],
 "ven-18_carrousel-presentation-en-4-phrases": [
  pa("Modèle à remplir", f'<h1>{mk("Et si votre présentation tenait [en 4 phrases ?]")}</h1><p>Coach de vie, sophrologue, praticienne Reiki : pour votre page, votre bio ou votre carte.</p>', 1, T3),
  pa("Ce qu’on lit souvent", f'<div class="q">{mk("« Passionnée par l’accompagnement depuis toujours… »")}</div><p>La future cliente lit trois lignes, puis cherche : c’est pour moi ? Ça se passe comment ? Le modèle répond dans cet ordre.</p>', 2, T3),
  pa("Phrase 1 · Qui", f'<h2>{mk("Vous recevez [qui ?]")}</h2><div class="msg">J’accompagne <u>[pour qui : adultes, jeunes parents, indépendants…]</u> qui <u>[ce qu’elles vivent, avec leurs mots]</u>.</div>', 3, T3),
  pa("Phrase 2 · Comment", f'<h2>{mk("La séance, [concrètement]")}</h2><div class="msg">Une séance dure <u>[durée]</u>, <u>[au cabinet à … / en visio]</u>. Elle commence par <u>[le premier temps]</u>.</div>', 4, T3),
  pa("Phrase 3 · Votre façon", f'<h2>{mk("Ce qui [vous ressemble]")}</h2><div class="msg">Ma façon de travailler&nbsp;: <u>[2 ou 3 mots vrais : à l’écoute, concrète, sans jugement…]</u>.</div>', 5, T3),
  pa("Phrase 4 · La suite", f'<h2>{mk("La [prochaine étape]")}</h2><div class="msg">Pour un premier rendez-vous&nbsp;: <u>[votre lien de réservation]</u>. La durée et le tarif y sont indiqués.</div>', 6, T3),
  pa("Le piège", f'<h2>{mk("Décrivez la séance, [pas un résultat]")}</h2><div class="no"><b>À éviter</b>{mk("« Une transformation garantie en 3 séances. »")}</div><div class="yes"><b>Préférez</b>{mk("« Trois séances d’une heure, espacées de deux semaines. »")}</div>', 7, T3),
  pa("Où la mettre", f'<h2>{mk("À côté de [vos créneaux]")}</h2><p>Une présentation lue juste avant de réserver répond aux questions au bon moment.</p>', 8, T3,
     gp="Votre page publique réunit présentation, prestations avec durée et tarif, avis et réservation. Un seul lien à partager."),
  pa("À enregistrer", f'<h2>{mk("Mes [4 phrases]")}</h2><ul><li><i>1</i>Qui je reçois</li><li><i>2</i>Comment se passe la séance</li><li><i>3</i>Ma façon de travailler</li><li><i>4</i>Comment réserver</li></ul>', 9, T3),
  pa("Et vous ?", f'<h1>{mk("Votre présentation commence [par quelle phrase ?]")}</h1><p>Enregistrez ce post et remplissez-le ce week-end.</p>{OF}', 10, T3),
 ],
 "dim-20_carrousel-noel-le-2-janvier": [
  no("no3", f'<div class="nk">Offre de Noël</div><h1>{mk("Le 2 janvier, [vous ne ferez plus ça.]")}</h1><p>Énergéticienne, tarologue, voyante : trois tâches qui peuvent rester en 2026.</p>', 1, T4, 31),
  no("no2", f'<div class="bub"><small>Lundi, 21 h 40</small>{mk("« Mardi 14 h ? Ah non, plutôt jeudi… »")}</div><div class="ans"><b>Vous connaissez</b>Trois tâches qu’on garde par habitude. La 3e prend plus de temps qu’on ne croit.</div>', 2, T4, 32),
  no("no1", f'<div class="nk">Tâche 1</div><h2>{mk("Caler un créneau [en dix messages]")}</h2><p>Vos créneaux libres sont en ligne : elle réserve seule, même pendant que vous consultez.</p>', 3, T4, 33),
  no("no3", f'<div class="nk">Tâche 2</div><h2>{mk("Vérifier [un virement]")}</h2><p>Le règlement se fait en ligne au moment de réserver, par carte ou PayPal.</p>', 4, T4, 34),
  no("no2", f'<div class="nk">Tâche 3</div><h2>{mk("Faire une facture [à la main]")}</h2><p>Elle est numérotée automatiquement, et votre cliente la retrouve en PDF dans son espace.</p>', 5, T4, 35),
  no("no1", f'<div class="nk">Pour toute l’année</div><h2>{mk("Les trois, [pour 12 mois]")}</h2><div class="tag"><div class="pr">99&nbsp;€</div><div class="old">au lieu de <s>348&nbsp;€</s> · 1 an, payé une fois</div><div class="li">Aucun prélèvement automatique</div></div>', 6, T4, 36),
  no("no3", f'<div class="nk">Avant le 31 décembre</div><h2>{mk("Dans [l’ordre]")}</h2><p>1. Votre compte, sans carte bancaire.<br>2. Vos prestations et vos créneaux.<br>3. 99 €, payés une fois, quand vous êtes prête.</p>', 7, T4, 37),
  no("no2", f'<h1>{mk("Laquelle des trois [vous prend le plus de temps ?]")}</h1><p>Répondez en commentaire, et enregistrez ce post.</p><div class="cta">guidpilot.fr/offre-fondatrice</div><div class="foot">Lien en bio · jusqu’au 31 décembre</div>', 8, T4, 38),
 ],
}

def rep(cls, kicker, title, sub, reply, small, seed, size=104):
    return st(cls, f'<div class="nk">{kicker}</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">{reply}<small>{small}</small></div>', seed)

b.STO = {
 # lundi 14 — guidance
 "lun-14_1230_avent-j14": avent(14, "no2", "Jour 14 · guidance", "Une guidance écrite se lit [sur un téléphone]", "Des paragraphes de trois lignes, pas plus. Elle la relira jusqu’au bout."),
 "lun-14_1600_noel-17-jours": offre("no1", "Il reste [17 jours]", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 71),
 "lun-14_2000_teaser-pour-ma-fille": teaser("no3", "post", "« Vous pouvez regarder [pour ma fille ?] »", "La règle à écrire avant, et le message à copier.", 72),
 # mardi 15 — thérapeutes
 "mar-15_1230_avent-j15": avent(15, "no1", "Jour 15 · thérapeutes", "Un verre d’eau [à portée de main]", "Posé avant qu’elle arrive. Elle n’aura pas à le demander."),
 "mar-15_1600_noel-une-facture": offre("no2", "Votre année à 99 € [est facturée]", "Une facture pour votre comptabilité, comme tout achat professionnel. Payé une fois, jusqu’au 31 décembre.", 73, 104),
 "mar-15_2000_question-agenda-des-fetes": rep("no3", "Question du soir", "Votre agenda des fêtes : [ouvert ou fermé ?]", "Entre le 24 et le 1er, vous recevez ou vous coupez ?", "Répondez à cette story 💬", "Je lis toutes les réponses.", 74),
 # mercredi 16 — guidance
 "mer-16_1230_avent-j16": avent(16, "no2", "Jour 16 · guidance", "Une cliente à l’étranger ? [Écrivez le fuseau]", "« 14 h, heure de Paris » dans la confirmation de la visio. Personne ne se trompe d’heure."),
 "mer-16_1600_noel-vos-regles": offre("no3", "Vos prestations, vos tarifs, [vos horaires]", "C’est vous qui réglez tout. 1 an de GuidPilot pour 99 €, payé une fois, jusqu’au 31 décembre.", 75, 104),
 "mer-16_2000_teaser-cartomancienne": teaser("no1", "post", "Cartomancienne : votre tirage écrit, [il arrive comment ?]", "Le parcours en 4 étapes, sur de vrais écrans.", 76),
 # jeudi 17 — thérapeutes
 "jeu-17_1230_avent-j17": avent(17, "no1", "Jour 17 · thérapeutes", "Notez [l’heure de fin,] pas seulement le début", "Dans votre agenda. Vous saurez quand la pause commence vraiment."),
 "jeu-17_1600_noel-le-17": offre("no2", "Aujourd’hui, le 17 : [14 jours complets] avant le 31", "Un essai commencé ce soir finit le 31 décembre. Sans carte bancaire. Ensuite, 1 an pour 99 €.", 77, 96),
 "jeu-17_2000_fonction-relances": st("no3", f'<div class="nk">Une vraie fonction</div><h1 style="font-size:96px">{mk("Elle n’est pas revenue ? [Vous choisissez le délai]")}</h1>{cap("yt_relance_delai.png")}<p>30, 60, 90 jours ou sur mesure. Rien ne part sans votre accord.</p>', 78),
 # vendredi 18 — guidance (carrousel thérapeutes)
 "ven-18_1230_avent-j18": avent(18, "no2", "Jour 18 · guidance", "« Vous voyez quoi pour moi en 2027 ? » [hors séance]", "Gardez une phrase prête : « Prenons un vrai moment pour ça. » Et votre lien."),
 "ven-18_1600_noel-pas-d-abonnement": offre("no1", "Un seul paiement. [Rien à résilier.]", "99 € pour 12 mois, payé une fois. Aucun prélèvement automatique. Jusqu’au 31 décembre.", 79),
 "ven-18_2000_teaser-4-phrases": teaser("no3", "post", "Votre présentation [en 4 phrases]", "Le modèle à remplir ce week-end.", 80),
 # samedi 19 — thérapeutes
 "sam-19_1230_avent-j19": avent(19, "no1", "Jour 19 · thérapeutes", "Vérifiez votre adresse [sur la carte en ligne]", "Le bon numéro, le bon étage, le code. Elle arrivera à l’heure."),
 "sam-19_1600_noel-le-1er-janvier": offre("no2", "Le 1er janvier, [l’offre disparaît]", "Jusqu’au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois. Ensuite, elle n’est plus proposée.", 81, 104),
 "sam-19_2000_motcle-therapeute": rep("no3", "Sophrologue, Reiki, hypnose…", "Votre cabinet, [plus simple en 2027 ?]", "Réservation, paiement, factures et comptes rendus au même endroit.", "Répondez THÉRAPEUTE à cette story 💬", "Je vous envoie la présentation en message privé.", 82, 100),
 # dimanche 20 — guidance
 "dim-20_1230_avent-j20": avent(20, "no2", "Jour 20 · guidance", "Regardez [votre agenda de janvier]", "Où sont les trous ? Ouvrez des créneaux là où vous voulez recevoir."),
 "dim-20_1600_noel-demarrer": offre("no1", "Il reste [11 jours.] Démarrer = 3 choses", "Un e-mail, vos prestations, vos horaires. Puis 1 an pour 99 €, payé une fois, jusqu’au 31 décembre.", 83, 100),
 "dim-20_2000_teaser-le-2-janvier": teaser("no3", "post", "Le 2 janvier, [vous ne ferez plus ça.]", "Trois tâches qui peuvent rester en 2026.", 84),
}

def _nb(h):
    for a, c in ((" ?", "&nbsp;?"), (" !", "&nbsp;!"), (" :", "&nbsp;:"), (" ;", "&nbsp;;"), (" €", "&nbsp;€"), ("« ", "«&nbsp;"), (" »", "&nbsp;»")):
        h = h.replace(a, c)
    return h
b.CAR = {k: [_nb(x) for x in v] for k, v in b.CAR.items()}
b.STO = {k: _nb(v) for k, v in b.STO.items()}

if __name__ == "__main__":
    b.main(sys.argv[1])
