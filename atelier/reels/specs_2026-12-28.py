"""Reels Instagram / Shorts YouTube / Reels Facebook et TikTok — semaine du 28/12/2026 au 03/01/2027 (lot automatique du 27/12).
Dernières heures de l'offre de Noël (28 → 31/12), puis plus AUCUNE mention de l'offre à partir du 01/01/2027.
Mardi 29 : déjà occupé par le Reel partenaires (12h15, programmé le 26/12) → aucun post Instagram ajouté ce jour-là.

VIDÉOS INSTAGRAM + SHORT + FACEBOOK (18h00)
 lun 28 · CONSEIL guidance · tarologue · pilier cadre de séance · contexte : PENDANT la séance, cliente déçue par la réponse ·
          accroche ERREUR « Elle veut qu'on retire les cartes » · 3 temps + fiche prestation · V4 · fin = offre (4 derniers jours)
 mer 30 · PROMO série « Pensé pour votre métier » · ÉNERGÉTICIENNE · séance à distance, côté cliente · accroche QUESTION ·
          parcours 4 étapes + capture réelle (guid.png) · V4 · fin = offre « jusqu'à demain »
 ven 01 · CONSEIL guidance · médium · pilier relation après séance · contexte : APRÈS la séance (des mois plus tard), cliente
          fidèle déçue, message du 1er janvier · accroche CITATION « Vous m'aviez dit que 2026 serait mon année » ·
          1 réflexe + message à copier · V4 · SANS offre
 dim 03 · CONSEIL guidance · astrologue · pilier préparation · contexte : AVANT la séance, à la réservation, messagerie, cliente
          qui ne connaît pas son heure de naissance · accroche CITATION « Je suis née vers midi, je crois » · étapes + notif · V4 · SANS offre
TIKTOK (14, neutres : aucun mot interdit, aucune offre, aucun prix, fin sur une question)
 10h conseils : message d'absence (vacances, e-mail) · trois canaux (premier contact) · « quelle formation ? » (avant réservation) ·
                réservation en double (après réservation) · « on peut se tutoyer ? » (cliente fidèle, cabinet) ·
                vocal de 6 minutes (soir, message) · elle ne dit presque rien (pendant la séance)
 18h démos : fiche créée à la réservation · lien de visio avec la confirmation · liens Instagram / TikTok sur la page ·
             ce qui reste à encaisser (31/12) · ses rendez-vous dans son espace · compte rendu audio · la semaine d'un coup d'œil
Usage : python3 reels/specs_2026-12-28.py check | texts | <clé> <voix.wav>
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_tiktok_v3 as v3
import gen_v4 as v4

G = lambda a, b: f'{a} <span style="color:#E9C46A">{b}</span>'
OFFRE = "1 an pour 99 € · <span>lien en bio</span>"
FIN = {"pill": "🎁 1 an pour 99 €", "sub": "Jusqu'au 31 décembre · guidpilot.fr"}
FIN_SAY = "Jusqu'au trente et un décembre : un an de Guide Pilote pour quatre-vingt-dix-neuf euros. Lien en bio."
SAVE = "🔖 Enregistrez-la pour plus tard"
TAGS = " #pourtoi #praticien"

REELS = {
"lun": {"slug": "lun-28_reel-retirer-les-cartes", "music": "aube", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "bleu", "title": "Elle veut qu'on [retire les cartes.]", "size": 128, "top": 430,
   "sub": "L'erreur : dire oui tout de suite.", "subt": 2.4, "subtop": 1100,
   "say": "Tarologue : la réponse ne lui plaît pas, elle vous demande de retirer les cartes. L'erreur, c'est de dire oui tout de suite."},
  {"k": "words", "bg": "nuit", "title": "Un second tirage [n'efface pas le premier.]", "size": 120, "top": 500,
   "say": "Un second tirage n'efface pas le premier. Il ajoute du doute."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Laissez passer [l'émotion]", "size": 116, "sub": "« Je vois que ça vous touche. »",
   "say": "Un : laissez passer l'émotion. « Je vois que ça vous touche. »"},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Rappelez [votre règle]", "size": 124, "sub": "Une question, un tirage.",
   "say": "Deux : rappelez votre règle. Une question, un tirage."},
  {"k": "num", "bg": "or", "n": "3", "title": "Ouvrez [une autre question]", "size": 112, "sub": "« Qu'est-ce qui dépend de vous ? »",
   "say": "Trois : ouvrez une autre question. « Qu'est-ce qui dépend de vous, maintenant ? »"},
  {"k": "ticket", "bg": "creme", "title": "Votre règle, [écrite avant]", "size": 92, "y": 640, "kicker": "Votre prestation", "head": "Tirage 3 questions",
   "items": [("Durée", "45 min"), ("Règle", "Une question, un tirage")],
   "say": "Avec Guide Pilote, votre règle s'écrit dans le descriptif de la prestation. Elle la lit avant de réserver."},
  {"k": "endad", "bg": "nuit", "title": G("Vous retirez", "les cartes&nbsp;?"), **FIN, "say": FIN_SAY},
 ]},

"mer": {"slug": "mer-30_reel-energeticienne-seance-a-distance", "music": "pilote", "mid_cta": OFFRE, "scenes": [
  {"k": "hook", "bg": "marine", "title": "Énergéticienne~: votre séance à distance, [côté cliente~?]", "size": 108, "top": 430,
   "sub": "Du premier clic à sa facture.", "subt": 2.6, "subtop": 1140,
   "say": "Énergéticienne : votre séance à distance, elle se passe comment, côté cliente ?"},
  {"k": "steps", "bg": "sable", "title": "Dans GuidPilot, [4 étapes]", "size": 88, "y": 600, "gap": 210,
   "items": [("1", "Elle réserve", "Sur votre page, et règle en ligne"), ("2", "Un rappel la veille", "Par e-mail, sans vous"),
             ("3", "Votre compte rendu", "Écrit ou audio, dans son espace"), ("4", "Sa facture", "Numérotée automatiquement")],
   "say": "Elle réserve sur votre page et règle en ligne. La veille, un rappel part par e-mail. Après la séance, votre compte rendu, écrit ou audio, arrive dans son espace. Et sa facture est numérotée automatiquement."},
  {"k": "shot", "bg": "creme", "title": "Son espace, [sécurisé]", "size": 92, "img": "guid.png", "imgstyle": "width:840px;max-width:none", "stop": 620, "sh": 380,
   "checks": ["Écrit ou audio", "Elle le relit quand elle veut"], "ctop": 1080,
   "say": "Elle le relit quand elle veut, dans un espace sécurisé."},
  {"k": "words", "bg": "sauge", "title": "Vous, vous restez [dans votre séance.]", "size": 120, "top": 500,
   "say": "Et vous, vous restez dans votre séance."},
  {"k": "endad", "bg": "nuit", "title": G("Un outil pensé pour votre métier,", "pas un agenda de plus."),
   "pill": "🎁 1 an pour 99 €", "sub": "Jusqu'à demain, 31 décembre · guidpilot.fr",
   "say": "Un outil pensé pour votre métier. Jusqu'à demain soir : un an de Guide Pilote pour quatre-vingt-dix-neuf euros. Lien en bio."},
 ]},

"ven": {"slug": "ven-01_reel-vous-m-aviez-dit-2026", "music": "cocon", "scenes": [
  {"k": "hook", "bg": "nuit", "title": "«~Vous m'aviez dit que 2026 [serait mon année.~»]", "size": 112, "top": 430,
   "sub": "Message reçu le 1er janvier.", "subt": 2.6, "subtop": 1120,
   "say": "« Vous m'aviez dit que deux mille vingt-six serait mon année. » Message reçu le premier janvier."},
  {"k": "words", "bg": "bleu", "title": "Ne vous justifiez pas. [Lisez d'abord.]", "size": 124, "top": 500,
   "say": "Médium, voyante : ne vous justifiez pas. Lisez d'abord."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Relisez [vos notes]", "size": 124, "sub": "Ce que vous aviez vraiment dit.",
   "say": "Un : relisez vos notes de séance. Ce que vous aviez vraiment dit, avec vos mots. Dans Guide Pilote, elles sont dans sa fiche."},
  {"k": "note", "bg": "creme", "title": "Puis répondez [en trois lignes]", "size": 84, "y": 600, "head": "Message prêt à copier",
   "lines": ["Merci de me l'écrire, je vous lis.", "Une séance éclaire un moment, elle ne décide pas à votre place.", "Je reste là si vous voulez en reparler."],
   "say": "Deux : répondez en trois lignes. Une séance éclaire un moment, elle ne décide pas à votre place."},
  {"k": "end", "bg": "marine", "title": G("On vous a déjà", "écrit ça&nbsp;?"), "save": SAVE,
   "say": "Enregistrez cette vidéo. On vous a déjà écrit ça ?"},
 ]},

"dim": {"slug": "dim-03_reel-astrologue-heure-de-naissance", "music": "lofi", "scenes": [
  {"k": "hook", "bg": "sable", "title": "«~Je suis née [vers midi, je crois.~»]", "size": 124, "top": 430,
   "sub": "Et son thème est prévu jeudi.", "subt": 2.4, "subtop": 1100,
   "say": "« Je suis née vers midi, je crois. » Astrologue : et son thème est prévu jeudi."},
  {"k": "words", "bg": "nuit", "title": "L'heure se demande [avant, pas pendant.]", "size": 120, "top": 500,
   "say": "L'heure de naissance se demande avant la séance, pas pendant."},
  {"k": "steps", "bg": "sauge", "title": "Dès [la réservation]", "size": 96, "y": 620, "gap": 225,
   "items": [("1", "Date, heure, lieu", "Écrits dans votre descriptif"), ("2", "L'heure exacte", "Souvent sur l'acte de naissance"),
             ("3", "Heure inconnue&nbsp;?", "Dites ce que vous pourrez faire")],
   "say": "Dès la réservation : date, heure et lieu, écrits dans le descriptif de votre prestation. L'heure exacte figure souvent sur l'acte de naissance. Et si elle reste inconnue, dites ce que vous pourrez faire, ou pas."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [elle vous l'écrit]", "size": 84, "clock": "10:12", "date": "dimanche 3 janvier",
   "items": [("💬", "Nouveau message", "Acte de naissance : 11 h 47", "Dans votre messagerie")],
   "say": "Avec Guide Pilote, elle vous répond dans la messagerie, et tout reste dans sa fiche."},
  {"k": "end", "bg": "marine", "title": G("Vous demandez l'heure", "à quel moment&nbsp;?"), "save": SAVE,
   "say": "Enregistrez cette vidéo. Et vous, vous demandez l'heure à quel moment ?"},
 ]},
}

C, D = "Praticien : ", "Comment gagner du temps avec GuidPilot : "
def tt(date, hour, slug, music, cap, scenes, **kw):
    dd = date[-2:]
    return {"slug": f"tt-{date}_{slug}", "music": music, "file": f"{dd}-{hour}h_{slug}.mp4", "date": f"{date}T{hour}:00:00",
            "caption": cap + TAGS, "scenes": scenes, **kw}

TT = {
# ---------- lundi 28/12 ----------
"c28": tt("2026-12-28", 10, "message-d-absence", "lofi", C + "vous fermez une semaine ? Votre message d'absence tient en trois lignes.", [
  {"k": "hook", "bg": "or", "title": "Vous fermez une semaine. [Votre e-mail dit quoi~?]", "size": 116, "top": 430, "sub": "Elle vous écrit le 2.", "subt": 2.2, "subtop": 1100,
   "say": "Vous fermez une semaine. Elle vous écrit le deux. Et votre e-mail lui répond quoi ?"},
  {"k": "num", "bg": "sable", "n": "1", "title": "La date [de retour]", "size": 128, "sub": "Le jour exact, pas « début janvier ».", "say": "Un : la date de retour. Le jour exact, pas début janvier."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Votre lien [de réservation]", "size": 116, "sub": "Elle choisit déjà son créneau.", "say": "Deux : votre lien de réservation. Elle peut déjà choisir son créneau."},
  {"k": "num", "bg": "bleu", "n": "3", "title": "Une phrase [chaleureuse]", "size": 120, "sub": "Pas d'excuse. Un merci.", "say": "Trois : une phrase chaleureuse. Pas d'excuse, juste un merci."},
  {"k": "end", "bg": "marine", "title": G("Votre message d'absence,", "il est prêt&nbsp;?"), "say": "Et vous, votre message d'absence, il est prêt ?"},
 ]),
"d28": tt("2026-12-28", 18, "fiche-creee-a-la-reservation", "pilote", D + "la fiche de votre nouvelle cliente se crée quand elle réserve.", [
  {"k": "hook", "bg": "nuit", "title": "Nouvelle cliente. [Vous recopiez tout~?]", "size": 124, "top": 430, "sub": "Nom, e-mail, téléphone…", "subt": 2.0, "subtop": 1040,
   "say": "Une nouvelle cliente réserve. Et vous recopiez son nom, son e-mail, son téléphone ?"},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [sa fiche se crée]", "size": 84, "y": 640, "gap": 220,
   "items": [("1", "Elle réserve", "Sur votre page"), ("2", "Sa fiche se crée", "Avec ses coordonnées"), ("3", "Tout s'y range", "Rendez-vous, règlements, factures")],
   "say": "Avec GuidPilot, elle réserve sur votre page, et sa fiche se crée avec ses coordonnées. Ses rendez-vous, ses règlements et ses factures s'y rangent."},
  {"k": "words", "bg": "or", "title": "Zéro [copier-coller.]", "size": 150, "top": 560, "say": "Zéro copier-coller."},
  {"k": "end", "bg": "marine", "title": G("Vos fiches clientes,", "vous les tenez où&nbsp;?"), "say": "Et vos fiches clientes, vous les tenez où ?"},
 ]),
# ---------- mardi 29/12 ----------
"c29": tt("2026-12-29", 10, "trois-canaux-une-cliente", "elan", C + "la même cliente vous écrit par SMS, e-mail et message privé ? Choisissez un canal, et dites-le une fois.", [
  {"k": "hook", "bg": "bleu", "title": "SMS, e-mail, [message privé.]", "size": 128, "top": 430, "sub": "La même cliente. La même question.", "subt": 2.0, "subtop": 1040,
   "say": "Un SMS, un e-mail, un message privé. La même cliente, la même question."},
  {"k": "words", "bg": "nuit", "title": "Vous répondez où~? [Partout.]", "size": 132, "top": 520, "say": "Et vous répondez où ? Partout. Trois fois."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Choisissez [un canal]", "size": 124, "sub": "Celui que vous lisez vraiment.", "say": "Un : choisissez un seul canal, celui que vous lisez vraiment."},
  {"k": "note", "bg": "creme", "title": "Et dites-le [une fois]", "size": 88, "y": 600, "head": "Message prêt à copier",
   "lines": ["Merci pour votre message.", "Pour que rien ne se perde,", "écrivez-moi ici, désormais."],
   "say": "Deux : dites-le une fois, gentiment. Pour que rien ne se perde, écrivez-moi ici, désormais."},
  {"k": "end", "bg": "marine", "title": G("On vous écrit", "par combien de canaux&nbsp;?"), "say": "Et vous, on vous écrit par combien de canaux ?"},
 ]),
"d29": tt("2026-12-29", 18, "lien-de-visio-avec-la-confirmation", "aube", D + "le lien de visio part avec la confirmation, sans que vous l'envoyiez.", [
  {"k": "hook", "bg": "sauge", "title": "«~Vous m'envoyez [le lien~?~»]", "size": 132, "top": 430, "sub": "Cinq minutes avant la visio.", "subt": 2.0, "subtop": 1040,
   "say": "« Vous m'envoyez le lien ? » Cinq minutes avant la visio."},
  {"k": "notifs", "bg": "creme", "title": "Avec GuidPilot, [il est déjà parti]", "size": 84, "clock": "13:55", "date": "mardi 29 décembre",
   "items": [("✉️", "Confirmation de réservation", "Visio · 14:00", "Lien Google Meet inclus")],
   "say": "Avec GuidPilot, le lien Google Meet part avec la confirmation de réservation. Elle l'a déjà."},
  {"k": "words", "bg": "bleu", "title": "Vous, vous préparez [la séance.]", "size": 124, "top": 520, "say": "Ces cinq minutes, vous les gardez pour préparer la séance."},
  {"k": "end", "bg": "marine", "title": G("Vos liens de visio,", "vous les envoyez à la main&nbsp;?"), "say": "Et vous, vos liens de visio, vous les envoyez à la main ?"},
 ]),
# ---------- mercredi 30/12 ----------
"c30": tt("2026-12-30", 10, "quelle-formation", "cocon", C + "« Vous avez fait quelle formation ? » Répondez en faits, et écrivez-le sur votre page.", [
  {"k": "hook", "bg": "or", "title": "«~Vous avez fait [quelle formation~?~»]", "size": 120, "top": 430, "sub": "Premier message. Avant de réserver.", "subt": 2.2, "subtop": 1100,
   "say": "« Vous avez fait quelle formation ? » Premier message, avant de réserver."},
  {"k": "words", "bg": "nuit", "title": "Ce n'est pas [de la méfiance.]", "size": 128, "top": 500, "say": "Ce n'est pas de la méfiance. Elle a besoin d'être rassurée."},
  {"k": "chat", "bg": "sable", "title": "Répondez [en faits]", "size": 92, "y": 620,
   "items": [("in", "Vous avez fait quelle formation&nbsp;?"), ("out", "Formée en 2019, deux ans de pratique encadrée. Tout est sur ma page.")],
   "say": "Répondez en faits : où, quand, combien de temps. Deux phrases suffisent."},
  {"k": "words", "bg": "sauge", "title": "Puis écrivez-le [sur votre page.]", "size": 120, "top": 500, "say": "Puis écrivez-le sur votre page. La prochaine le lira avant."},
  {"k": "end", "bg": "marine", "title": G("On vous a déjà", "posé la question&nbsp;?"), "say": "On vous a déjà posé la question ?"},
 ]),
"d30": tt("2026-12-30", 18, "vos-reseaux-sur-votre-page", "elan", D + "vos liens Instagram et TikTok affichés sur votre page de réservation.", [
  {"k": "hook", "bg": "nuit", "title": "Elle découvre votre page. [Elle ne réserve pas.]", "size": 116, "top": 430, "sub": "Pas tout de suite.", "subt": 2.2, "subtop": 1100,
   "say": "Elle découvre votre page de réservation. Mais elle ne réserve pas tout de suite."},
  {"k": "tiles", "bg": "marine", "title": "Avec GuidPilot, [sur votre page]",
   "items": [("📸", "Votre Instagram"), ("🎵", "Votre TikTok"), ("⭐", "Vos avis"), ("📅", "Vos créneaux")],
   "say": "Avec GuidPilot, votre page affiche aussi vos liens Instagram et TikTok, à côté de vos avis et de vos créneaux."},
  {"k": "words", "bg": "sable", "title": "Elle vous suit. [Elle revient.]", "size": 136, "top": 520, "say": "Elle vous suit. Et elle revient quand elle est prête."},
  {"k": "end", "bg": "marine", "title": G("Votre page mène", "vers vos réseaux&nbsp;?"), "say": "Et votre page, elle mène vers vos réseaux ?"},
 ]),
# ---------- jeudi 31/12 ----------
"c31": tt("2026-12-31", 10, "reservation-en-double", "aube", C + "elle a réservé et réglé deux fois le même créneau ? Prévenez-la avant qu'elle s'en aperçoive.", [
  {"k": "hook", "bg": "sauge", "title": "Elle a réservé [deux fois.]", "size": 136, "top": 430, "sub": "Même jour, même heure. Réglé deux fois.", "subt": 2.0, "subtop": 1040,
   "say": "Elle a réservé deux fois. Même jour, même heure. Et elle a réglé deux fois."},
  {"k": "words", "bg": "nuit", "title": "Elle ne l'a pas [encore vu.]", "size": 132, "top": 520, "say": "Elle ne l'a pas encore vu. Vous, si."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Prévenez-la [la première]", "size": 116, "sub": "Avant qu'elle s'inquiète.", "say": "Un : prévenez-la la première, avant qu'elle s'inquiète."},
  {"k": "num", "bg": "or", "n": "2", "title": "Remboursez [le doublon]", "size": 120, "sub": "Tout de suite, sans attendre la séance.", "say": "Deux : remboursez le doublon tout de suite, sans attendre la séance."},
  {"k": "num", "bg": "bleu", "n": "3", "title": "Confirmez [par écrit]", "size": 124, "sub": "« C'est fait. À lundi, 10 h. »", "say": "Trois : confirmez par écrit. C'est fait, à lundi."},
  {"k": "end", "bg": "marine", "title": G("Ça vous est", "déjà arrivé&nbsp;?"), "say": "Ça vous est déjà arrivé ?"},
 ]),
"d31": tt("2026-12-31", 18, "ce-qui-reste-a-encaisser", "pilote", D + "ce qui reste à encaisser, vu d'un coup d'œil avant de fermer l'année.", [
  {"k": "hook", "bg": "or", "title": "31~décembre. [Qui ne vous a pas réglé~?]", "size": 120, "top": 430, "sub": "Avant de fermer l'année.", "subt": 2.0, "subtop": 1100,
   "say": "Trente et un décembre. Avant de fermer l'année : qui ne vous a pas encore réglé ?"},
  {"k": "words", "bg": "nuit", "title": "Vous cherchez [dans vos messages~?]", "size": 124, "top": 500, "say": "Vous cherchez dans vos messages, et dans vos relevés ?"},
  {"k": "ticket", "bg": "creme", "title": "Avec GuidPilot, [d'un coup d'œil]", "size": 88, "y": 640, "kicker": "Tableau de bord", "head": "Vos règlements",
   "items": [("Encaissé", "✓"), ("À encaisser", "2 séances")],
   "say": "Avec GuidPilot, votre tableau de bord affiche ce qui reste à encaisser. Vous le voyez d'un coup d'œil, sans tableur."},
  {"k": "end", "bg": "marine", "title": G("Votre année est réglée", "jusqu'au bout&nbsp;?"), "say": "Et votre année, elle est réglée jusqu'au bout ?"},
 ]),
# ---------- vendredi 01/01 ----------
"c01": tt("2027-01-01", 10, "on-peut-se-tutoyer", "lofi", C + "« On peut se tutoyer ? » Les deux se défendent. Décidez votre règle avant qu'on vous le propose.", [
  {"k": "hook", "bg": "bleu", "title": "«~On peut [se tutoyer~?~»]", "size": 136, "top": 430, "sub": "Troisième séance. Elle sourit.", "subt": 2.0, "subtop": 1040,
   "say": "« On peut se tutoyer ? » Troisième séance, elle vous le propose en souriant."},
  {"k": "words", "bg": "nuit", "title": "Tu ou vous~? [Les deux se défendent.]", "size": 124, "top": 500, "say": "Tu ou vous ? Les deux se défendent."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Une règle, [la même pour toutes]", "size": 112, "sub": "Décidée avant, pas sur le moment.", "say": "Un : une règle, la même pour toutes, décidée avant."},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Répondez [avec le sourire]", "size": 116, "sub": "« J'aime garder le vous, c'est mon cadre. »", "say": "Deux : répondez avec le sourire. J'aime garder le vous, c'est mon cadre."},
  {"k": "end", "bg": "marine", "title": G("Et vous,", "tu ou vous&nbsp;?"), "say": "Et vous, tu ou vous ?"},
 ]),
"d01": tt("2027-01-01", 18, "ses-rendez-vous-dans-son-espace", "cocon", D + "votre cliente retrouve ses rendez-vous dans son espace, même sans l'e-mail.", [
  {"k": "hook", "bg": "nuit", "title": "«~J'ai perdu [l'e-mail de confirmation.~»]", "size": 116, "top": 430, "sub": "Elle ne sait plus l'heure.", "subt": 2.2, "subtop": 1100,
   "say": "« J'ai perdu l'e-mail de confirmation. » Et elle ne sait plus l'heure."},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [son espace]", "size": 88, "y": 640, "gap": 220,
   "items": [("1", "Elle se connecte", "À son espace sécurisé"), ("2", "Elle retrouve", "Date, heure, lien de visio"), ("3", "Vous", "Vous n'avez rien à renvoyer")],
   "say": "Avec GuidPilot, elle se connecte à son espace sécurisé. Elle y retrouve la date, l'heure et le lien de visio. Et vous n'avez rien à renvoyer."},
  {"k": "end", "bg": "marine", "title": G("On vous redemande", "souvent l'heure&nbsp;?"), "say": "Et vous, on vous redemande souvent l'heure ?"},
 ]),
# ---------- samedi 02/01 ----------
"c02": tt("2027-01-02", 10, "un-vocal-de-six-minutes", "elan", C + "un message vocal de six minutes reçu à 22 h ? Écoutez-le au calme, répondez par écrit.", [
  {"k": "hook", "bg": "or", "title": "Un vocal [de 6~minutes.]", "size": 140, "top": 430, "sub": "Reçu à 22 h. Elle attend.", "subt": 1.8, "subtop": 1040,
   "say": "Un message vocal de six minutes, reçu à vingt-deux heures."},
  {"k": "words", "bg": "nuit", "title": "Rien ne vous oblige [à répondre ce soir.]", "size": 120, "top": 500, "say": "Rien ne vous oblige à répondre ce soir."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Écoutez-le [demain]", "size": 128, "sub": "Au calme, à l'heure que vous choisissez.", "say": "Un : écoutez-le demain, au calme, à l'heure que vous choisissez."},
  {"k": "note", "bg": "creme", "title": "Répondez [par écrit]", "size": 92, "y": 600, "head": "Message prêt à copier",
   "lines": ["Merci pour votre message.", "Ce que vous me dites mérite un vrai moment.", "Voici mes prochains créneaux."],
   "say": "Deux : répondez par écrit. Ce que vous me dites mérite un vrai moment. Voici mes prochains créneaux."},
  {"k": "end", "bg": "marine", "title": G("Les longs vocaux,", "vous en recevez&nbsp;?"), "say": "Et vous, les longs vocaux, vous en recevez ?"},
 ]),
"d02": tt("2027-01-02", 18, "compte-rendu-en-audio", "aube", D + "votre compte rendu enregistré en audio, déposé dans l'espace de votre cliente.", [
  {"k": "hook", "bg": "sauge", "title": "Pas le temps [d'écrire~?]", "size": 140, "top": 430, "sub": "Le compte rendu attend depuis hier.", "subt": 1.8, "subtop": 1040,
   "say": "Pas le temps d'écrire ? Le compte rendu attend depuis hier."},
  {"k": "steps", "bg": "sable", "title": "Avec GuidPilot, [à voix haute]", "size": 88, "y": 640, "gap": 220,
   "items": [("1", "Vous enregistrez", "Votre compte rendu audio"), ("2", "Il arrive", "Dans son espace sécurisé"), ("3", "Elle l'écoute", "Quand elle veut")],
   "say": "Avec GuidPilot, vous enregistrez votre compte rendu en audio. Il arrive dans son espace sécurisé, et elle l'écoute quand elle veut."},
  {"k": "words", "bg": "bleu", "title": "Votre voix, [pas un pavé.]", "size": 136, "top": 520, "say": "Votre voix, plutôt qu'un pavé de texte."},
  {"k": "end", "bg": "marine", "title": G("Vous préférez", "écrire ou parler&nbsp;?"), "say": "Et vous, vous préférez écrire ou parler ?"},
 ]),
# ---------- dimanche 03/01 ----------
"c03": tt("2027-01-03", 10, "elle-ne-dit-presque-rien", "cocon", C + "elle ne dit presque rien depuis dix minutes ? Le silence n'est pas un échec.", [
  {"k": "hook", "bg": "nuit", "title": "Elle ne dit [presque rien.]", "size": 136, "top": 430, "sub": "Depuis dix minutes.", "subt": 1.8, "subtop": 1040,
   "say": "Elle ne dit presque rien. Depuis dix minutes."},
  {"k": "words", "bg": "bleu", "title": "Le silence [n'est pas un échec.]", "size": 128, "top": 500, "say": "Le silence n'est pas un échec."},
  {"k": "num", "bg": "sable", "n": "1", "title": "Une question [ouverte]", "size": 124, "sub": "« Qu'est-ce qui est le plus présent pour vous ? »", "say": "Un : une question ouverte. Qu'est-ce qui est le plus présent pour vous ?"},
  {"k": "num", "bg": "sauge", "n": "2", "title": "Laissez [le temps]", "size": 132, "sub": "Comptez jusqu'à cinq avant de reparler.", "say": "Deux : laissez le temps. Comptez jusqu'à cinq avant de reparler."},
  {"k": "end", "bg": "marine", "title": G("Les séances silencieuses,", "ça vous déstabilise&nbsp;?"), "say": "Et vous, les séances silencieuses, ça vous déstabilise ?"},
 ]),
"d03": tt("2027-01-03", 18, "votre-semaine-d-un-coup-d-oeil", "pilote", D + "votre semaine d'un coup d'œil, le dimanche soir.", [
  {"k": "hook", "bg": "bleu", "title": "Dimanche soir. [Votre semaine~?]", "size": 132, "top": 430, "sub": "Dans votre tête, ou sur papier ?", "subt": 2.0, "subtop": 1040,
   "say": "Dimanche soir. Votre semaine, elle est dans votre tête, ou sur papier ?"},
  {"k": "tiles", "bg": "marine", "title": "Avec GuidPilot, [d'un coup d'œil]",
   "items": [("📅", "Vos rendez-vous"), ("💻", "Visio ou cabinet"), ("💳", "Réglé ou à régler"), ("🕘", "Vos horaires")],
   "say": "Avec GuidPilot, votre agenda montre la semaine d'un coup d'œil : vos rendez-vous, en visio ou au cabinet, réglés ou à régler."},
  {"k": "words", "bg": "sable", "title": "Lundi, [rien ne vous surprend.]", "size": 128, "top": 520, "say": "Et lundi matin, rien ne vous surprend."},
  {"k": "end", "bg": "marine", "title": G("Vous préparez votre semaine", "quel jour&nbsp;?"), "say": "Et vous, vous préparez votre semaine quel jour ?"},
 ]),
}

ALL = {**REELS, **TT}
EXTRA = ["numérolog", "astrolog", "énergét", "magnét", "sophro", "hypno", "spirit", "noël", "99", "offre", "gratuit", "€", "carte bancaire"]

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "check":
        for k, s in TT.items():
            blob = (str(s)).lower(); bad = [w for w in v3.INTERDITS + EXTRA if w in blob]
            print(k, bad or "ok")
        for k, s in REELS.items():
            if k in ("ven", "dim"):
                blob = str(s).lower(); print(k, [w for w in ("99", "offre", "noël", "31 déc", "€") if w in blob] or "ok (sans offre)")
    elif a == "texts":
        out = {k: " ".join(sc["say"] for sc in s["scenes"]) for k, s in ALL.items()}
        print(json.dumps(out, ensure_ascii=False, indent=1)); print(sum(len(v) for v in out.values()), "caractères")
    else:
        v4.build(ALL[a], sys.argv[2])
