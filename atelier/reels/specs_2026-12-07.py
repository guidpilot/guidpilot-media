"""Reels Instagram / Shorts YouTube / Reels Facebook et TikTok — semaine du 07 au 13/12/2026.
Lot lancé à la main par Normane le 06/12 : « toujours dans la thématique de Noël, avec du conseil, l'invitation en appel à
l'action et aussi des démos pour TikTok, YouTube, Instagram et Facebook ».
Test Instagram en cours (décision du 01/12) : 4 posts Instagram cette semaine, dont UNE démo en capture réelle sans habillage.

VIDÉOS 18h00 (toutes finissent sur l'offre : pastille « 🎁 1 an pour 99 € », bandeau de mi-vidéo « 1 an pour 99 € · lien en bio »)
 lun 07 · Instagram + Short + Facebook · CONSEIL thérapeutes · NOËL · « Je verrai après les fêtes. » · relation cliente ·
          contexte : cliente indécise, avant réservation · citation + bulles + message à copier
 mar 08 · Short + Facebook · DÉMO thérapeutes · demander un avis en décembre · visibilité · capture Avis
 mer 09 · Instagram + Short + Facebook · DÉMO guidance, captures réelles sans habillage · relances des clientes non revenues ·
          fidélisation · contexte : avant les fêtes
 sam 12 · Short + Facebook · DÉMO guidance · « ma guidance de mars » : tout est rangé · suivi · capture Guidances
 dim 13 · Instagram + Short + Facebook · OFFRE guidance · NOËL · « la vraie date, c'est le 17 » (14 jours d'essai avant le 31)
TIKTOK (14, neutres : aucun mot interdit, aucune mention de l'offre ni de prix, fin sur une question)
 10h conseils : deux cases vides en décembre · elle vous offre un cadeau · confirmer janvier avant de partir ·
                elle vous recommande · un créneau dimanche ? · deux annulations le même matin · dix questions pour trente minutes
 18h démos : forfait de séances · panier moyen · tableau de bord du matin · réglé à la réservation · un lien en bio ·
             confirmation et rappel · elle réserve pendant les fêtes (habillage et musique de saison)
Usage : python3 reels/specs_2026-12-07.py check | texts | <clé> <voix.wav>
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
"lun": {"slug": "lun-07_reel-noel-apres-les-fetes", "music": "noel_doux", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "rouge", "title": "«~Je verrai [après les fêtes.~»]", "size": 132, "top": 430,
   "sub": "En décembre, vous l'entendez chaque semaine.", "subt": 1.8, "subtop": 1040,
   "say": "« Je verrai après les fêtes. » En décembre, vous l'entendez chaque semaine."},
  {"k": "chat", "bg": "neige", "title": "«~D'accord~» tout court, [et elle oublie]", "size": 80, "y": 640,
   "items": [("in", "Je verrai après les fêtes."), ("out", "D'accord, à bientôt&nbsp;!")],
   "say": "Si vous répondez juste « d'accord », en janvier, elle aura oublié."},
  {"k": "num", "bg": "sapin", "n": "1", "title": "Dites [oui]", "size": 130, "sub": "« Bien sûr, c'est une période chargée. »",
   "say": "Un : dites oui. Décembre est chargé pour tout le monde."},
  {"k": "num", "bg": "or", "n": "2", "title": "Proposez [deux dates] en janvier", "size": 108,
   "say": "Deux : proposez deux dates en janvier."},
  {"k": "note", "bg": "nuit", "title": "Et laissez [votre lien]", "size": 88, "y": 600, "head": "Message prêt à copier",
   "lines": ["Bien sûr, Claire.", "J'ai le mardi 12 ou le jeudi 14&nbsp;janvier.", "Voici le lien pour choisir.", "Belles fêtes&nbsp;!"],
   "say": "Trois : laissez votre lien. Elle choisit quand elle veut."},
  {"k": "notifs", "bg": "creme", "title": "Dans GuidPilot, [janvier est déjà ouvert]", "size": 78, "clock": "23:12", "date": "samedi 26 décembre",
   "items": [("✓", "GuidPilot", "Nouvelle réservation", "Mardi 12 janvier · 10:00")],
   "say": "Dans Guide Pilote, vos créneaux de janvier sont déjà en ligne."},
  {"k": "endad", "bg": "sapin", "title": G("Vos créneaux de janvier,", "ils sont ouverts&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mar": {"slug": "mar-08_demo-avis-en-decembre", "music": "aube", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "sauge", "title": "En décembre, vos clientes [vous remercient.]", "size": 116, "top": 430,
   "sub": "Et ces mots disparaissent.", "subt": 2.2, "subtop": 1100,
   "say": "En décembre, vos clientes vous remercient. Et ces mots disparaissent."},
  {"k": "words", "bg": "nuit", "title": "Un merci en message privé, [personne ne le lit.]", "size": 112, "top": 500,
   "say": "Un merci en message privé, aucune future cliente ne le lira."},
  {"k": "shot", "bg": "creme", "title": "Dans GuidPilot, [vous demandez]", "size": 84, "img": "avis.png", "imgstyle": "width:1270px;max-width:none", "img2": "avis.png", "img2style": "width:1270px;max-width:none;margin-left:-430px", "stop": 620, "sh": 330,
   "checks": ["Après une séance réalisée", "Vous suivez les réponses", "Une relance si besoin"], "ctop": 1010,
   "say": "Dans Guide Pilote, après une séance réalisée, vous envoyez une demande d'avis. Vous suivez les réponses, et vous relancez si besoin."},
  {"k": "tiles", "bg": "marine", "title": "Sur [votre page]",
   "items": [("★", "Votre note moyenne"), ("💬", "Les avis publiés"), ("📅", "Vos créneaux, juste à côté"), ("🔗", "Un seul lien")],
   "say": "L'avis publié s'affiche sur votre page, à côté de vos créneaux."},
  {"k": "endad", "bg": "nuit", "title": G("Cette semaine,", "à qui demandez-vous un avis&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mer": {"slug": "mer-09_reel-demo-relances", "music": "lofi", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "marine", "title": "Qui n'est [pas revenue] cette année~?", "size": 128, "top": 430,
   "sub": "La liste est déjà faite.", "subt": 2.0, "subtop": 1090,
   "say": "Qui n'est pas revenue cette année ? Vous n'avez pas à chercher : la liste est déjà faite."},
  {"k": "shot", "bg": "creme", "title": "Vous choisissez [le délai]", "size": 92, "img": "yt_relance_delai.png", "imgstyle": "width:1080px;max-width:none", "stop": 620, "sh": 216,
   "checks": ["30, 60, 90 jours ou sur mesure", "Un délai par prestation, si vous voulez"], "ctop": 900,
   "say": "Dans Guide Pilote, vous choisissez un délai : trente, soixante ou quatre-vingt-dix jours."},
  {"k": "shot", "bg": "sable", "title": "Chaque matin, [la liste]", "size": 92, "img": "yt_relance_valider.png", "imgstyle": "width:1480px;max-width:none", "img2": "yt_relance_valider.png", "img2style": "width:1480px;max-width:none;margin-left:-640px", "stop": 620, "sh": 412,
   "checks": ["Envoyer, ou ignorer", "Rien ne part sans votre accord"], "ctop": 1100,
   "say": "Chaque matin, l'outil repère les clientes qui n'ont pas repris rendez-vous. Vous cliquez sur envoyer, ou sur ignorer."},
  {"k": "notifs", "bg": "sauge", "title": "Elle reçoit [votre message]", "size": 88, "clock": "09:02", "date": "mercredi 9 décembre",
   "items": [("✉️", "E-mail · à votre nom", "Cela fait un moment…", "Bouton : Prendre rendez-vous")],
   "say": "Elle reçoit un e-mail à votre nom, avec un bouton pour reprendre rendez-vous."},
  {"k": "endad", "bg": "marine", "title": G("Avant les fêtes,", "à qui écririez-vous&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"sam": {"slug": "sam-12_demo-guidances-de-l-annee", "music": "pilote", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "or", "title": "«~Vous avez encore ma guidance [de mars~?~»]", "size": 116, "top": 430,
   "sub": "En fin d'année, la question revient.", "subt": 2.2, "subtop": 1130,
   "say": "« Vous avez encore ma guidance de mars ? » En fin d'année, la question revient."},
  {"k": "chat", "bg": "nuit", "title": "Et vous [cherchez]", "y": 600,
   "items": [("in", "Je voudrais la relire avant 2027."), ("out", "Je regarde et je vous la renvoie…")],
   "say": "Et vous cherchez. Dans vos e-mails, dans vos messages vocaux."},
  {"k": "shot", "bg": "creme", "title": "Dans GuidPilot, [tout est rangé]", "size": 84, "img": "guid.png", "imgstyle": "width:1270px;max-width:none", "img2": "guid.png", "img2style": "width:1270px;max-width:none;margin-left:-430px", "stop": 560, "sh": 561,
   "checks": ["Écrite ou audio", "Recherche par titre ou par cliente"], "ctop": 1170,
   "say": "Dans Guide Pilote, chaque guidance, écrite ou audio, est rangée. Vous cherchez par titre, ou par cliente."},
  {"k": "notifs", "bg": "sauge", "title": "Et elle, [dans son espace]", "size": 88, "clock": "20:41", "date": "samedi 12 décembre",
   "items": [("▶", "Espace client", "Votre guidance est disponible", "À relire ou à réécouter")],
   "say": "Et elle la retrouve seule, dans son espace privé."},
  {"k": "endad", "bg": "marine", "title": G("Vos guidances de 2026,", "elles sont où&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"dim": {"slug": "dim-13_reel-noel-la-vraie-date", "music": "noel", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "nuit", "title": "L'offre finit le 31. La vraie date, [c'est le 17.]", "size": 116, "top": 430,
   "say": "L'offre de Noël finit le trente et un. Mais la vraie date, c'est le dix-sept."},
  {"k": "cal", "bg": "rouge", "title": "14 jours [d'essai]", "y": 520, "day": 17, "tag": "Début de l'essai", "ring": 1.6,
   "say": "Parce que l'essai dure quatorze jours. Commencé le dix-sept, il se termine le trente et un."},
  {"k": "steps", "bg": "neige", "title": "Tarologue, voyante : [dans l'ordre]", "size": 78, "y": 640, "gap": 220,
   "items": [("1", "Avant le 17", "Votre compte, sans carte bancaire"), ("2", "14 jours", "Vous testez avec vos prestations"), ("3", "Avant le 31", "1 an pour 99&nbsp;€, payé une fois")],
   "say": "Vous créez votre compte, sans carte bancaire. Vous testez avec vos vraies prestations. Et vous décidez avant le trente et un : un an pour quatre-vingt-dix-neuf euros, payés une fois."},
  {"k": "lock", "bg": "marine", "title": "Et sinon~? [Rien.]", "size": 110, "card": "Aucun prélèvement automatique", "note": "Vous n'avez donné aucune carte.",
   "say": "Et si ça ne vous convient pas ? Il ne se passe rien. Vous n'avez donné aucune carte."},
  {"k": "endad", "bg": "sapin", "title": G("Le 17,", "c'est jeudi."), **FIN, "say": "Le dix-sept, c'est jeudi. Lien en bio."},
 ]},
}

C, D = "Praticien : ", "Comment gagner du temps avec GuidPilot : "
def tt(day, hour, slug, music, cap, scenes, **kw):
    d = f"2026-12-{day:02d}"
    return {"slug": f"tt-{d}_{slug}", "music": music, "file": f"{day:02d}-{hour}h_{slug}.mp4", "date": f"{d}T{hour}:00:00",
            "caption": cap + TAGS, "scenes": scenes, **kw}

TT = {
# ---------- lundi 07/12 ----------
"c07": tt(7, 10, "deux-cases-vides-en-decembre", "lofi", C + "agenda plein en décembre ? Gardez deux cases vides par semaine.", [
  {"k": "hook", "bg": "nuit", "title": "Décembre. Votre agenda est [plein à craquer.]", "size": 118, "top": 430, "sub": "Gardez deux cases vides.", "subt": 2.2, "subtop": 1100,
   "say": "Décembre. Votre agenda est plein à craquer. Gardez quand même deux cases vides."},
  {"k": "ticket", "bg": "sable", "title": "Deux créneaux [par semaine]", "y": 600, "kicker": "À quoi elles servent", "head": "Mes 2 cases vides",
   "items": [("L'habituée qui a une urgence", "1"), ("Le rendez-vous à décaler", "1")],
   "say": "Une pour l'habituée qui a une urgence. Une pour le rendez-vous qu'il faudra décaler."},
  {"k": "words", "bg": "sauge", "title": "Personne ne les prend~? [Vous soufflez.]", "size": 124, "top": 500, "say": "Et si personne ne les prend, vous soufflez."},
  {"k": "end", "bg": "marine", "title": G("Votre agenda de décembre,", "il respire&nbsp;?"), "say": "Et votre agenda de décembre, il respire ?"},
 ]),
"d07": tt(7, 18, "forfait-de-seances", "pilote", D + "le forfait de plusieurs séances, réglé en une fois.", [
  {"k": "hook", "bg": "or", "title": "Trois séances réglées d'un coup. [Notées où~?]", "size": 116, "top": 430,
   "say": "Trois séances réglées d'un coup. Et vous notez ça où ? Sur un carnet ?"},
  {"k": "chat", "bg": "nuit", "title": "Un jour, [le doute]", "y": 600,
   "items": [("in", "Il m'en reste une ou deux&nbsp;?"), ("out", "Attendez, je vérifie mon carnet…")],
   "say": "Et un jour, le doute : il lui en reste une, ou deux ?"},
  {"k": "ticket", "bg": "sable", "title": "Avec GuidPilot, [un forfait]", "y": 600, "kicker": "Forfait", "head": "3 séances",
   "items": [("Nombre de séances", "3"), ("Règlement", "En une fois"), ("Validité", "6 mois")],
   "say": "Avec GuidPilot, vous créez un forfait : le nombre de séances, le tarif, la durée de validité. Votre cliente le règle une fois."},
  {"k": "end", "bg": "marine", "title": G("Vos forfaits,", "ils sont notés où&nbsp;?"), "say": "Et vos forfaits, ils sont notés où ?"},
 ]),
# ---------- mardi 08/12 ----------
"c08": tt(8, 10, "elle-vous-tend-un-paquet", "noel_doux", C + "fin de séance, votre cliente vous tend un petit paquet. Trois réflexes simples.", [
  {"k": "hook", "bg": "rouge", "title": "Elle vous tend [un petit paquet.]", "size": 132, "top": 430, "sub": "Vous dites quoi ?", "subt": 1.9, "subtop": 1040,
   "say": "Fin de séance. Elle vous tend un petit paquet. Vous dites quoi ?"},
  {"k": "words", "bg": "neige", "title": "Pas de [«~il ne fallait pas~».]", "size": 136, "top": 520, "say": "Pas de « il ne fallait pas »."},
  {"k": "num", "bg": "sapin", "n": "1", "title": "Dites [merci]", "size": 130, "sub": "Simplement.", "say": "Un : dites merci, simplement."},
  {"k": "num", "bg": "or", "n": "2", "title": "Ouvrez-le [plus tard]", "size": 116, "sub": "La séance reste la séance.", "say": "Deux : ouvrez-le plus tard. La séance reste la séance."},
  {"k": "num", "bg": "nuit", "n": "3", "title": "Un mot [le lendemain]", "size": 116, "say": "Trois : envoyez-lui un mot le lendemain."},
  {"k": "end", "bg": "marine", "title": G("On vous a déjà fait", "un cadeau&nbsp;?"), "say": "Et vous, on vous a déjà fait un cadeau ?"},
 ], decor="noel"),
"d08": tt(8, 18, "panier-moyen", "aube", D + "votre panier moyen affiché sur le tableau de bord.", [
  {"k": "hook", "bg": "sauge", "title": "Une cliente vous rapporte [combien,] en moyenne~?", "size": 114, "top": 430,
   "say": "Une cliente vous rapporte combien, en moyenne ? Ce chiffre, on le calcule rarement."},
  {"k": "words", "bg": "nuit", "title": "À la main~? [Jamais le temps.]", "size": 136, "top": 520, "say": "À la main, on n'a jamais le temps."},
  {"k": "tiles", "bg": "marine", "title": "Dans [GuidPilot]",
   "items": [("€", "Encaissé ce mois"), ("⏳", "À encaisser"), ("🧾", "Nombre de factures"), ("÷", "Panier moyen")],
   "say": "Avec GuidPilot, votre tableau de bord l'affiche : encaissé, à encaisser, nombre de factures, et panier moyen."},
  {"k": "end", "bg": "marine", "title": G("Votre panier moyen,", "vous le connaissez&nbsp;?"), "say": "Et vous, votre panier moyen, vous le connaissez ?"},
 ]),
# ---------- mercredi 09/12 ----------
"c09": tt(9, 10, "confirmer-janvier-avant-de-partir", "cocon", C + "un rendez-vous pris pour janvier ? Confirmez-le avant votre pause.", [
  {"k": "hook", "bg": "bleu", "title": "Rendez-vous pris pour [le 5~janvier.]", "size": 128, "top": 430, "sub": "Entre-temps, il y a les fêtes.", "subt": 2.0, "subtop": 1040,
   "say": "Rendez-vous pris pour le cinq janvier. Entre-temps, il y a les fêtes. Elle s'en souviendra ?"},
  {"k": "note", "bg": "sable", "title": "Avant votre pause, [un message]", "size": 84, "y": 600, "head": "Message prêt à copier",
   "lines": ["Bonjour Sarah,", "je vous retrouve le mardi 5&nbsp;janvier à 14&nbsp;h.", "D'ici là, belles fêtes&nbsp;!"],
   "say": "Avant votre pause, envoyez un message court : la date, l'heure, et belles fêtes."},
  {"k": "words", "bg": "sauge", "title": "Trois lignes. [Moins d'oublis.]", "size": 136, "top": 520, "say": "Trois lignes, et moins d'oublis à la rentrée."},
  {"k": "end", "bg": "marine", "title": G("Vos rendez-vous de janvier,", "vous les confirmez&nbsp;?"), "say": "Et vos rendez-vous de janvier, vous les confirmez ?"},
 ]),
"d09": tt(9, 18, "tableau-de-bord-du-matin", "elan", D + "votre journée et vos encaissements sur un seul écran.", [
  {"k": "hook", "bg": "nuit", "title": "8:30. Agenda, messages, [banque…]", "size": 128, "top": 430, "sub": "Juste pour savoir ce qui vous attend.", "subt": 2.0, "subtop": 1040,
   "say": "Huit heures trente. L'agenda, les messages, la banque. Juste pour savoir ce qui vous attend."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [un seul écran]", "size": 84, "clock": "08:30", "date": "mercredi 9 décembre",
   "items": [("📅", "Aujourd'hui", "1 rendez-vous", "10:00 · séance de suivi"), ("€", "Ce mois-ci", "Encaissé et à encaisser", "Sur la même page")],
   "say": "Avec GuidPilot, un seul écran : vos rendez-vous du jour, ce qui est encaissé, et ce qui reste à encaisser."},
  {"k": "end", "bg": "marine", "title": G("Votre matin commence", "par quelle appli&nbsp;?"), "say": "Et vous, votre matin commence par quelle appli ?"},
 ]),
# ---------- jeudi 10/12 ----------
"c10": tt(10, 10, "elle-vous-recommande", "pilote", C + "une cliente parle de vous autour d'elle ? Remerciez-la, sans dire qui est venue.", [
  {"k": "hook", "bg": "or", "title": "«~C'est ma sœur [qui m'a parlé de vous.~»]", "size": 114, "top": 430, "sub": "Et sa sœur, vous l'avez remerciée ?", "subt": 2.2, "subtop": 1130,
   "say": "« C'est ma sœur qui m'a parlé de vous. » Et sa sœur, vous l'avez remerciée ?"},
  {"k": "note", "bg": "nuit", "title": "Deux lignes, [le jour même]", "size": 88, "y": 600, "head": "Message prêt à copier",
   "lines": ["Bonjour Nadia,", "on me dit que vous parlez de moi autour de vous.", "Merci, ça compte beaucoup."],
   "say": "Deux lignes, le jour même. Sans rien offrir, sans rien vendre."},
  {"k": "words", "bg": "sauge", "title": "Sans dire [qui est venue.]", "size": 140, "top": 520, "say": "Et sans dire qui est venue : ça, c'est confidentiel."},
  {"k": "end", "bg": "marine", "title": G("Vos clientes viennent", "par qui&nbsp;?"), "say": "Et vous, vos clientes viennent par qui ?"},
 ]),
"d10": tt(10, 18, "regle-a-la-reservation", "lofi", D + "la séance réglée en ligne au moment de réserver.", [
  {"k": "hook", "bg": "bleu", "title": "«~Je vous fais le virement [ce soir.~»]", "size": 124, "top": 430, "sub": "Vous connaissez la suite.", "subt": 2.0, "subtop": 1100,
   "say": "« Je vous fais le virement ce soir. » Vous connaissez la suite."},
  {"k": "chat", "bg": "nuit", "title": "Trois jours [plus tard]", "y": 600,
   "items": [("out", "Bonjour, avez-vous pu faire le virement&nbsp;?"), ("in", "Oups, j'ai oublié&nbsp;!")],
   "say": "Trois jours plus tard, c'est vous qui relancez."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [réglé en réservant]", "size": 80, "clock": "21:18", "date": "jeudi 10 décembre",
   "items": [("✓", "GuidPilot", "Nouvelle réservation", "Séance d'une heure · réglée en ligne")],
   "say": "Avec GuidPilot, votre cliente peut régler en ligne au moment où elle réserve. Par carte, ou par PayPal."},
  {"k": "end", "bg": "marine", "title": G("Vos relances de paiement,", "il y en a combien&nbsp;?"), "say": "Et vos relances de paiement, il y en a combien ?"},
 ]),
# ---------- vendredi 11/12 ----------
"c11": tt(11, 10, "un-creneau-dimanche", "aube", C + "« Vous n'auriez pas un créneau dimanche ? » Décidez votre règle avant qu'on vous le demande.", [
  {"k": "hook", "bg": "sauge", "title": "«~Vous n'auriez pas [un créneau dimanche~?~»]", "size": 112, "top": 430,
   "say": "« Vous n'auriez pas un créneau dimanche ? » En décembre, la demande revient."},
  {"k": "words", "bg": "nuit", "title": "Oui ou non~: [décidez avant.]", "size": 136, "top": 520, "say": "Oui ou non : décidez avant qu'on vous le demande."},
  {"k": "ticket", "bg": "sable", "title": "Votre [règle d'exception]", "y": 600, "kicker": "Ma règle", "head": "Hors horaires",
   "items": [("Pour qui", "Les habituées"), ("Combien", "1 fois par mois"), ("Quand", "Jamais le soir")],
   "say": "Écrivez votre règle : pour qui, combien de fois par mois, et à quel moment."},
  {"k": "end", "bg": "marine", "title": G("Vous travaillez", "le dimanche&nbsp;?"), "say": "Et vous, vous travaillez le dimanche ?"},
 ]),
"d11": tt(11, 18, "un-lien-dans-votre-bio", "pilote", D + "un lien de réservation dans votre bio.", [
  {"k": "hook", "bg": "or", "title": "Votre bio dit [«~écrivez-moi en privé~».]", "size": 116, "top": 430,
   "say": "Votre bio dit « écrivez-moi en privé ». Et vos soirées se passent à répondre."},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [un lien]", "size": 88, "y": 640, "gap": 220,
   "items": [("1", "Elle clique", "Depuis votre bio"), ("2", "Elle choisit", "Sa séance, son jour, son heure"), ("3", "C'est réservé", "Vous êtes prévenue")],
   "say": "Avec GuidPilot, vous mettez un lien dans votre bio. Elle clique, elle choisit sa séance et son heure, et c'est réservé."},
  {"k": "end", "bg": "marine", "title": G("Votre lien en bio,", "il mène où&nbsp;?"), "say": "Et votre lien en bio, il mène où ?"},
 ]),
# ---------- samedi 12/12 ----------
"c12": tt(12, 10, "deux-annulations-le-meme-matin", "cocon", C + "deux annulations le même matin : trois façons d'utiliser ces deux heures.", [
  {"k": "hook", "bg": "nuit", "title": "Deux annulations [le même matin.]", "size": 128, "top": 430, "sub": "Deux heures vides. Vous en faites quoi ?", "subt": 1.9, "subtop": 1040,
   "say": "Deux annulations le même matin. Deux heures vides. Vous en faites quoi ?"},
  {"k": "num", "bg": "sable", "n": "1", "title": "Prévenez [une habituée]", "size": 108, "sub": "« Une place s'est libérée à 11 h. »", "say": "Un : prévenez une habituée qu'une place s'est libérée."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Mettez [vos notes] à jour", "size": 108, "say": "Deux : mettez vos notes de la semaine à jour."},
  {"k": "num", "bg": "or", "n": "3", "title": "Ou [sortez marcher]", "size": 116, "sub": "Ça compte aussi.", "say": "Trois : ou sortez marcher. Ça compte aussi."},
  {"k": "end", "bg": "marine", "title": G("Un trou dans la journée,", "vous en faites quoi&nbsp;?"), "say": "Et vous, un trou dans la journée, vous en faites quoi ?"},
 ]),
"d12": tt(12, 18, "confirmation-et-rappel", "elan", D + "la confirmation et le rappel envoyés par e-mail, sans vous.", [
  {"k": "hook", "bg": "bleu", "title": "Elle a réservé. [Qui lui confirme~?]", "size": 128, "top": 430,
   "say": "Elle vient de réserver. Qui lui confirme l'heure, et le format ?"},
  {"k": "words", "bg": "sable", "title": "Vous, entre deux séances. [Quand vous y pensez.]", "size": 112, "top": 500, "say": "Vous, entre deux séances. Quand vous y pensez."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [ça part seul]", "size": 84, "clock": "13:05", "date": "samedi 12 décembre",
   "items": [("✉️", "E-mail · GuidPilot", "Votre rendez-vous est confirmé", "Date, heure, format"), ("⏰", "E-mail · GuidPilot", "Rappel : votre séance demain", "Envoyé la veille")],
   "say": "Avec GuidPilot, la confirmation part par e-mail dès la réservation. Et un rappel suit, la veille."},
  {"k": "end", "bg": "marine", "title": G("Vos confirmations,", "qui les envoie&nbsp;?"), "say": "Et vos confirmations, qui les envoie ?"},
 ]),
# ---------- dimanche 13/12 ----------
"c13": tt(13, 10, "dix-questions-trente-minutes", "lofi", C + "elle arrive avec dix questions pour trente minutes. Faites-la choisir dès le début.", [
  {"k": "hook", "bg": "or", "title": "Dix questions. [Trente minutes.]", "size": 136, "top": 430, "sub": "Elle veut tout aborder.", "subt": 1.8, "subtop": 1040,
   "say": "Elle arrive avec dix questions, pour trente minutes de séance."},
  {"k": "words", "bg": "nuit", "title": "Tout survoler, c'est [ne rien approfondir.]", "size": 116, "top": 500, "say": "Tout survoler, c'est ne rien approfondir."},
  {"k": "chat", "bg": "sauge", "title": "Dès le début, [faites-la choisir]", "size": 84, "y": 620,
   "items": [("out", "On a 30&nbsp;minutes. Quelles sont les trois plus importantes&nbsp;?"), ("in", "Alors… la première, surtout.")],
   "say": "Dès le début, demandez-lui les trois plus importantes. Elle choisit, et vous allez au fond."},
  {"k": "end", "bg": "marine", "title": G("Vos clientes arrivent", "avec une liste&nbsp;?"), "say": "Et vous, vos clientes arrivent avec une liste ?"},
 ]),
"d13": tt(13, 18, "elle-reserve-pendant-les-fetes", "noel_doux", D + "votre page de réservation reste ouverte pendant les fêtes.", [
  {"k": "hook", "bg": "nuit", "title": "25~décembre, 23:10. [Elle pense à vous.]", "size": 120, "top": 430, "sub": "Vous, vous êtes à table.", "subt": 2.4, "subtop": 1100,
   "say": "Vingt-cinq décembre, vingt-trois heures dix. Elle pense à prendre rendez-vous. Vous, vous êtes à table."},
  {"k": "notifs", "bg": "neige", "title": "Avec GuidPilot, [elle réserve seule]", "size": 80, "clock": "23:10", "date": "vendredi 25 décembre",
   "items": [("✓", "GuidPilot", "Nouvelle réservation", "Mardi 5 janvier · 14:00")],
   "say": "Avec GuidPilot, votre page de réservation reste ouverte. Elle choisit un créneau de janvier, et vous le découvrez le lendemain."},
  {"k": "words", "bg": "rouge", "title": "Votre téléphone, lui, [reste dans l'entrée.]", "size": 116, "top": 500, "say": "Votre téléphone, lui, peut rester dans l'entrée."},
  {"k": "end", "bg": "marine", "title": G("Pendant les fêtes,", "vous coupez&nbsp;?"), "say": "Et vous, pendant les fêtes, vous coupez ?"},
 ], decor="noel"),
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
