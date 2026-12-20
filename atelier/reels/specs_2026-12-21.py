"""Reels Instagram / Shorts YouTube / Reels Facebook et TikTok — semaine du 21 au 27/12/2026 (semaine de Noël).
Lot lancé à la main par Normane le 20/12 : « les posts de la semaine, Noël cette semaine donc souhaiter de bonnes fêtes,
attention à ne pas répéter ce qu'on a déjà fait ».

VIDÉOS (fin = offre sauf la vidéo de vœux : pastille « 🎁 1 an pour 99 € », bandeau de mi-vidéo « 1 an pour 99 € · lien en bio »)
 lun 21 18h · IG + Short + FB · CONSEIL guidance · voyante · « C'est urgent » le 24 décembre à 18 h 40 · limites / fêtes ·
              contexte : réveillon, message privé · heure précise + citation · 3 temps + message à copier · habillage Noël
 mar 22 18h · Short + FB · DÉMO thérapeutes · sophrologue, massage bien-être · « En 2027, je prends soin de moi » : le forfait ·
              contexte : bonnes résolutions de janvier · citation · bulles + fiche forfait
 mer 23 18h · IG + Short + FB · PROMO série « Pensé pour votre métier » · NUMÉROLOGUE · « C'est quoi, mon année 2027 ? » ·
              studio de numérologie (capture réelle) · contexte : fin décembre, année personnelle · citation
 ven 25 10h · IG + Short + FB · VŒUX · tous · « Aujourd'hui, pas de conseil » · aucune offre, aucun bandeau · habillage Noël
 sam 26 18h · IG + Short + FB · COULISSES (épisode 2) · tous · trois choses changées cet automne (inscription sur téléphone,
              relances, studio de numérologie : faits des docs du projet) · liste numérotée
 dim 27 18h · IG + Short + FB · OFFRE · tous · « Il reste 4 jours. Trop tard pour commencer ? » · l'offre se prend pendant l'essai,
              les 12 mois démarrent après l'essai (process_founder_checkout_completed) · calendrier + étapes + fiche · habillage Noël
TIKTOK (13, neutres : aucun mot interdit, aucune mention de l'offre ni de prix, fin sur une question ; rien le 25 à 18h)
 10h conseils : régler en trois fois · facture au nom de mon entreprise · « malade, mais je viens » · la séance jamais réservée ·
                vœux (25/12) · « combien de séances ? » · recevoir chez soi
 18h démos : conditions d'annulation acceptées · historique de la cliente · carte, PayPal ou sur place · elle reprend rendez-vous ·
             prestation écrite sans rendez-vous · notes privées avant la séance
Usage : python3 reels/specs_2026-12-21.py check | texts | <clé> <voix.wav>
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
"lun": {"slug": "lun-21_reel-c-est-urgent-le-24", "music": "noel_doux", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "nuit", "title": "24~décembre, 18:40. [«~C'est urgent.~»]", "size": 124, "top": 430,
   "sub": "Vous êtes en cuisine. Le téléphone vibre.", "subt": 2.4, "subtop": 1100,
   "say": "Vingt-quatre décembre, dix-huit heures quarante. « C'est urgent. » Et vous êtes en cuisine."},
  {"k": "words", "bg": "rouge", "title": "Urgent pour elle. [Pas forcément ce soir.]", "size": 120, "top": 500,
   "say": "Voyante, tarologue : urgent pour elle, pas forcément ce soir pour vous."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Décidez [avant le 24]", "size": 124, "sub": "Pendant les fêtes, vous répondez, ou pas ?",
   "say": "Un : décidez avant le vingt-quatre. Pendant les fêtes, vous répondez, ou pas ?"},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Écrivez-le [une fois]", "size": 124, "sub": "Sur votre page, là où elle réserve.",
   "say": "Deux : écrivez-le une fois, sur votre page."},
  {"k": "note", "bg": "creme", "title": "Et une réponse [douce]", "size": 88, "y": 600, "head": "Message prêt à copier",
   "lines": ["Bonsoir Claire, je vous lis.", "Je ne consulte pas ce soir.", "Mon premier créneau&nbsp;: lundi 28. Voici mon lien."],
   "say": "Trois : une réponse douce, à copier, avec votre premier créneau."},
  {"k": "notifs", "bg": "neige", "title": "Avec GuidPilot, [elle réserve seule]", "size": 84, "clock": "18:52", "date": "jeudi 24 décembre",
   "items": [("📅", "Nouvelle réservation", "Lundi 28 décembre · 10:00", "Réglée en ligne")],
   "say": "Avec Guide Pilote, elle réserve seule et règle en ligne. Vous, vous retournez à table."},
  {"k": "endad", "bg": "nuit", "title": G("Vous répondez", "pendant les fêtes&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mar": {"slug": "mar-22_demo-forfait-bonnes-resolutions", "music": "elan", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "sauge", "title": "«~En 2027, je prends [soin de moi.~»]", "size": 124, "top": 430,
   "sub": "Elle veut cinq séances. Pas une.", "subt": 2.4, "subtop": 1100,
   "say": "« En deux mille vingt-sept, je prends soin de moi. » Elle veut cinq séances. Pas une."},
  {"k": "chat", "bg": "nuit", "title": "Et vous [répondez quoi~?]", "y": 600,
   "items": [("in", "Vous faites un tarif pour 5&nbsp;séances&nbsp;?"), ("out", "Euh… je regarde et je vous dis.")],
   "say": "Sophrologue, praticienne en massage bien-être : vous répondez quoi ? Un tarif calculé de tête, entre deux séances ?"},
  {"k": "words", "bg": "or", "title": "Un tarif décidé [à tête reposée.]", "size": 128, "top": 500,
   "say": "Mieux vaut un tarif décidé à tête reposée."},
  {"k": "ticket", "bg": "creme", "title": "Dans GuidPilot, [un forfait]", "size": 88, "y": 640, "kicker": "Forfait", "head": "5 séances",
   "items": [("Séances", "5"), ("Réglé", "En une fois"), ("Valable", "6 mois")],
   "say": "Dans Guide Pilote, vous créez un forfait : le nombre de séances, son tarif, sa durée de validité. Et elle le règle en une fois."},
  {"k": "endad", "bg": "marine", "title": G("Vous proposez", "des forfaits&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mer": {"slug": "mer-23_reel-numerologue-annee-2027", "music": "pilote", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "marine", "title": "Numérologue~: «~C'est quoi, [mon année 2027~?~»]", "size": 112, "top": 430,
   "sub": "Fin décembre, tout le monde vous le demande.", "subt": 2.8, "subtop": 1140,
   "say": "Numérologue : « C'est quoi, mon année deux mille vingt-sept ? »"},
  {"k": "steps", "bg": "sable", "title": "Dans GuidPilot, [le studio]", "size": 88, "y": 640, "gap": 230,
   "items": [("1", "Vous saisissez", "Prénoms, nom, date de naissance"), ("2", "Les nombres sont calculés", "Dont l'année personnelle"), ("3", "Vous écrivez vos mots", "Chaque texte est modifiable")],
   "say": "Dans Guide Pilote, le studio de numérologie. Vous saisissez prénoms, nom et date de naissance. Les nombres sont calculés, dont l'année personnelle."},
  {"k": "shot", "bg": "creme", "title": "Vos mots, [pas les nôtres]", "size": 88, "img": "nouv_numerologie.png", "imgstyle": "width:840px;max-width:none", "stop": 620, "sh": 400,
   "checks": ["Nombres maîtres repérés", "Textes modifiables"], "ctop": 1090,
   "say": "Et chaque texte reste modifiable."},
  {"k": "notifs", "bg": "sauge", "title": "Elle la reçoit [dans son espace]", "size": 88, "clock": "17:45", "date": "mercredi 23 décembre",
   "items": [("📄", "Espace client", "Votre étude est disponible", "À lire dans votre espace")],
   "say": "Vous la partagez dans son espace. Le rapport PDF porte votre logo."},
  {"k": "endad", "bg": "nuit", "title": G("Un outil pensé pour votre métier,", "pas un agenda de plus."), **FIN,
   "say": "Un outil pensé pour votre métier. " + FIN_SAY},
 ]},

"ven": {"slug": "ven-25_reel-joyeux-noel", "music": "noel", "decor": "noel", "mid_cta": False, "scenes": [
  {"k": "hook", "bg": "rouge", "title": "Aujourd'hui, [pas de conseil.]", "size": 136, "top": 430,
   "sub": "Pas d'astuce non plus.", "subt": 1.6, "subtop": 1040,
   "say": "Aujourd'hui, pas de conseil. Pas d'astuce non plus."},
  {"k": "words", "bg": "sapin", "title": "Toute l'année, vous prenez soin [des autres.]", "size": 124, "top": 480,
   "say": "Toute l'année, vous prenez soin des autres."},
  {"k": "words", "bg": "nuit", "title": "Aujourd'hui, c'est [votre tour.]", "size": 136, "top": 520,
   "say": "Aujourd'hui, c'est votre tour."},
  {"k": "gift", "bg": "neige", "title": "De la part de [GuidPilot]", "size": 92, "y": 620, "big": "🎄", "small": "Joyeux Noël",
   "say": "Joyeux Noël, à vous, et à ceux que vous aimez."},
  {"k": "end", "bg": "rouge", "title": G("Joyeux Noël", "et belles fêtes"), "save": "De la part de GuidPilot 🎄",
   "say": "De la part de Guide Pilote."},
 ]},

"sam": {"slug": "sam-26_reel-coulisses-trois-choses", "music": "cocon", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "bleu", "title": "Cet automne, on a changé [trois choses.]", "size": 124, "top": 430,
   "sub": "La première, à cause d'un bouton.", "subt": 2.2, "subtop": 1100,
   "say": "Cet automne, on a changé trois choses dans Guide Pilote."},
  {"k": "num", "bg": "sable", "n": "1", "title": "L'inscription, [sur téléphone]", "size": 112, "sub": "Le bouton sortait de l'écran. On l'a refaite.",
   "say": "Un : l'inscription sur téléphone. Le bouton sortait de l'écran."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Les [relances]", "size": 132, "sub": "Les clientes qui ne sont pas revenues.",
   "say": "Deux : les relances, pour les clientes qui ne sont pas revenues."},
  {"k": "num", "bg": "or", "n": "3", "title": "Le studio de [numérologie]", "size": 112, "sub": "Nombres calculés, textes à votre main.",
   "say": "Trois : le studio de numérologie. Les nombres sont calculés, les mots restent les vôtres."},
  {"k": "words", "bg": "nuit", "title": "La suite, c'est vous [qui la dites.]", "size": 124, "top": 500,
   "say": "Et la suite, c'est vous qui la dites."},
  {"k": "endad", "bg": "marine", "title": G("Qu'est-ce qui vous manque", "le plus, aujourd'hui&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"dim": {"slug": "dim-27_reel-noel-il-reste-4-jours", "music": "noel", "decor": "noel", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "nuit", "title": "Il reste 4~jours. [Trop tard pour commencer~?]", "size": 120, "top": 430,
   "sub": "Non. Et voici pourquoi.", "subt": 2.6, "subtop": 1100,
   "say": "Il reste quatre jours pour l'offre de Noël. Trop tard pour commencer ? Non."},
  {"k": "cal", "bg": "neige", "title": "Jusqu'au [31~décembre]", "size": 104, "y": 620, "day": 31, "tag": "Offre de Noël",
   "say": "Elle s'arrête le trente et un décembre au soir."},
  {"k": "steps", "bg": "sable", "title": "Ce qui [se passe]", "size": 96, "y": 640, "gap": 230,
   "items": [("1", "Aujourd'hui", "Votre compte, sans carte bancaire"), ("2", "Avant le 31", "99&nbsp;€, une fois, même pendant l'essai"), ("3", "Ensuite", "Vos 12 mois démarrent après l'essai")],
   "say": "Aujourd'hui, vous créez votre compte, sans carte bancaire. Avant le trente et un, vous réglez quatre-vingt-dix-neuf euros, une seule fois, même pendant l'essai. Et vos douze mois démarrent après l'essai."},
  {"k": "ticket", "bg": "creme", "title": "Et [rien d'autre]", "size": 104, "y": 620, "kicker": "Offre de Noël", "head": "1 an de GuidPilot",
   "items": [("Prix", "99&nbsp;€, une fois"), ("Prélèvement", "Aucun")],
   "say": "Aucun prélèvement automatique."},
  {"k": "endad", "bg": "sapin", "title": G("Vous commencez", "ce soir&nbsp;?"), **FIN, "say": "Un an de Guide Pilote. Lien en bio."},
 ]},
}

C, D = "Praticien : ", "Comment gagner du temps avec GuidPilot : "
def tt(day, hour, slug, music, cap, scenes, **kw):
    d = f"2026-12-{day:02d}"
    return {"slug": f"tt-{d}_{slug}", "music": music, "file": f"{day:02d}-{hour}h_{slug}.mp4", "date": f"{d}T{hour}:00:00",
            "caption": cap + TAGS, "scenes": scenes, **kw}

TT = {
# ---------- lundi 21/12 ----------
"c21": tt(21, 10, "regler-en-trois-fois", "lofi", C + "« Je peux vous régler en trois fois ? » Décidez votre règle avant qu'on vous la demande.", [
  {"k": "hook", "bg": "or", "title": "«~Je peux vous régler [en trois fois~?~»]", "size": 116, "top": 430, "sub": "Vous dites oui ? Non ?", "subt": 2.0, "subtop": 1100,
   "say": "« Je peux vous régler en trois fois ? » Vous dites oui ? Vous dites non ?"},
  {"k": "words", "bg": "nuit", "title": "Sur le moment, [on dit souvent oui.]", "size": 124, "top": 500, "say": "Sur le moment, on dit souvent oui."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Décidez [votre règle]", "size": 120, "sub": "Oui, non, ou à partir d'un montant.", "say": "Un : décidez votre règle. Oui, non, ou à partir d'un certain montant."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Fixez [les dates]", "size": 128, "sub": "Et notez chaque règlement.", "say": "Deux : si c'est oui, fixez les dates, et notez chaque règlement."},
  {"k": "end", "bg": "marine", "title": G("Vous acceptez", "en plusieurs fois&nbsp;?"), "say": "Et vous, vous acceptez le règlement en plusieurs fois ?"},
 ]),
"d21": tt(21, 18, "conditions-lues-avant-de-regler", "aube", D + "vos conditions d'annulation lues et acceptées avant le règlement.", [
  {"k": "hook", "bg": "bleu", "title": "«~Je peux annuler [la veille~?~»]", "size": 128, "top": 430, "sub": "Elle le demande le matin même.", "subt": 2.0, "subtop": 1040,
   "say": "« Je peux annuler la veille ? » Elle vous le demande le matin même."},
  {"k": "words", "bg": "nuit", "title": "Votre règle existe. [Elle ne l'a jamais lue.]", "size": 116, "top": 500, "say": "Votre règle existe. Mais elle ne l'a jamais lue."},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [vos conditions]", "size": 84, "y": 640, "gap": 220,
   "items": [("1", "Vous les écrivez", "Une seule fois"), ("2", "Elle les voit", "Avant de réserver"), ("3", "Elle les accepte", "Avant de régler")],
   "say": "Avec GuidPilot, vous écrivez vos conditions une fois. Elle les voit avant de réserver, et elle les accepte avant de régler."},
  {"k": "end", "bg": "marine", "title": G("Vos conditions,", "elles sont écrites où&nbsp;?"), "say": "Et vos conditions, elles sont écrites où ?"},
 ]),
# ---------- mardi 22/12 ----------
"c22": tt(22, 10, "facture-au-nom-de-mon-entreprise", "cocon", C + "« La facture, au nom de mon entreprise ? » Deux vérifications avant de dire oui.", [
  {"k": "hook", "bg": "sauge", "title": "«~La facture, au nom [de mon entreprise~?~»]", "size": 112, "top": 430, "sub": "Après la séance. Au moment de régler.", "subt": 2.4, "subtop": 1100,
   "say": "« Vous pouvez mettre la facture au nom de mon entreprise ? » Après la séance, au moment de régler."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Demandez [le nom exact]", "size": 116, "sub": "Et l'adresse de l'entreprise.", "say": "Un : demandez le nom exact et l'adresse de l'entreprise."},
  {"k": "num", "bg": "or", "n": "2", "title": "Écrivez [ce qui a eu lieu]", "size": 116, "sub": "La séance réalisée. Rien d'autre.", "say": "Deux : sur la facture, écrivez la séance réellement réalisée. Rien d'autre."},
  {"k": "words", "bg": "nuit", "title": "Un doute~? [Votre comptable.]", "size": 132, "top": 520, "say": "Un doute ? Posez la question à votre comptable."},
  {"k": "end", "bg": "marine", "title": G("On vous l'a", "déjà demandé&nbsp;?"), "say": "On vous l'a déjà demandé ?"},
 ]),
"d22": tt(22, 18, "elle-revient-apres-huit-mois", "pilote", D + "l'historique de chaque cliente, retrouvé avant qu'elle arrive.", [
  {"k": "hook", "bg": "nuit", "title": "Elle revient [après huit mois.]", "size": 132, "top": 430, "sub": "Vous vous souvenez de quoi ?", "subt": 1.8, "subtop": 1040,
   "say": "Elle revient après huit mois. Vous vous souvenez de quoi ?"},
  {"k": "tiles", "bg": "marine", "title": "Avec GuidPilot, [sa fiche]",
   "items": [("📅", "Ses rendez-vous passés"), ("📝", "Vos notes privées"), ("🧾", "Ses factures"), ("👤", "Ses coordonnées")],
   "say": "Avec GuidPilot, vous ouvrez sa fiche : ses rendez-vous passés, vos notes privées, ses factures, ses coordonnées."},
  {"k": "words", "bg": "sable", "title": "Elle se sent [attendue.]", "size": 140, "top": 520, "say": "Et elle, elle se sent attendue."},
  {"k": "end", "bg": "marine", "title": G("Une cliente revient&nbsp;:", "vous retrouvez tout&nbsp;?"), "say": "Et vous, quand une cliente revient, vous retrouvez tout ?"},
 ]),
# ---------- mercredi 23/12 ----------
"c23": tt(23, 10, "malade-mais-je-viens", "elan", C + "« Je suis malade, mais je viens quand même. » Votre réponse se décide avant l'hiver.", [
  {"k": "hook", "bg": "bleu", "title": "«~Je suis malade, mais [je viens quand même.~»]", "size": 112, "top": 430, "sub": "Message reçu à 8 h 10.", "subt": 2.4, "subtop": 1100,
   "say": "« Je suis malade, mais je viens quand même. » Message reçu à huit heures dix."},
  {"k": "words", "bg": "nuit", "title": "Elle a peur [de vous déranger.]", "size": 128, "top": 500, "say": "Elle a surtout peur de vous déranger en annulant."},
  {"k": "chat", "bg": "sable", "title": "Rassurez-la, [proposez]", "size": 88, "y": 640,
   "items": [("out", "Reposez-vous. On déplace, ou on passe en visio&nbsp;?"), ("in", "Merci, je préfère déplacer.")],
   "say": "Rassurez-la, et proposez : on déplace la séance, ou on passe en visio."},
  {"k": "end", "bg": "marine", "title": G("Dans ce cas,", "vous déplacez la séance&nbsp;?"), "say": "Et vous, dans ce cas, vous déplacez la séance ?"},
 ]),
"d23": tt(23, 18, "carte-paypal-ou-sur-place", "lofi", D + "trois façons de régler, et tout est noté dans le rendez-vous.", [
  {"k": "hook", "bg": "sable", "title": "«~Je n'ai pas ma carte [sur moi.~»]", "size": 124, "top": 430, "sub": "Et elle veut réserver maintenant.", "subt": 2.0, "subtop": 1040,
   "say": "« Je n'ai pas ma carte sur moi. » Et elle veut réserver maintenant."},
  {"k": "tiles", "bg": "creme", "title": "Avec GuidPilot, [elle choisit]",
   "items": [("💳", "Par carte"), ("🅿️", "Par PayPal"), ("🏠", "Sur place"), ("✓", "Noté dans le rendez-vous")],
   "say": "Avec GuidPilot, elle choisit : par carte, par PayPal, ou sur place. Et c'est noté dans le rendez-vous."},
  {"k": "end", "bg": "marine", "title": G("Vos clientes", "règlent comment&nbsp;?"), "say": "Et vos clientes, elles règlent comment ?"},
 ]),
# ---------- jeudi 24/12 ----------
"c24": tt(24, 10, "la-seance-jamais-reservee", "aube", C + "une de vos séances n'a jamais été réservée cette année. La renommer, la raccourcir ou la retirer ?", [
  {"k": "hook", "bg": "or", "title": "Une de vos séances, [personne ne l'a réservée.]", "size": 112, "top": 430, "sub": "De toute l'année.", "subt": 2.4, "subtop": 1100,
   "say": "Une de vos séances, personne ne l'a réservée. De toute l'année."},
  {"k": "num", "bg": "sable", "n": "1", "title": "La [renommer]", "size": 132, "sub": "Son nom dit-il ce qu'on y fait ?", "say": "Un : la renommer. Son nom dit-il vraiment ce qu'on y fait ?"},
  {"k": "num", "bg": "sauge", "n": "2", "title": "La [raccourcir]", "size": 132, "sub": "Une version courte, pour essayer.", "say": "Deux : la raccourcir. Une version courte, pour essayer."},
  {"k": "num", "bg": "bleu", "n": "3", "title": "La [retirer]", "size": 132, "sub": "Une liste courte se lit mieux.", "say": "Trois : la retirer. Une liste plus courte se lit mieux."},
  {"k": "end", "bg": "marine", "title": G("Chez vous, laquelle", "ne part jamais&nbsp;?"), "say": "Et chez vous, laquelle ne part jamais ?"},
 ]),
"d24": tt(24, 18, "elle-reprend-rendez-vous-seule", "cocon", D + "votre cliente reprend rendez-vous depuis son espace, sans vous écrire.", [
  {"k": "hook", "bg": "nuit", "title": "«~On se revoit [en janvier~?~»]", "size": 128, "top": 430, "sub": "Oui. Et personne ne note rien.", "subt": 1.8, "subtop": 1040,
   "say": "« On se revoit en janvier ? » Oui. Et personne ne note rien."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [elle le fait seule]", "size": 84, "clock": "09:30", "date": "samedi 2 janvier",
   "items": [("📅", "Nouvelle réservation", "Mardi 12 janvier · 14:00", "Depuis son espace client")],
   "say": "Avec GuidPilot, elle reprend rendez-vous depuis son espace, quand elle y pense. Et vous recevez la réservation."},
  {"k": "end", "bg": "marine", "title": G("Vos clientes reprennent", "rendez-vous seules&nbsp;?"), "say": "Et vos clientes, elles reprennent rendez-vous seules ?"},
 ]),
# ---------- vendredi 25/12 (vœux, rien à 18h) ----------
"c25": tt(25, 10, "joyeuses-fetes", "noel_doux", C + "aujourd'hui, pas de conseil. Joyeuses fêtes à vous, qui prenez soin des autres toute l'année. 🎄", [
  {"k": "hook", "bg": "rouge", "title": "Aujourd'hui, [pas de conseil.]", "size": 136, "top": 430, "sub": "Pas d'astuce non plus.", "subt": 1.6, "subtop": 1040,
   "say": "Aujourd'hui, pas de conseil. Pas d'astuce non plus."},
  {"k": "words", "bg": "sapin", "title": "Toute l'année, vous prenez soin [des autres.]", "size": 124, "top": 480, "say": "Toute l'année, vous prenez soin des autres."},
  {"k": "words", "bg": "nuit", "title": "Aujourd'hui, c'est [votre tour.]", "size": 136, "top": 520, "say": "Aujourd'hui, c'est votre tour."},
  {"k": "end", "bg": "rouge", "title": G("Joyeuses fêtes", "à vous et à vos proches"), "save": "De la part de GuidPilot 🎄", "say": "Joyeuses fêtes, à vous et à vos proches."},
 ], decor="noel", mid_cta=False),
# ---------- samedi 26/12 ----------
"c26": tt(26, 10, "combien-de-seances", "pilote", C + "« Il me faudra combien de séances ? » Ne donnez pas un chiffre : proposez un point d'étape.", [
  {"k": "hook", "bg": "sauge", "title": "«~Il me faudra [combien de séances~?~»]", "size": 116, "top": 430, "sub": "Dès le premier message.", "subt": 2.0, "subtop": 1100,
   "say": "« Il me faudra combien de séances ? » Dès le premier message."},
  {"k": "words", "bg": "nuit", "title": "Un chiffre, [c'est une promesse.]", "size": 128, "top": 500, "say": "Donner un chiffre, c'est faire une promesse."},
  {"k": "note", "bg": "creme", "title": "Proposez [un point d'étape]", "size": 84, "y": 600, "head": "Message prêt à copier",
   "lines": ["Chaque personne avance à son rythme.", "Commençons par une séance.", "Nous ferons le point ensemble à la fin."],
   "say": "Proposez plutôt un point d'étape : commençons par une séance, et nous ferons le point ensemble à la fin."},
  {"k": "end", "bg": "marine", "title": G("On vous pose", "souvent la question&nbsp;?"), "say": "On vous pose souvent la question ?"},
 ]),
"d26": tt(26, 18, "prestation-ecrite-sans-rendez-vous", "elan", D + "une prestation écrite, commandée et réglée en ligne, sans rendez-vous.", [
  {"k": "hook", "bg": "or", "title": "Aucun créneau commun [avant trois semaines.]", "size": 116, "top": 430, "sub": "Et elle ne veut pas attendre.", "subt": 2.2, "subtop": 1100,
   "say": "Aucun créneau commun avant trois semaines. Et elle ne veut pas attendre."},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [par écrit]", "size": 88, "y": 640, "gap": 220,
   "items": [("1", "Elle commande", "Et règle en ligne"), ("2", "Vous rédigez", "Quand vous êtes disponible"), ("3", "Elle lit", "Dans son espace")],
   "say": "Avec GuidPilot, proposez une prestation écrite, sans rendez-vous. Elle commande et règle en ligne. Vous rédigez quand vous êtes disponible. Et elle lit dans son espace."},
  {"k": "end", "bg": "marine", "title": G("Vous proposez", "une prestation écrite&nbsp;?"), "say": "Et vous, vous proposez une prestation écrite ?"},
 ]),
# ---------- dimanche 27/12 ----------
"c27": tt(27, 10, "recevoir-chez-soi", "lofi", C + "vous recevez chez vous ? Trois limites pour que le cabinet reste le cabinet.", [
  {"k": "hook", "bg": "bleu", "title": "Votre cabinet, [c'est votre salon.]", "size": 128, "top": 430, "sub": "Où s'arrête la séance ?", "subt": 2.0, "subtop": 1040,
   "say": "Votre cabinet, c'est votre salon. Alors, où s'arrête la séance ?"},
  {"k": "num", "bg": "sable", "n": "1", "title": "Une [entrée claire]", "size": 124, "sub": "Elle sait où sonner, où attendre.", "say": "Un : une entrée claire. Elle sait où sonner, et où attendre."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Une pièce, [une seule]", "size": 124, "sub": "Le reste de la maison reste privé.", "say": "Deux : une pièce, une seule. Le reste de la maison reste privé."},
  {"k": "num", "bg": "or", "n": "3", "title": "Une [heure de fin]", "size": 124, "sub": "Annoncée dès le début.", "say": "Trois : une heure de fin, annoncée dès le début."},
  {"k": "end", "bg": "marine", "title": G("Vous recevez", "chez vous&nbsp;?"), "say": "Et vous, vous recevez chez vous ?"},
 ]),
"d27": tt(27, 18, "vos-notes-avant-lundi", "aube", D + "vos notes privées, relues en deux minutes avant la séance.", [
  {"k": "hook", "bg": "nuit", "title": "Lundi, 9~h. [Elle vous avait dit quoi~?]", "size": 124, "top": 430, "sub": "C'était début novembre.", "subt": 2.2, "subtop": 1100,
   "say": "Lundi, neuf heures. Elle vous avait dit quoi, déjà, la dernière fois ?"},
  {"k": "lock", "bg": "bleu", "title": "Avec GuidPilot, [vos notes privées]", "size": 92, "card": "Dans sa fiche", "note": "Jamais visibles par votre cliente.",
   "say": "Avec GuidPilot, vos notes privées sont dans sa fiche. Elle ne les voit jamais."},
  {"k": "words", "bg": "sable", "title": "Deux minutes [avant d'ouvrir la porte.]", "size": 120, "top": 500, "say": "Deux minutes de lecture, avant d'ouvrir la porte."},
  {"k": "end", "bg": "marine", "title": G("Vos notes,", "vous les relisez&nbsp;?"), "say": "Et vous, vos notes, vous les relisez ?"},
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
