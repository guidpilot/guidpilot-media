"""Carrousels (1080x1350) et stories (1080x1920) de la semaine du 21 au 27/12/2026 (semaine de Noël, lot lancé à la main
par Normane le 20/12 : souhaiter de bonnes fêtes, ne pas répéter ce qui a déjà été fait). Habillages du lot du 30/11.

 mar 22 10h · CONSEIL thérapeutes · sophrologue, Reiki, réflexologue · « Le 1er janvier, vos factures repartent à 001 ? » ·
              administratif · contexte : changement d'année · question · règle + 2 façons + à éviter / préférez · papier
 jeu 24 10h · VŒUX · tous · « Ce soir, on ne vous donne aucun conseil » · 4 slides · Noël · aucune offre
Stories : calendrier de l'Avent J21 → J24 (12h30, fin de l'engagement du 22/11), vœux le 24 (16h) et le 25 (12h30),
offre de Noël à 16h (sauf 24 et 25), 20h = teaser les jours de post (sauf 24 et 25).
Usage : python3 carrousels/gen_semaine_2026-12-21.py <dossier_sortie>
"""
import importlib.util, pathlib, sys
P = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("base", P / "gen_semaine_2026-11-30.py"); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
mk, no, pa, st, avent, offre, teaser = b.mk, b.no, b.pa, b.st, b.avent, b.offre, b.teaser

OF = '<div class="of">🎁 Jusqu’au 31 décembre : <b>1 an de GuidPilot pour 99 €</b>, payé une fois, après 14 jours d’essai sans carte. Lien en bio.</div>'
T1, T2 = 8, 4

b.CAR = {
 "mar-22_carrousel-factures-au-1er-janvier": [
  pa("Question de fin d’année", f'<h1>{mk("Le 1er janvier, vos factures [repartent à 001 ?]")}</h1><p>Sophrologue, praticienne Reiki, réflexologue : une règle, et deux façons de faire.</p>', 1, T1),
  pa("Ce qu’on entend", f'<div class="q">{mk("« Nouvelle année, je recommence à 1, non ? »")}</div><p>C’est possible. Mais pas n’importe comment : deux factures ne portent jamais le même numéro.</p>', 2, T1),
  pa("La règle", f'<h2>{mk("Une suite [sans trou ni doublon]")}</h2><p>Chaque facture a un numéro unique. Les numéros se suivent, dans l’ordre des dates.</p>', 3, T1),
  pa("Option 1", f'<h2>{mk("Vous [continuez]")}</h2><div class="msg">… 147, 148, 149<br>puis en janvier&nbsp;: <u>150, 151…</u></div><p>Le plus simple : rien ne change.</p>', 4, T1),
  pa("Option 2", f'<h2>{mk("Vous repartez, [avec l’année devant]")}</h2><div class="msg">… 2026-149<br>puis en janvier&nbsp;: <u>2027-001, 2027-002…</u></div><p>L’année dans le numéro rend chaque facture unique.</p>', 5, T1),
  pa("Le piège", f'<h2>{mk("Repartir à 1, [sans l’année]")}</h2><div class="no"><b>À éviter</b>{mk("« Facture n° 1 » en 2026, puis « Facture n° 1 » en 2027.")}</div><div class="yes"><b>Préférez</b>{mk("« 2027-001 », ou la suite de vos numéros.")}</div>', 6, T1),
  pa("Et une facture fausse ?", f'<h2>{mk("On ne la [supprime pas]")}</h2><p>On l’annule par un avoir, puis on en émet une nouvelle. En cas de doute, votre comptable tranche.</p>', 7, T1,
     gp="Vos factures sont numérotées automatiquement, dans l’ordre, et rangées avec chaque séance."),
  pa("Et vous ?", f'<h1>{mk("Vous continuez, [ou vous repartez ?]")}</h1><p>Enregistrez ce post pour le 1er janvier.</p>{OF}', 8, T1),
 ],
 "jeu-24_carrousel-joyeux-noel": [
  no("no3", f'<div class="nk">24 décembre</div><h1>{mk("Ce soir, on ne vous donne [aucun conseil.]")}</h1><p>Juste quelques mots, pour vous.</p>', 1, T2, 41),
  no("no1", f'<h2>{mk("Toute l’année, vous avez [écouté, rassuré, accompagné.]")}</h2><p>Des séances tôt le matin. Des messages tard le soir. Des clientes que vous n’oubliez pas.</p>', 2, T2, 42),
  no("no2", f'<h2>{mk("Ce soir, [c’est votre tour.]")}</h2><p>Le téléphone dans une autre pièce. Les messages attendront. Vos clientes comprendront.</p>', 3, T2, 43),
  no("no3", f'<h1>{mk("[Joyeux Noël,] à vous et à ceux que vous aimez.")}</h1><p>De la part de GuidPilot. 🎄</p>', 4, T2, 44),
 ],
}

def rep(cls, kicker, title, sub, reply, small, seed, size=104):
    return st(cls, f'<div class="nk">{kicker}</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">{reply}<small>{small}</small></div>', seed)

