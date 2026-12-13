"""Reels Instagram / Shorts YouTube / Reels Facebook et TikTok — semaine du 14 au 20/12/2026 (lot automatique du 13/12).
Test Instagram (décision du 01/12, 2e semaine) : 4 posts Instagram, dont UNE démo en captures réelles (mercredi).
Mardi 15/12 : un carrousel partenaires est déjà programmé à 12h15 sur Instagram (autre tâche) : on n'y touche pas.

VIDÉOS 18h00 (fin = offre : pastille « 🎁 1 an pour 99 € », bandeau de mi-vidéo « 1 an pour 99 € · lien en bio »)
 lun 14 · IG + Short + FB · CONSEIL guidance · médium · « Vous pouvez regarder pour ma fille ? » · posture / éthique ·
          contexte : premier contact par message privé, cliente qui demande pour une autre · citation · règle + message à copier
 mar 15 · Short + FB · DÉMO thérapeutes · thérapeute holistique · le comptable veut les factures de 2026 · argent ·
          contexte : fin d'année, comptable · situation vécue · ticket facture + capture finance
 mer 16 · IG + Short + FB · PROMO série « Pensé pour votre métier » · CARTOMANCIENNE · tirage écrit à distance · captures réelles
          (finance, avis) · contexte : prestation à distance, cliente nouvelle · question
 sam 19 · Short + FB · PROMO série métier · MAGNÉTISEUSE · au cabinet ou à distance · question · tuiles + rappel + cadenas + avis
 dim 20 · IG + Short + FB · OFFRE guidance · énergéticienne · « le 2 janvier, vous ne ferez plus ça » · contre-pied · 3 temps + barres
TIKTOK (14, neutres : aucun mot interdit, aucune mention de l'offre ni de prix, fin sur une question)
 10h conseils : « Salut, t'es dispo ? » · demande en ami · elle enregistre la séance · croiser une cliente au supermarché ·
                panne la veille d'une visio · la carte de visite · « vous me faites un prix ? »
 18h démos : messagerie à part · acompte · règlement sur place · annuaire · relances · demande d'avis · compte rendu dans l'espace
Usage : python3 reels/specs_2026-12-14.py check | texts | <clé> <voix.wav>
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
"lun": {"slug": "lun-14_reel-pour-ma-fille", "music": "aube", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "bleu", "title": "«~Vous pouvez regarder [pour ma fille~?~»]", "size": 124, "top": 430,
   "sub": "Elle a 24 ans. Elle n'est pas au courant.", "subt": 2.2, "subtop": 1100,
   "say": "« Vous pouvez regarder pour ma fille ? » Elle a vingt-quatre ans. Et elle n'est pas au courant."},
  {"k": "words", "bg": "nuit", "title": "Votre réponse se décide [avant le message.]", "size": 116, "top": 500,
   "say": "Médium, tarologue : votre réponse se décide avant que le message arrive."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Une [règle écrite]", "size": 124, "sub": "« Je consulte pour la personne présente. »",
   "say": "Un : une règle écrite. Par exemple : je consulte pour la personne présente."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Une [porte ouverte]", "size": 124, "sub": "Une séance pour elle, sur ce qu'elle vit.",
   "say": "Deux : une porte ouverte. Proposez-lui une séance pour elle-même, sur ce qu'elle vit, elle."},
  {"k": "note", "bg": "creme", "title": "Et une réponse [calme]", "size": 88, "y": 600, "head": "Message prêt à copier",
   "lines": ["Je comprends votre inquiétude.", "Je consulte uniquement pour la personne présente.", "Je peux vous recevoir, vous&nbsp;: voici mon lien."],
   "say": "Trois : une réponse calme, à copier."},
  {"k": "tiles", "bg": "marine", "title": "Dans GuidPilot, [chaque prestation]",
   "items": [("📝", "Son descriptif"), ("⏱", "Sa durée"), ("€", "Son tarif"), ("✓", "Vos conditions")],
   "say": "Dans Guide Pilote, chaque prestation a son descriptif. Votre règle est lue avant la réservation."},
  {"k": "endad", "bg": "nuit", "title": G("On vous a déjà demandé", "pour quelqu'un d'autre&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mar": {"slug": "mar-15_demo-factures-du-comptable", "music": "lofi", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "sable", "title": "Votre comptable veut [vos factures de 2026.]", "size": 116, "top": 430,
   "sub": "Toutes. Pour la semaine prochaine.", "subt": 2.2, "subtop": 1100,
   "say": "Fin décembre. Votre comptable veut toutes vos factures de l'année. Pour la semaine prochaine."},
  {"k": "chat", "bg": "nuit", "title": "Et [il en manque]", "y": 600,
   "items": [("in", "Il me manque mars et juin."), ("out", "Je cherche, je vous renvoie ça…")],
   "say": "Il en manque deux. Vous cherchez dans vos e-mails, puis dans vos carnets."},
  {"k": "ticket", "bg": "creme", "title": "Dans GuidPilot, [une facture par règlement]", "size": 76, "y": 640, "kicker": "Facture", "head": "N° 2026-047",
   "items": [("Numéro", "Automatique"), ("Format", "PDF"), ("Rangée", "Avec la séance")],
   "say": "Dans Guide Pilote, chaque séance réglée a sa facture, numérotée automatiquement, en PDF. Votre cliente la retrouve dans son espace."},
  {"k": "shot", "bg": "creme", "title": "Et vos encaissements, [d'un coup d'œil]", "size": 80, "img": "finance.png", "imgstyle": "width:1270px;max-width:none", "img2": "finance.png", "img2style": "width:1270px;max-width:none;margin-left:-330px", "stop": 640, "sh": 240,
   "checks": ["Encaissé", "À encaisser"], "ctop": 960,
   "say": "Et sur le tableau de bord : ce qui est encaissé, et ce qui reste à encaisser."},
  {"k": "endad", "bg": "marine", "title": G("Vos factures de 2026,", "elles sont toutes là&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mer": {"slug": "mer-16_reel-cartomancienne-tirage-a-distance", "music": "pilote", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "marine", "title": "Cartomancienne~: votre tirage écrit, [il arrive comment~?]", "size": 108, "top": 430,
   "sub": "Un e-mail ? Un message ? Une pièce jointe ?", "subt": 2.6, "subtop": 1140,
   "say": "Cartomancienne : votre tirage écrit à distance, il arrive comment chez votre cliente ?"},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [3 étapes]", "size": 88, "y": 640, "gap": 230,
   "items": [("1", "Elle réserve et règle", "Sur votre page, carte ou PayPal"), ("2", "Vous écrivez", "Ou vous enregistrez un audio"), ("3", "Elle le retrouve", "Dans son espace sécurisé")],
   "say": "Avec Guide Pilote, trois étapes. Elle réserve et règle sur votre page. Vous écrivez votre tirage, ou vous l'enregistrez. Elle le retrouve dans son espace."},
  {"k": "shot", "bg": "creme", "title": "Réglé [avant de commencer]", "size": 92, "img": "finance.png", "imgstyle": "width:1270px;max-width:none", "img2": "finance.png", "img2style": "width:1270px;max-width:none;margin-left:-330px", "stop": 620, "sh": 240,
   "checks": ["Encaissé, à encaisser", "Sur votre tableau de bord"], "ctop": 940,
   "say": "Le règlement est fait avant que vous commenciez. Vous le voyez sur votre tableau de bord."},
  {"k": "notifs", "bg": "sauge", "title": "Elle est [prévenue]", "size": 96, "clock": "19:20", "date": "mercredi 16 décembre",
   "items": [("▶", "Espace client", "Votre tirage est disponible", "À lire ou à écouter")],
   "say": "Quand votre tirage est prêt, elle est prévenue, et elle le lit dans son espace."},
  {"k": "shot", "bg": "creme", "title": "Et ensuite, [son avis]", "size": 92, "img": "avis.png", "imgstyle": "width:1270px;max-width:none", "img2": "avis.png", "img2style": "width:1270px;max-width:none;margin-left:-430px", "stop": 620, "sh": 330,
   "checks": ["Demandé après la prestation", "Affiché sur votre page"], "ctop": 1010,
   "say": "Et ensuite, vous lui demandez son avis, affiché sur votre page."},
  {"k": "endad", "bg": "nuit", "title": G("Un outil pensé pour votre métier,", "pas un agenda de plus."), **FIN,
   "say": "Un outil pensé pour votre métier, pas un agenda de plus. " + FIN_SAY},
 ]},

"sam": {"slug": "sam-19_demo-magnetiseuse-cabinet-ou-distance", "music": "cocon", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "or", "title": "Magnétiseuse~: [au cabinet ou à distance~?]", "size": 120, "top": 430,
   "sub": "Deux séances, deux organisations.", "subt": 2.2, "subtop": 1100,
   "say": "Magnétiseuse : au cabinet ou à distance ? Ce sont deux organisations différentes."},
  {"k": "tiles", "bg": "marine", "title": "Deux prestations, [deux fiches]",
   "items": [("🏠", "Au cabinet : l'adresse"), ("💻", "À distance : Google Meet"), ("⏱", "La durée de chacune"), ("€", "Le tarif de chacune")],
   "say": "Dans Guide Pilote, vous créez deux prestations : au cabinet, avec votre adresse ; à distance, avec Google Meet. Chacune avec sa durée et son tarif."},
  {"k": "notifs", "bg": "creme", "title": "La veille, [le rappel part]", "size": 88, "clock": "18:00", "date": "vendredi 18 décembre",
   "items": [("⏰", "E-mail · rappel", "Votre séance demain à 10:00", "À distance · lien de la visio")],
   "say": "La veille, le rappel part par e-mail. Avec le lien de la visio, si la séance est à distance."},
  {"k": "lock", "bg": "bleu", "title": "Vos notes, [pour vous seule]", "size": 104, "card": "Notes privées", "note": "Jamais visibles par votre cliente.",
   "say": "Après la séance, vos notes restent privées, dans sa fiche."},
  {"k": "shot", "bg": "creme", "title": "Et [son avis]", "size": 104, "img": "avis.png", "imgstyle": "width:1270px;max-width:none", "img2": "avis.png", "img2style": "width:1270px;max-width:none;margin-left:-430px", "stop": 620, "sh": 330,
   "checks": ["Demandé après la séance", "Affiché sur votre page"], "ctop": 1010,
   "say": "Et vous lui demandez son avis, affiché sur votre page."},
  {"k": "endad", "bg": "marine", "title": G("Un outil pensé pour votre métier,", "pas un agenda de plus."), **FIN,
   "say": "Un outil pensé pour votre métier, pas un agenda de plus. " + FIN_SAY},
 ]},

"dim": {"slug": "dim-20_reel-noel-le-2-janvier", "music": "noel", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "nuit", "title": "Le 2~janvier, [vous ne ferez plus ça.]", "size": 124, "top": 430,
   "sub": "Énergéticienne, tarologue, voyante : trois tâches.", "subt": 2.0, "subtop": 1100,
   "say": "Énergéticienne, tarologue, voyante : le deux janvier, il y a trois choses que vous ne ferez plus."},
  {"k": "num", "bg": "rouge", "n": "1", "title": "Caler un créneau [en dix messages]", "size": 100, "sub": "Elle réserve seule, sur votre page.",
   "say": "Un : caler un créneau en dix messages. Elle réserve seule, sur votre page."},
  {"k": "num", "bg": "sapin", "n": "2", "title": "Vérifier [un virement]", "size": 116, "sub": "C'est réglé au moment de réserver.",
   "say": "Deux : vérifier un virement. C'est réglé au moment de réserver."},
  {"k": "num", "bg": "or", "n": "3", "title": "Faire une facture [à la main]", "size": 108, "sub": "Numérotée et rangée, sans vous.",
   "say": "Trois : faire une facture à la main. Elle est numérotée et rangée, sans vous."},
  {"k": "bars", "bg": "neige", "title": "Pour [toute l'année]", "size": 104, "y": 640,
   "items": [("Au mois · 12 × 29&nbsp;€", "348&nbsp;€", 100, "#0F172A", "#ffffff"), ("Offre de Noël · payé une fois", "99&nbsp;€", 34, "#E9C46A", "#0F172A")],
   "say": "Pour toute l'année : quatre-vingt-dix-neuf euros, payés une fois, au lieu de vingt-neuf euros par mois."},
  {"k": "endad", "bg": "sapin", "title": G("Laquelle des trois", "vous prend le plus de temps&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},
}

C, D = "Praticien : ", "Comment gagner du temps avec GuidPilot : "
def tt(day, hour, slug, music, cap, scenes, **kw):
    d = f"2026-12-{day:02d}"
    return {"slug": f"tt-{d}_{slug}", "music": music, "file": f"{day:02d}-{hour}h_{slug}.mp4", "date": f"{d}T{hour}:00:00",
            "caption": cap + TAGS, "scenes": scenes, **kw}

TT = {
# ---------- lundi 14/12 ----------
"c14": tt(14, 10, "salut-t-es-dispo", "lofi", C + "« Salut, t'es dispo ? » Le premier message donne le ton. Le vôtre aussi.", [
  {"k": "hook", "bg": "or", "title": "Premier message~: [«~Salut, t'es dispo~?~»]", "size": 116, "top": 430, "sub": "Vous répondez comment ?", "subt": 2.0, "subtop": 1100,
   "say": "Premier message d'une inconnue : « Salut, t'es dispo ? » Vous répondez comment ?"},
  {"k": "words", "bg": "nuit", "title": "Vous n'êtes pas [obligée de suivre.]", "size": 128, "top": 500, "say": "Vous n'êtes pas obligée de suivre son ton."},
  {"k": "note", "bg": "sable", "title": "Vouvoyez, [chaleureusement]", "size": 84, "y": 600, "head": "Message prêt à copier",
   "lines": ["Bonjour Léa,", "oui, j'ai un créneau jeudi à 10&nbsp;h.", "Voici le lien pour réserver."],
   "say": "Répondez avec le « vous », chaleureusement. Très souvent, elle suivra votre ton."},
  {"k": "end", "bg": "marine", "title": G("Vous tutoyez", "vos clientes&nbsp;?"), "say": "Et vous, vous tutoyez vos clientes ?"},
 ]),
"d14": tt(14, 18, "une-messagerie-a-part", "aube", D + "une messagerie à part de votre numéro personnel.", [
  {"k": "hook", "bg": "bleu", "title": "Votre numéro perso, [toutes vos clientes l'ont.]", "size": 112, "top": 430, "sub": "Même à 22 h.", "subt": 2.2, "subtop": 1100,
   "say": "Votre numéro personnel, toutes vos clientes l'ont. Même à vingt-deux heures."},
  {"k": "chat", "bg": "nuit", "title": "Entre deux [messages de famille]", "y": 600,
   "items": [("in", "Vous êtes là&nbsp;? 🙂"), ("in", "C'était juste pour savoir…")],
   "say": "Et leurs messages arrivent entre ceux de votre famille."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [une messagerie à part]", "size": 80, "clock": "10:15", "date": "lundi 14 décembre",
   "items": [("💬", "Messagerie · GuidPilot", "Nouveau message de Julie", "Depuis son espace client")],
   "say": "Avec GuidPilot, vos clientes vous écrivent depuis leur espace. Une messagerie à part, que vous ouvrez quand vous travaillez."},
  {"k": "end", "bg": "marine", "title": G("Vos clientes ont", "votre numéro perso&nbsp;?"), "say": "Vos clientes ont votre numéro perso ?"},
 ]),
# ---------- mardi 15/12 ----------
"c15": tt(15, 10, "une-demande-en-ami", "cocon", C + "une cliente vous demande en ami sur votre compte perso. Une réponse simple et gentille.", [
  {"k": "hook", "bg": "sauge", "title": "Une cliente vous demande [en ami.]", "size": 128, "top": 430, "sub": "Sur votre compte perso.", "subt": 2.0, "subtop": 1040,
   "say": "Une cliente vous demande en ami. Sur votre compte personnel."},
  {"k": "words", "bg": "nuit", "title": "Accepter, c'est [lui ouvrir votre salon.]", "size": 120, "top": 500, "say": "Accepter, c'est lui ouvrir votre salon. Vos vacances, vos proches."},
  {"k": "note", "bg": "creme", "title": "Une réponse [simple]", "size": 92, "y": 600, "head": "Message prêt à copier",
   "lines": ["Merci, c'est gentil&nbsp;!", "Je garde ce compte pour mes proches.", "Retrouvez-moi sur ma page pro."],
   "say": "Une réponse simple : merci, ce compte est pour mes proches, retrouvez-moi sur ma page pro."},
  {"k": "end", "bg": "marine", "title": G("Vous acceptez vos clientes", "en ami&nbsp;?"), "say": "Et vous, vous acceptez vos clientes en ami ?"},
 ]),
"d15": tt(15, 18, "l-acompte-a-la-reservation", "elan", D + "l'acompte réglé en ligne au moment de réserver.", [
  {"k": "hook", "bg": "nuit", "title": "Elle réserve. [Elle ne vient pas.]", "size": 130, "top": 430, "sub": "Et le créneau est perdu.", "subt": 2.0, "subtop": 1040,
   "say": "Elle réserve. Elle ne vient pas. Et le créneau est perdu."},
  {"k": "words", "bg": "or", "title": "Un acompte [engage les deux.]", "size": 136, "top": 520, "say": "Un acompte, ça engage les deux."},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [l'acompte]", "size": 88, "y": 640, "gap": 220,
   "items": [("1", "Vous le fixez", "Sur la prestation"), ("2", "Elle le règle", "En ligne, en réservant"), ("3", "Vous suivez", "Ce qui reste à encaisser")],
   "say": "Avec GuidPilot, vous fixez un acompte sur la prestation. Elle le règle en ligne en réservant. Et vous voyez ce qui reste à encaisser."},
  {"k": "end", "bg": "marine", "title": G("Vous demandez", "un acompte&nbsp;?"), "say": "Et vous, vous demandez un acompte ?"},
 ]),
# ---------- mercredi 16/12 ----------
"c16": tt(16, 10, "elle-enregistre-la-seance", "pilote", C + "votre cliente pose son téléphone et enregistre. Décidez votre règle avant.", [
  {"k": "hook", "bg": "bleu", "title": "Elle pose son téléphone. [Il enregistre.]", "size": 120, "top": 430, "sub": "Vous dites quoi ?", "subt": 2.0, "subtop": 1040,
   "say": "Elle pose son téléphone sur la table. Il enregistre. Vous dites quoi ?"},
  {"k": "num", "bg": "sable", "n": "1", "title": "Décidez [avant]", "size": 130, "sub": "Oui, non, ou seulement la fin.", "say": "Un : décidez avant. Oui, non, ou seulement la fin."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Écrivez-le [dans vos conditions]", "size": 104, "say": "Deux : écrivez-le dans vos conditions."},
  {"k": "num", "bg": "or", "n": "3", "title": "Demandez [au début]", "size": 120, "sub": "« On enregistre, ou pas ? »", "say": "Trois : posez la question au début, pas au milieu."},
  {"k": "end", "bg": "marine", "title": G("Vos clientes", "enregistrent&nbsp;?"), "say": "Et vos clientes, elles enregistrent ?"},
 ]),
"d16": tt(16, 18, "reglement-sur-place", "lofi", D + "le règlement sur place enregistré dans le rendez-vous, facture comprise.", [
  {"k": "hook", "bg": "sable", "title": "Elle règle [en espèces.]", "size": 136, "top": 430, "sub": "Vous le notez où ?", "subt": 1.8, "subtop": 1040,
   "say": "Fin de séance. Elle règle en espèces. Vous le notez où ?"},
  {"k": "words", "bg": "nuit", "title": "Un carnet, [un tableur, une photo…]", "size": 120, "top": 500, "say": "Un carnet, un tableur, une photo du billet…"},
  {"k": "ticket", "bg": "creme", "title": "Avec GuidPilot, [au même endroit]", "size": 84, "y": 640, "kicker": "Règlement", "head": "Rendez-vous du 16/12",
   "items": [("Moyen", "Sur place"), ("Statut", "Réglé"), ("Facture", "Créée")],
   "say": "Avec GuidPilot, le règlement sur place s'enregistre dans le rendez-vous. Et la facture suit."},
  {"k": "end", "bg": "marine", "title": G("Vos règlements sur place,", "notés où&nbsp;?"), "say": "Et vos règlements sur place, ils sont notés où ?"},
 ]),
# ---------- jeudi 17/12 ----------
"c17": tt(17, 10, "une-cliente-au-supermarche", "aube", C + "vous croisez une cliente au supermarché. C'est elle qui décide si vous vous connaissez.", [
  {"k": "hook", "bg": "sauge", "title": "Au supermarché, [vous croisez une cliente.]", "size": 112, "top": 430, "sub": "Elle est avec son mari.", "subt": 2.2, "subtop": 1100,
   "say": "Au supermarché, vous croisez une cliente. Elle est avec son mari."},
  {"k": "words", "bg": "nuit", "title": "C'est elle qui décide [si on se connaît.]", "size": 120, "top": 500, "say": "C'est elle qui décide si vous vous connaissez."},
  {"k": "num", "bg": "or", "n": "1", "title": "Un sourire, [sans plus]", "size": 116, "say": "Un : un sourire, sans plus."},
  {"k": "num", "bg": "sable", "n": "2", "title": "Jamais un mot [sur vos rendez-vous]", "size": 104, "say": "Deux : jamais un mot sur vos rendez-vous. Même si elle en parle la première."},
  {"k": "end", "bg": "marine", "title": G("Ça vous est", "déjà arrivé&nbsp;?"), "say": "Ça vous est déjà arrivé ?"},
 ]),
"d17": tt(17, 18, "l-annuaire-des-praticiens", "pilote", D + "votre page dans l'annuaire des praticiens.", [
  {"k": "hook", "bg": "nuit", "title": "Elle cherche un praticien. [Elle tombe sur qui~?]", "size": 116, "top": 430,
   "say": "Elle cherche un praticien. Elle tombe sur qui ? Sur ceux qu'elle trouve."},
  {"k": "tiles", "bg": "marine", "title": "Avec GuidPilot, [l'annuaire]",
   "items": [("👤", "Votre présentation"), ("📝", "Vos prestations"), ("★", "Vos avis"), ("📅", "Le bouton pour réserver")],
   "say": "Avec GuidPilot, votre page peut apparaître dans l'annuaire des praticiens : votre présentation, vos prestations, vos avis, et le bouton pour réserver."},
  {"k": "words", "bg": "sable", "title": "Une porte d'entrée [de plus.]", "size": 136, "top": 520, "say": "Une porte d'entrée de plus vers votre agenda."},
  {"k": "end", "bg": "marine", "title": G("On vous trouve", "comment, aujourd'hui&nbsp;?"), "say": "Et vous, on vous trouve comment, aujourd'hui ?"},
 ]),
# ---------- vendredi 18/12 ----------
"c18": tt(18, 10, "panne-la-veille-d-une-visio", "cocon", C + "la veille d'une visio, votre ordinateur ne s'allume plus. Votre plan B tient en trois lignes.", [
  {"k": "hook", "bg": "nuit", "title": "La veille de la visio, [l'ordinateur ne s'allume plus.]", "size": 104, "top": 430, "sub": "Votre plan B ?", "subt": 2.6, "subtop": 1140,
   "say": "La veille d'une visio, votre ordinateur ne s'allume plus. C'est quoi, votre plan B ?"},
  {"k": "ticket", "bg": "sable", "title": "Votre [plan B]", "size": 120, "y": 600, "kicker": "À préparer une fois", "head": "Si ça plante",
   "items": [("Le lien", "Aussi sur le téléphone"), ("Le support", "Pour poser le téléphone"), ("Son numéro", "Pour la prévenir")],
   "say": "Le lien de la visio, aussi sur votre téléphone. Un support pour le poser. Et son numéro, pour la prévenir."},
  {"k": "words", "bg": "sauge", "title": "Cinq minutes [aujourd'hui.]", "size": 136, "top": 520, "say": "Cinq minutes aujourd'hui, et pas de panique demain."},
  {"k": "end", "bg": "marine", "title": G("Votre plan B,", "il existe&nbsp;?"), "say": "Et votre plan B, il existe ?"},
 ]),
"d18": tt(18, 18, "les-relances", "elan", D + "les clientes qui ne sont pas revenues, repérées chaque matin.", [
  {"k": "hook", "bg": "or", "title": "Elle n'est pas revenue [depuis 90 jours.]", "size": 120, "top": 430, "sub": "Vous l'aviez remarqué ?", "subt": 2.0, "subtop": 1100,
   "say": "Elle n'est pas revenue depuis quatre-vingt-dix jours. Vous l'aviez remarqué ?"},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [les relances]", "size": 88, "y": 640, "gap": 220,
   "items": [("1", "Vous choisissez", "30, 60 ou 90 jours"), ("2", "Chaque matin", "La liste des clientes à relancer"), ("3", "Vous décidez", "Envoyer, ou ignorer")],
   "say": "Avec GuidPilot, vous choisissez un délai. Chaque matin, la liste des clientes à relancer s'affiche. Et vous décidez : envoyer, ou ignorer."},
  {"k": "lock", "bg": "marine", "title": "Rien ne part [sans vous.]", "size": 116, "card": "Votre accord avant chaque envoi", "note": "Le message est à votre nom.",
   "say": "Rien ne part sans votre accord. Et le message est à votre nom."},
  {"k": "end", "bg": "marine", "title": G("Vos anciennes clientes,", "vous leur écrivez&nbsp;?"), "say": "Et vos anciennes clientes, vous leur écrivez ?"},
 ]),
# ---------- samedi 19/12 ----------
"c19": tt(19, 10, "la-carte-de-visite", "lofi", C + "sur votre carte de visite, enlevez la moitié. Trois lignes suffisent.", [
  {"k": "hook", "bg": "bleu", "title": "Votre carte de visite~? [Enlevez la moitié.]", "size": 120, "top": 430,
   "say": "Votre carte de visite ? Enlevez la moitié."},
  {"k": "ticket", "bg": "sable", "title": "Ce qui [reste]", "size": 124, "y": 600, "kicker": "Carte de visite", "head": "Votre nom",
   "items": [("Ce que vous faites", "En 5 mots"), ("Où réserver", "Un seul lien"), ("Vous joindre", "Un seul canal")],
   "say": "Votre nom. Ce que vous faites, en cinq mots. Un seul lien pour réserver. Un seul moyen de vous joindre."},
  {"k": "words", "bg": "nuit", "title": "Le reste, [elle le lira sur votre page.]", "size": 116, "top": 500, "say": "Le reste, elle le lira sur votre page."},
  {"k": "end", "bg": "marine", "title": G("Votre carte de visite,", "elle dit quoi&nbsp;?"), "say": "Et votre carte de visite, elle dit quoi ?"},
 ]),
"d19": tt(19, 18, "la-demande-d-avis", "aube", D + "la demande d'avis envoyée après la séance, avec un lien direct.", [
  {"k": "hook", "bg": "sauge", "title": "«~Bien sûr, je vous laisse [un avis~!~»]", "size": 120, "top": 430, "sub": "Et puis elle oublie.", "subt": 2.0, "subtop": 1100,
   "say": "« Bien sûr, je vous laisse un avis ! » Et puis elle oublie."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [la demande part]", "size": 84, "clock": "17:30", "date": "samedi 19 décembre",
   "items": [("★", "E-mail · demande d'avis", "Comment s'est passée votre séance ?", "Un lien pour laisser son avis")],
   "say": "Avec GuidPilot, après la séance, vous envoyez la demande d'avis par e-mail, avec un lien direct."},
  {"k": "words", "bg": "nuit", "title": "Pas de réponse~? [Une relance.]", "size": 132, "top": 520, "say": "Pas de réponse ? Une relance, une seule."},
  {"k": "end", "bg": "marine", "title": G("Vos clientes contentes,", "elles laissent un avis&nbsp;?"), "say": "Et vos clientes contentes, elles laissent un avis ?"},
 ]),
# ---------- dimanche 20/12 ----------
"c20": tt(20, 10, "vous-me-faites-un-prix", "pilote", C + "« Je viens souvent, vous me faites un prix ? » Remerciez la fidélité, gardez votre tarif.", [
  {"k": "hook", "bg": "or", "title": "«~Je viens souvent, [vous me faites un prix~?~»]", "size": 112, "top": 430,
   "say": "« Je viens souvent, vous me faites un prix ? » Votre cliente la plus fidèle."},
  {"k": "words", "bg": "nuit", "title": "Un prix une fois, [c'est le prix toujours.]", "size": 116, "top": 500, "say": "Un prix une fois, c'est souvent le prix toujours."},
  {"k": "chat", "bg": "sable", "title": "Remerciez, [sans baisser]", "size": 88, "y": 640,
   "items": [("out", "Merci pour votre fidélité&nbsp;! Mon tarif est le même pour toutes."), ("in", "D'accord, je comprends.")],
   "say": "Remerciez sa fidélité, et gardez le même tarif pour toutes."},
  {"k": "end", "bg": "marine", "title": G("On vous demande", "souvent un prix&nbsp;?"), "say": "Et vous, on vous demande souvent un prix ?"},
 ]),
"d20": tt(20, 18, "le-compte-rendu-dans-son-espace", "cocon", D + "votre compte rendu écrit déposé dans l'espace de votre cliente.", [
  {"k": "hook", "bg": "nuit", "title": "Compte rendu envoyé par e-mail. [Il finit dans les spams.]", "size": 108, "top": 430,
   "say": "Votre compte rendu, envoyé par e-mail. Il finit dans les spams."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [dans son espace]", "size": 84, "clock": "19:05", "date": "dimanche 20 décembre",
   "items": [("📄", "Espace client", "Votre compte rendu est disponible", "À relire quand elle veut")],
   "say": "Avec GuidPilot, votre compte rendu écrit est déposé dans son espace sécurisé. Elle le relit quand elle veut."},
  {"k": "lock", "bg": "bleu", "title": "Vos notes, [à part.]", "size": 120, "card": "Notes personnelles", "note": "Jamais visibles par votre cliente.",
   "say": "Et vos notes personnelles restent à part. Elle ne les voit jamais."},
  {"k": "end", "bg": "marine", "title": G("Vos comptes rendus,", "ils arrivent où&nbsp;?"), "say": "Et vos comptes rendus, ils arrivent où ?"},
 ]),
}

ALL = {**REELS, **TT}
EXTRA = ["numérolog", "astrolog", "énergét", "magnét", "sophro", "hypno", "spirit", "noël", "99", "offre", "gratuit", "€"]

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "check":
        for k, s in TT.items():
            blob = (str(s)).lower(); bad = [w for w in v3.INTERDITS + EXTRA if w in blob]
            print(k, bad or "ok")
    elif a == "texts":
        out = {k: " ".join(sc["say"] for sc in s["scenes"]) for k, s in ALL.items()}
        print(json.dumps(out, ensure_ascii=False, indent=1)); print(sum(len(v) for v in out.values()), "caractères")
    else:
        v4.build(ALL[a], sys.argv[2])
