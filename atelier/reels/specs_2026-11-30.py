"""Reels Instagram (+ Shorts YouTube + Reels Facebook) et TikTok — semaine du 30/11 au 06/12/2026.
Lot lancé à la main par Normane le 29/11 : « des posts vraiment différents en termes d'images », toujours conseil + appel à
l'action vers l'offre jusqu'au 31 décembre, et quelques posts de Noël avec une musique d'ambiance de Noël.
→ gabarit V4 (reels/gen_v4.py) : nouvelles couleurs, nouvelles scènes illustrées, habillage Noël (neige + guirlande),
  musiques « noel » et « noel_doux » (musique/compose.py).

REELS 18h00 (tous finissent sur l'offre : pastille « 🎁 1 an pour 99 € », bandeau de mi-vidéo « 1 an pour 99 € · lien en bio »)
 lun 30 · CONSEIL guidance · retard en visio · pilier posture/limites · contexte : pendant, en visio · horloge + bulles
 mar 01 · CONSEIL thérapeutes · NOËL · vos vœux aux clientes en 3 lignes · pilier fidélisation · contexte : fêtes · message à copier
 mer 02 · PROMO guidance · NOËL · « 99 € payés une fois, et après ? » · étapes + barres + cadeau
 ven 04 · CONSEIL guidance · « un tirage pour 2027 ? » : créer la prestation de saison · pilier argent/offre · fiche de prestation
 dim 06 · CONSEIL guidance · NOËL · « avant le 31 ? » : fixer une date limite de commande · pilier organisation · calendrier
TIKTOK (14, neutres : aucun mot interdit, aucune mention de l'offre ni de prix, fin sur une question)
 10h conseils : fin de séance qui déborde · vous devez annuler · 10 minutes entre deux séances · nom des séances ·
                venir accompagnée · elle arrive en avance · créneau demandé puis silence
 18h démos : audio dans l'espace · disponibilités réglées une fois · avis sur la page · facture retrouvée seule ·
             carte cadeau (Noël, déjà montrée le 03/11) · encaissé ce mois-ci · une prestation par format
Usage : python3 reels/specs_2026-11-30.py check | texts | <clé> <voix.wav>
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_tiktok_v3 as v3
import gen_v4 as v4

G = lambda a, b: f'{a} <span style="color:#E9C46A">{b}</span>'
OFFRE = "1 an pour 99 € · <span>lien en bio</span>"
FIN = {"pill": "🎁 1 an pour 99 €", "sub": "Jusqu'au 31 décembre · guidpilot.fr"}
FIN_SAY = "Jusqu'au trente et un décembre : un an de Guide Pilote pour quatre-vingt-dix-neuf euros. Lien en bio."
TAGS = " #pourtoi #praticien"

REELS = {
"lun": {"slug": "lun-30_reel-retard-en-visio", "music": "elan", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "nuit", "title": "Visio à 14:00. Elle se connecte [à 14:20.]", "size": 122, "top": 430,
   "sub": "Vous faites quoi ?", "subt": 2.2, "subtop": 1090,
   "say": "Visio à quatorze heures. Elle se connecte à quatorze heures vingt. Vous faites quoi ?"},
  {"k": "clock", "bg": "sable", "title": "Décider sur le moment, [c'est trop tard]", "size": 84, "a": "14:00", "b": "14:20", "pill": "20 min de retard", "y": 640, "swap": 1.0,
   "say": "Décider sur le moment, c'est déjà trop tard."},
  {"k": "num", "bg": "sauge", "n": "1", "title": "Écrivez [votre règle]", "size": 112, "sub": "« Au-delà de 15 minutes, la séance est écourtée ou reportée. »",
   "say": "Un : écrivez votre règle. Au-delà de quinze minutes, la séance est écourtée, ou reportée."},
  {"k": "chat", "bg": "nuit", "title": "Le jour J, [une phrase calme]", "y": 620,
   "items": [("in", "Désolée, je suis là&nbsp;!"), ("out", "Bonjour&nbsp;! Il nous reste 40&nbsp;minutes, on en profite.")],
   "say": "Deux : le jour J, une phrase calme. Il nous reste quarante minutes, on en profite."},
  {"k": "notifs", "bg": "creme", "title": "Dans GuidPilot, [tout part avant]", "size": 80, "clock": "18:00", "date": "dimanche 29 novembre",
   "items": [("✓", "GuidPilot", "Conditions acceptées", "Au moment de la réservation"),
             ("⏰", "E-mail · GuidPilot", "Rappel : votre séance demain", "Avec le lien de la visio")],
   "say": "Dans Guide Pilote, vos conditions sont acceptées à la réservation, et le rappel part la veille, avec le lien."},
  {"k": "endad", "bg": "marine", "title": G("Les retards, vous les gérez", "comment&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mar": {"slug": "mar-01_reel-noel-voeux-clientes", "music": "noel", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "sapin", "title": "Vos vœux à vos clientes : [3 lignes,] pas une de plus.", "size": 112, "top": 430,
   "sub": "Et surtout, rien à vendre.", "subt": 2.4, "subtop": 1130,
   "say": "Vos vœux à vos clientes : trois lignes, pas une de plus. Et surtout, rien à vendre."},
  {"k": "num", "bg": "rouge", "n": "1", "title": "Son [prénom]", "size": 130, "sub": "Pas « Chères clientes ».",
   "say": "Un : son prénom. Pas un message envoyé à tout le monde."},
  {"k": "num", "bg": "neige", "n": "2", "title": "Un [souvenir] de l'année", "size": 112, "sub": "Sa première séance, par exemple.",
   "say": "Deux : un souvenir de l'année. Sa première séance, par exemple."},
  {"k": "num", "bg": "or", "n": "3", "title": "Un [souhait] sincère", "size": 118, "sub": "Sans code promo.",
   "say": "Trois : un souhait sincère. Sans code promo."},
  {"k": "note", "bg": "sapin", "title": "Dans GuidPilot, [sa fiche s'en souvient]", "size": 80, "y": 620, "head": "Message prêt à copier",
   "lines": ["Bonjour Élodie,", "je repense à notre première séance, en mars.", "Je vous souhaite une année douce.", "À bientôt, si le cœur vous en dit."],
   "say": "Dans Guide Pilote, la fiche de chaque cliente garde l'historique de ses séances : le souvenir est déjà là."},
  {"k": "endad", "bg": "rouge", "title": G("Vos vœux, vous les envoyez", "quand&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mer": {"slug": "mer-02_reel-noel-paye-une-fois", "music": "noel_doux", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "rouge", "title": "99~€. Payés [une seule fois.]", "size": 140, "top": 430,
   "sub": "Et après ? Rien ne se prélève.", "subt": 1.9, "subtop": 1020,
   "say": "Quatre-vingt-dix-neuf euros, payés une seule fois. Et après ? Rien ne se prélève."},
  {"k": "steps", "bg": "neige", "title": "Tarologue, voyante, médium : [3 étapes]", "size": 78, "y": 640, "gap": 220,
   "items": [("1", "14 jours d'essai", "Sans carte bancaire"), ("2", "Un seul paiement de 99&nbsp;€", "Avant le 31 décembre"), ("3", "12 mois d'accès", "Toutes les fonctions")],
   "say": "D'abord, quatorze jours d'essai, sans carte bancaire. Ensuite, un seul paiement, avant le trente et un décembre. Et vous avez douze mois d'accès."},
  {"k": "bars", "bg": "sapin", "title": "Au mois, sur un an : [348~€]", "size": 84, "y": 620,
   "items": [("29&nbsp;€ par mois × 12", "348&nbsp;€", 100, "#F8FAFC", "#0F172A"), ("Offre de Noël, payée une fois", "99&nbsp;€", 44, "#E9C46A", "#0F172A")],
   "say": "Au mois, c'est vingt-neuf euros, soit trois cent quarante-huit sur un an."},
  {"k": "lock", "bg": "marine", "title": "Dans un an, [vous choisissez]", "size": 92, "card": "Aucun prélèvement automatique", "note": "Renouveler, passer au mensuel, ou arrêter.",
   "say": "Dans un an, aucun prélèvement automatique. Vous renouvelez, vous passez au mensuel, ou vous arrêtez."},
  {"k": "gift", "bg": "rouge", "title": "Le cadeau que vous faites [à votre activité]", "size": 80, "y": 720, "big": "1 an", "small": "99&nbsp;€", "boxc": "#0F3D2E", "lidc": "#14532D",
   "say": "Un an de Guide Pilote : le cadeau que vous faites à votre activité."},
  {"k": "endad", "bg": "sapin", "title": G("Votre activité,", "équipée pour 2027."), **FIN, "say": "Jusqu'au trente et un décembre. Lien en bio."},
 ]},

"ven": {"slug": "ven-04_reel-tirage-pour-2027", "music": "pilote", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "or", "title": "«~Vous faites un tirage [pour 2027~?~»]", "size": 124, "top": 430,
   "sub": "La question revient chaque décembre.", "subt": 2.0, "subtop": 1090,
   "say": "« Vous faites un tirage pour deux mille vingt-sept ? » La question revient chaque décembre."},
  {"k": "words", "bg": "nuit", "title": "Créez [une prestation] rien que pour ça.", "size": 124, "top": 500,
   "say": "Créez une prestation, rien que pour ça."},
  {"k": "ticket", "bg": "sable", "title": "Tout est [écrit d'avance]", "y": 600, "kicker": "Nouvelle prestation", "head": "Guidance de l'année",
   "items": [("Format", "Écrit, vocal ou visio"), ("Tarif", "Affiché"), ("Délai", "Sous 5 jours"), ("Places", "10 en décembre")],
   "say": "Un nom clair. Un format : écrit, vocal, ou visio. Un tarif affiché. Un délai. Et un nombre de places."},
  {"k": "words", "bg": "sauge", "title": "Fini, les [«~c'est combien~?~»] en message privé.", "size": 108, "top": 500,
   "say": "Fini, les « c'est combien ? » en message privé."},
  {"k": "notifs", "bg": "creme", "title": "Dans GuidPilot, [elle réserve seule]", "size": 80, "clock": "21:07", "date": "vendredi 4 décembre",
   "items": [("✓", "GuidPilot", "Nouvelle réservation", "Guidance de l'année · réglée en ligne"),
             ("✎", "À préparer", "Livraison dans son espace", "Écrit ou audio")],
   "say": "Dans Guide Pilote, vous l'ajoutez à vos prestations : elle réserve, elle règle, et sa guidance l'attend dans son espace."},
  {"k": "endad", "bg": "marine", "title": G("Votre guidance de l'année,", "elle est prête&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"dim": {"slug": "dim-06_reel-noel-avant-le-31", "music": "noel", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "nuit", "title": "«~Je peux avoir ma guidance [avant le 31~?~»]", "size": 116, "top": 430,
   "sub": "Fin décembre, tout le monde la veut.", "subt": 2.2, "subtop": 1130,
   "say": "« Je peux avoir ma guidance avant le trente et un ? » Fin décembre, tout le monde la veut."},
  {"k": "cal", "bg": "rouge", "title": "Fixez [votre date limite]", "y": 520, "day": 20, "off": 20, "tag": "Commandes", "ring": 1.2,
   "say": "Un : fixez une date limite de commande. Le vingt, par exemple."},
  {"k": "num", "bg": "neige", "n": "2", "title": "Écrivez-la [partout]", "size": 116, "sub": "Bio, story, page de réservation.",
   "say": "Deux : écrivez-la partout. En bio, en story, sur votre page."},
  {"k": "chat", "bg": "sapin", "title": "Après, proposez [janvier]", "y": 600,
   "items": [("in", "Je peux l'avoir avant le 31&nbsp;?"), ("out", "Décembre est complet. Je vous propose le 5&nbsp;janvier, voici le lien.")],
   "say": "Trois : après cette date, proposez janvier, avec votre lien."},
  {"k": "tiles", "bg": "marine", "title": "Dans [GuidPilot]",
   "items": [("📅", "Seulement vos créneaux ouverts"), ("🔗", "Un lien de réservation"), ("💳", "Réglé à la commande"), ("✉️", "Confirmation envoyée seule")],
   "say": "Dans Guide Pilote, vos clientes ne voient que les créneaux que vous ouvrez."},
  {"k": "endad", "bg": "nuit", "title": G("Votre date limite,", "c'est quand&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},
}

C, D = "Praticien : ", "Comment gagner du temps avec GuidPilot : "
def tt(day, hour, slug, music, cap, scenes, **kw):
    d = "2026-11-30" if day == 30 else f"2026-12-{day:02d}"
    return {"slug": f"tt-{d}_{slug}", "music": music, "file": f"{day:02d}-{hour}h_{slug}.mp4", "date": f"{d}T{hour}:00:00",
            "caption": cap + TAGS, "scenes": scenes, **kw}

TT = {
# ---------- lundi 30/11 ----------
"c30": tt(30, 10, "seance-qui-deborde", "lofi", C + "la séance devait finir à 15 h, il est 15 h 25. Trois phrases pour conclure à l'heure.", [
  {"k": "hook", "bg": "nuit", "title": "La séance devait finir [à 15:00.]", "size": 124, "top": 430, "sub": "Il est 15:25. Elle parle encore.", "subt": 2.0, "subtop": 1080,
   "say": "La séance devait finir à quinze heures. Il est quinze heures vingt-cinq, et elle parle encore."},
  {"k": "clock", "bg": "sable", "title": "25 minutes [offertes]", "a": "15:00", "b": "15:25", "pill": "+ 25 min", "y": 620, "swap": .8,
   "say": "Vingt-cinq minutes offertes. À chaque fois."},
  {"k": "num", "bg": "sauge", "n": "1", "title": "Annoncez [la fin]", "size": 120, "sub": "« Il nous reste dix minutes. »", "say": "Un : annoncez la fin, dix minutes avant."},
  {"k": "num", "bg": "or", "n": "2", "title": "Résumez [en une phrase]", "size": 112, "say": "Deux : résumez la séance en une phrase."},
  {"k": "num", "bg": "bleu", "n": "3", "title": "Proposez [la suite]", "size": 120, "sub": "« On en reparle la prochaine fois. »", "say": "Trois : proposez d'en reparler la prochaine fois."},
  {"k": "end", "bg": "marine", "title": G("Vos séances finissent", "à l'heure&nbsp;?"), "say": "Et vous, vos séances finissent à l'heure ?"},
 ]),
"d30": tt(30, 18, "audio-dans-son-espace", "aube", D + "le message audio que votre cliente retrouve dans son espace.", [
  {"k": "hook", "bg": "sauge", "title": "«~Vous pouvez me [renvoyer l'audio~?~»]", "size": 120, "top": 430, "sub": "Il est tout en haut de la conversation.", "subt": 1.9, "subtop": 1100,
   "say": "« Vous pouvez me renvoyer l'audio ? » Il est quelque part, tout en haut de la conversation."},
  {"k": "chat", "bg": "nuit", "title": "Trois semaines [plus tard]", "y": 600,
   "items": [("in", "Je ne retrouve plus votre message vocal…"), ("out", "Je le cherche et je vous le renvoie.")],
   "say": "Trois semaines plus tard, vous le cherchez encore."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [il l'attend]", "size": 84, "clock": "17:12", "date": "lundi 30 novembre",
   "items": [("▶", "Espace client", "Votre audio est disponible", "À réécouter quand vous voulez"), ("✎", "Espace client", "Avec le résumé écrit", "Au même endroit")],
   "say": "Avec GuidPilot, vous déposez votre audio, ou votre texte, dans l'espace privé de votre cliente. Elle le réécoute quand elle veut."},
  {"k": "end", "bg": "marine", "title": G("Vos audios,", "ils sont rangés où&nbsp;?"), "say": "Et vos audios, ils sont rangés où ?"},
 ]),
# ---------- mardi 01/12 ----------
"c01": tt(1, 10, "vous-devez-annuler", "cocon", C + "c'est vous qui devez annuler une séance ? Le message en 4 lignes.", [
  {"k": "hook", "bg": "bleu", "title": "Cette fois, c'est [vous] qui annulez.", "size": 128, "top": 430, "sub": "Le message compte plus que l'excuse.", "subt": 1.8, "subtop": 1090,
   "say": "Cette fois, c'est vous qui devez annuler. Le message compte plus que l'excuse."},
  {"k": "words", "bg": "sable", "title": "Pas de [longue justification.]", "size": 136, "top": 520, "say": "Pas de longue justification."},
  {"k": "note", "bg": "nuit", "title": "Tôt, [avec deux dates]", "y": 580, "head": "Message prêt à copier",
   "lines": ["Bonjour Julie,", "je dois reporter notre séance de jeudi.", "Je vous propose vendredi 10&nbsp;h ou lundi 14&nbsp;h.", "Merci de votre compréhension."],
   "say": "Prévenez tôt. Proposez tout de suite deux nouvelles dates. Et remerciez-la."},
  {"k": "words", "bg": "sauge", "title": "Deux dates : [elle reste.]", "size": 140, "top": 520, "say": "Avec deux dates, elle n'a pas à tout recommencer."},
  {"k": "end", "bg": "marine", "title": G("Ça vous est", "déjà arrivé&nbsp;?"), "say": "Ça vous est déjà arrivé ?"},
 ]),
"d01": tt(1, 18, "disponibilites-reglees-une-fois", "pilote", D + "vos disponibilités réglées une seule fois.", [
  {"k": "hook", "bg": "or", "title": "«~Vous êtes dispo [quand~?~»]", "size": 140, "top": 450, "sub": "La question que vous n'écrivez plus.", "subt": 1.4, "subtop": 1000,
   "say": "« Vous êtes dispo quand ? » La question à laquelle vous ne répondez plus."},
  {"k": "ticket", "bg": "nuit", "title": "Réglées [une fois]", "y": 580, "kicker": "Paramètres", "head": "Mes disponibilités",
   "items": [("Mardi", "10 h – 18 h"), ("Jeudi", "14 h – 20 h"), ("Samedi", "9 h – 13 h")],
   "say": "Avec GuidPilot, vous réglez vos jours et vos heures une seule fois."},
  {"k": "notifs", "bg": "sauge", "title": "Elle choisit [un créneau libre]", "size": 84, "clock": "22:16", "date": "mardi 1 décembre",
   "items": [("✓", "GuidPilot", "Nouvelle réservation", "Jeudi 16:00 · séance d'une heure")],
   "say": "Votre cliente ne voit que les créneaux libres. Elle choisit, et c'est réservé."},
  {"k": "end", "bg": "marine", "title": G("Vos horaires, vos clientes", "les connaissent&nbsp;?"), "say": "Vos horaires, vos clientes les connaissent ?"},
 ]),
# ---------- mercredi 02/12 ----------
"c02": tt(2, 10, "dix-minutes-entre-deux-seances", "aube", C + "deux clientes à la suite ? Gardez 10 minutes entre deux séances.", [
  {"k": "hook", "bg": "or", "title": "Deux clientes à la suite. [Zéro minute] entre les deux.", "size": 116, "top": 430,
   "say": "Deux clientes à la suite. Zéro minute entre les deux."},
  {"k": "ticket", "bg": "nuit", "title": "Gardez [10 minutes]", "y": 580, "kicker": "Entre deux séances", "head": "Mes 10 minutes",
   "items": [("Aérer", "2 min"), ("Noter l'essentiel", "3 min"), ("Souffler", "2 min"), ("Relire la fiche suivante", "3 min")],
   "say": "Gardez dix minutes. Pour aérer, noter l'essentiel, souffler, et relire la fiche de la suivante."},
  {"k": "words", "bg": "sauge", "title": "La deuxième mérite [la même attention.]", "size": 120, "top": 500, "say": "La deuxième cliente mérite la même attention que la première."},
  {"k": "end", "bg": "marine", "title": G("Combien de minutes", "entre vos séances&nbsp;?"), "say": "Et vous, combien de minutes entre vos séances ?"},
 ]),
"d02": tt(2, 18, "avis-sur-votre-page", "elan", D + "vos avis affichés sur votre page, à côté de vos créneaux.", [
  {"k": "hook", "bg": "nuit", "title": "Elle hésite. Elle cherche [ce qu'on dit de vous.]", "size": 118, "top": 430,
   "say": "Elle hésite à réserver. Alors elle cherche ce que les autres disent de vous."},
  {"k": "words", "bg": "sable", "title": "Une capture en story~? [Vite oubliée.]", "size": 126, "top": 500, "say": "Une capture d'écran en story, c'est vite oublié."},
  {"k": "tiles", "bg": "marine", "title": "Sur [votre page]",
   "items": [("★", "Vos avis, regroupés"), ("📅", "Vos créneaux"), ("🏷️", "Vos prestations"), ("🔗", "Un seul lien")],
   "say": "Avec GuidPilot, les avis que vous recevez s'affichent sur votre page, juste à côté de vos créneaux."},
  {"k": "end", "bg": "marine", "title": G("Vos avis,", "on les trouve où&nbsp;?"), "say": "Et vos avis, on les trouve où ?"},
 ]),
# ---------- jeudi 03/12 ----------
"c03": tt(3, 10, "nom-de-vos-seances", "pilote", C + "le nom de votre séance, votre cliente le comprend ? Clair avant d'être joli.", [
  {"k": "hook", "bg": "sauge", "title": "Le nom de votre séance, [elle le comprend~?]", "size": 122, "top": 430, "sub": "Clair avant d'être joli.", "subt": 2.0, "subtop": 1100,
   "say": "Le nom de votre séance, votre cliente le comprend ? Clair avant d'être joli."},
  {"k": "chat", "bg": "sable", "title": "Elle lit, [elle hésite]", "y": 600,
   "items": [("in", "<small>Sur votre page</small>«&nbsp;Voyage intérieur · 1&nbsp;h&nbsp;»"), ("out", "C'est quoi, exactement&nbsp;?")],
   "say": "Un nom poétique fait rêver. Mais il fait aussi hésiter."},
  {"k": "ticket", "bg": "nuit", "title": "Un nom simple, [3 précisions]", "y": 620, "kicker": "Un nom clair", "head": "Séance découverte",
   "items": [("Pour qui", "Première venue"), ("Durée", "1 h"), ("Format", "Sur place ou en visio")],
   "say": "Préférez un nom simple, puis trois précisions : pour qui, la durée, le format."},
  {"k": "end", "bg": "marine", "title": G("Vos séances s'appellent", "comment&nbsp;?"), "say": "Et vos séances, elles s'appellent comment ?"},
 ]),
"d03": tt(3, 18, "facture-retrouvee-seule", "lofi", D + "votre cliente retrouve sa facture seule, en PDF.", [
  {"k": "hook", "bg": "bleu", "title": "«~Il me faudrait [la facture de mars.~»]", "size": 122, "top": 430, "sub": "Vous ouvrez quel dossier ?", "subt": 1.8, "subtop": 1100,
   "say": "« Il me faudrait la facture de mars. » Vous ouvrez quel dossier ?"},
  {"k": "steps", "bg": "sable", "title": "[Avant]", "size": 110, "y": 560, "gap": 200,
   "items": [("1", "Chercher le fichier", ""), ("2", "Vérifier le numéro", ""), ("3", "L'envoyer par e-mail", "")],
   "say": "Avant : chercher le fichier, vérifier le numéro, l'envoyer par e-mail."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [elle l'a déjà]", "size": 84, "clock": "08:52", "date": "jeudi 3 décembre",
   "items": [("€", "Espace client", "Facture de mars", "PDF à télécharger"), ("✓", "GuidPilot", "Numérotée automatiquement", "Rien à refaire")],
   "say": "Avec GuidPilot, chaque facture est numérotée automatiquement, et votre cliente la retrouve en PDF dans son espace."},
  {"k": "end", "bg": "marine", "title": G("On vous redemande souvent", "une facture&nbsp;?"), "say": "Et vous, on vous redemande souvent une facture ?"},
 ]),
# ---------- vendredi 04/12 ----------
"c04": tt(4, 10, "venir-accompagnee", "elan", C + "« Je peux venir avec une amie ? » Trois questions à trancher avant le jour J.", [
  {"k": "hook", "bg": "nuit", "title": "«~Je peux venir [avec une amie~?~»]", "size": 126, "top": 430, "sub": "Répondez avant le jour J.", "subt": 1.8, "subtop": 1080,
   "say": "« Je peux venir avec une amie ? » Répondez avant le jour J, pas sur le pas de la porte."},
  {"k": "steps", "bg": "sable", "title": "[3 questions] à trancher", "y": 600, "gap": 200,
   "items": [("1", "Elle attend, ou elle assiste&nbsp;?", ""), ("2", "Le tarif change&nbsp;?", ""), ("3", "La durée change&nbsp;?", "")],
   "say": "Trois questions à trancher. Elle attend, ou elle assiste ? Le tarif change ? Et la durée ?"},
  {"k": "words", "bg": "or", "title": "Votre règle, [écrite une fois.]", "size": 136, "top": 500, "say": "Écrivez votre règle une fois. Vous n'aurez plus à improviser."},
  {"k": "end", "bg": "marine", "title": G("Chez vous,", "c'est oui ou non&nbsp;?"), "say": "Chez vous, c'est oui, ou c'est non ?"},
 ]),
"d04": tt(4, 18, "carte-cadeau", "noel", D + "la carte cadeau achetée depuis votre page.", [
  {"k": "hook", "bg": "rouge", "title": "«~Je cherche un cadeau [pour ma sœur.~»]", "size": 120, "top": 430, "sub": "Et si c'était une de vos séances ?", "subt": 1.9, "subtop": 1110,
   "say": "« Je cherche un cadeau pour ma sœur. » Et si c'était une de vos séances ?"},
  {"k": "gift", "bg": "sapin", "title": "Une [carte cadeau]", "size": 96, "y": 700, "big": "1 séance", "small": "à offrir", "open": .9,
   "say": "Avec GuidPilot, vous proposez une carte cadeau : une séance précise, ou un montant libre."},
  {"k": "steps", "bg": "neige", "title": "En [3 temps]", "size": 110, "y": 560, "gap": 200,
   "items": [("1", "Achetée depuis votre page", ""), ("2", "Payée en ligne", ""), ("3", "Le code arrive par e-mail", "")],
   "say": "Elle est achetée depuis votre page, payée en ligne, et le code arrive par e-mail."},
  {"k": "end", "bg": "nuit", "title": G("Vous proposez", "des cartes cadeaux&nbsp;?"), "say": "Et vous, vous proposez des cartes cadeaux ?"},
 ], decor="noel"),
# ---------- samedi 05/12 ----------
"c05": tt(5, 10, "elle-arrive-en-avance", "lofi", C + "elle sonne 20 minutes en avance et vous êtes en séance. La réponse s'écrit avant.", [
  {"k": "hook", "bg": "bleu", "title": "Elle sonne [20 minutes en avance.]", "size": 122, "top": 430, "sub": "Vous êtes encore en séance.", "subt": 1.8, "subtop": 1080,
   "say": "Elle sonne avec vingt minutes d'avance. Et vous êtes encore en séance."},
  {"k": "clock", "bg": "nuit", "title": "Rendez-vous [à 10:00]", "a": "10:00", "b": "09:40", "pill": "20 min d'avance", "y": 620, "swap": 1.3,
   "say": "Son rendez-vous est à dix heures. Il est neuf heures quarante."},
  {"k": "note", "bg": "sauge", "title": "Ça s'écrit [avant]", "y": 580, "head": "Dans votre confirmation",
   "lines": ["Merci d'arriver à l'heure exacte&nbsp;:", "je reçois sans salle d'attente.", "Un café se trouve juste en face."],
   "say": "La réponse s'écrit avant. Dans votre message de confirmation, précisez l'heure d'arrivée, et où patienter."},
  {"k": "end", "bg": "marine", "title": G("Vous avez où", "faire patienter&nbsp;?"), "say": "Et vous, vous avez un endroit où faire patienter ?"},
 ]),
"d05": tt(5, 18, "encaisse-ce-mois-ci", "aube", D + "ce que vous avez encaissé ce mois-ci, sans tableur.", [
  {"k": "hook", "bg": "sable", "title": "Fin du mois. [Vous avez encaissé combien~?]", "size": 116, "top": 430, "sub": "Sans ouvrir de tableur.", "subt": 2.0, "subtop": 1110,
   "say": "Fin du mois. Vous avez encaissé combien ? Sans ouvrir de tableur."},
  {"k": "words", "bg": "nuit", "title": "Relevé, carnet, messages : [trois endroits.]", "size": 116, "top": 500, "say": "Le relevé, le carnet, les messages : trois endroits à recouper."},
  {"k": "bars", "bg": "sauge", "title": "Sur [votre tableau de bord]", "size": 84, "y": 640,
   "items": [("Ce mois-ci", "Encaissé", 100, "#0F3D2E", "#FFFFFF"), ("En attente", "À encaisser", 62, "#E9C46A", "#0F172A")],
   "say": "Avec GuidPilot, votre tableau de bord affiche ce qui est encaissé ce mois-ci, et ce qui reste à encaisser."},
  {"k": "end", "bg": "marine", "title": G("Vous le savez", "au jour le jour&nbsp;?"), "say": "Vous, vous le savez au jour le jour ?"},
 ]),
# ---------- dimanche 06/12 ----------
"c06": tt(6, 10, "creneau-demande-puis-silence", "cocon", C + "elle demande un créneau, puis plus rien. Donnez une limite dès votre réponse.", [
  {"k": "hook", "bg": "sable", "title": "Elle demande un créneau. [Puis plus rien.]", "size": 122, "top": 430, "sub": "Vous le gardez combien de temps ?", "subt": 2.2, "subtop": 1100,
   "say": "Elle demande un créneau. Vous répondez. Puis plus rien. Vous le gardez combien de temps ?"},
  {"k": "chat", "bg": "nuit", "title": "Une limite, [dès la réponse]", "y": 600,
   "items": [("in", "Vous auriez une place jeudi&nbsp;?"), ("out", "Oui, jeudi 15&nbsp;h. Je vous le garde jusqu'à demain midi.")],
   "say": "Donnez une limite, dès votre réponse : je vous le garde jusqu'à demain midi."},
  {"k": "words", "bg": "or", "title": "Passé ce délai, [il se libère.]", "size": 136, "top": 500, "say": "Passé ce délai, le créneau se libère. Sans relance, sans reproche."},
  {"k": "end", "bg": "marine", "title": G("Vous relancez,", "ou vous libérez&nbsp;?"), "say": "Vous, vous relancez, ou vous libérez ?"},
 ]),
"d06": tt(6, 18, "une-prestation-par-format", "elan", D + "une prestation par format, chacune avec sa durée.", [
  {"k": "hook", "bg": "or", "title": "Sur place, en visio, par écrit : [tout dans la même fiche~?]", "size": 108, "top": 430,
   "say": "Sur place, en visio, par écrit : tout dans la même fiche ? Votre cliente ne sait plus quoi choisir."},
  {"k": "tiles", "bg": "marine", "title": "Une prestation [par format]", "size": 84,
   "items": [("🏠", "Sur place"), ("🎥", "En visio"), ("✎", "Par écrit"), ("🎧", "En audio")],
   "say": "Avec GuidPilot, vous créez une prestation par format : sur place, en visio, par écrit, ou en audio."},
  {"k": "ticket", "bg": "sable", "title": "Chacune [sa fiche]", "y": 580, "kicker": "Prestation", "head": "Séance en visio",
   "items": [("Durée", "45 min"), ("Tarif", "Affiché"), ("Lien", "Envoyé automatiquement")],
   "say": "Chacune a sa durée et son tarif. Et pour la visio, le lien part tout seul."},
  {"k": "end", "bg": "marine", "title": G("Vous proposez", "combien de formats&nbsp;?"), "say": "Vous, vous proposez combien de formats ?"},
 ]),
}

ALL = {**REELS, **TT}

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "check":
        for k, s in TT.items():
            blob = (str(s)).lower(); bad = [w for w in v3.INTERDITS + ["99", "noël", "offre", "gratuit"] if w in blob]
            print(k, bad or "ok")
    elif a == "texts":
        out = {k: " ".join(sc["say"] for sc in s["scenes"]) for k, s in ALL.items()}
        print(json.dumps(out, ensure_ascii=False, indent=1)); print(sum(len(v) for v in out.values()), "caractères")
    else:
        v4.build(ALL[a], sys.argv[2])