b.STO = {
 # lundi 21 — guidance
 "lun-21_1230_avent-j21": avent(21, "no2", "Jour 21 · guidance", "Regardez ce que la caméra montre [derrière vous]", "Avant une visio : un fond rangé, une lumière de face. Elle ne regardera que vous."),
 "lun-21_1600_noel-10-jours": offre("no1", "Il reste [10 jours]", "1 an de GuidPilot pour 99 €, payé une fois. Ensuite, c’est 29 € par mois, soit 348 € l’année.", 141),
 "lun-21_2000_teaser-c-est-urgent": teaser("no3", "Reel", "24 décembre, 18:40. [« C’est urgent. »]", "Trois réflexes, et la réponse à copier.", 142),
 # mardi 22 — thérapeutes
 "mar-22_1230_avent-j22": avent(22, "no1", "Jour 22 · thérapeutes", "Chauffez la pièce [20 minutes avant]", "En décembre, elle arrive du froid. Une pièce tiède, et la séance a déjà commencé."),
 "mar-22_1600_noel-27-centimes": offre("no2", "99 € l’année, c’est [27 centimes par jour]", "1 an de GuidPilot, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 143, 100),
 "mar-22_2000_teaser-factures": teaser("no3", "post", "Le 1er janvier, vos factures [repartent à 001 ?]", "Une règle, et deux façons de faire.", 144),
 # mercredi 23 — guidance
 "mer-23_1230_avent-j23": avent(23, "no2", "Jour 23 · guidance", "Notez 3 phrases de clientes [qui vous ont touchée]", "Gardez-les pour vous. Vous les relirez un jour de doute."),
 "mer-23_1600_noel-une-question": rep("no1", "Offre de Noël 🎁", "Une question [avant de vous décider ?]", "1 an de GuidPilot pour 99 €, payé une fois, jusqu’au 31 décembre.", "Répondez à cette story 💬", "Je lis toutes les réponses.", 145),
 "mer-23_2000_teaser-numerologue": teaser("no3", "Reel", "Numérologue : [« C’est quoi, mon année 2027 ? »]", "Le studio de numérologie, en 3 étapes.", 146),
 # jeudi 24 — vœux
 "jeu-24_1230_avent-j24": avent(24, "no3", "Jour 24 · pour vous", "Ce soir, [coupez les notifications]", "Dernière case du calendrier. Vos clientes comprendront. Merci de l’avoir suivi."),
 "jeu-24_1600_bon-reveillon": st("no1", f'<div class="nk">24 décembre</div><h1 style="font-size:104px">{mk("Ce soir, on ne vous parle pas de l’offre. [Bon réveillon.]")}</h1><p>À vous, qui prenez soin des autres toute l’année.</p>', 147),
 # vendredi 25 — Noël
 "ven-25_1230_joyeux-noel": st("no2", f'<div class="nk">25 décembre</div><h1 style="font-size:150px">{mk("[Joyeux Noël] 🎄")}</h1><p>À vous, et à ceux que vous aimez. De la part de GuidPilot.</p>', 148),
 # samedi 26
 "sam-26_1230_question-avent": rep("no2", "Calendrier de l’Avent", "24 astuces. [Laquelle avez-vous gardée ?]", "La photo de l’entrée, le verre d’eau, l’heure de fin dans l’agenda…", "Répondez à cette story 💬", "Je lis toutes les réponses.", 149),
 "sam-26_1600_noel-pendant-l-essai": offre("no1", "Il reste [5 jours.] L’offre se prend pendant l’essai", "Un compte créé aujourd’hui, sans carte bancaire. Puis 99 € pour 12 mois, avant le 31 décembre.", 150, 92),
 "sam-26_2000_teaser-coulisses": teaser("no3", "Reel", "Cet automne, on a changé [trois choses]", "La première, à cause d’un bouton.", 151),
 # dimanche 27
 "dim-27_1230_question-2027": rep("no2", "Question du dimanche", "2027, pour votre activité, [en un mot ?]", "Calme, pleine, organisée, nouvelle…", "Répondez à cette story 💬", "Je lis toutes les réponses.", 152),
 "dim-27_1600_noel-jeudi-minuit": offre("no3", "Jeudi 31, minuit : [la dernière minute]", "1 an de GuidPilot pour 99 €, payé une fois. Ensuite, l’offre n’est plus proposée.", 153, 100),
 "dim-27_2000_teaser-4-jours": teaser("no1", "Reel", "Il reste 4 jours. [Trop tard pour commencer ?]", "Non. Et voici pourquoi.", 154),
}

def _nb(h):
    for a, c in ((" ?", "&nbsp;?"), (" !", "&nbsp;!"), (" :", "&nbsp;:"), (" ;", "&nbsp;;"), (" €", "&nbsp;€"), ("« ", "«&nbsp;"), (" »", "&nbsp;»")):
        h = h.replace(a, c)
    return h
b.CAR = {k: [_nb(x) for x in v] for k, v in b.CAR.items()}
b.STO = {k: _nb(v) for k, v in b.STO.items()}

if __name__ == "__main__":
    b.main(sys.argv[1])
