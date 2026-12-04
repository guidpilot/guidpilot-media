# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 04/12/2026
PARAS = [
    # 0 accroche
    "« Je voudrais offrir une guidance à ma sœur pour Noël. C'est possible ? » En décembre, ce message arrive souvent. Si vous improvisez, vous bricolez un bon cadeau le soir, ou la personne cherche ailleurs. Dans cette vidéo, vous saurez préparer votre carte cadeau en quatre décisions, avec un message prêt à copier pour l'annoncer.",
    # 1 décision 1
    "Première décision : ce que l'on offre. Choisissez une ou deux prestations simples, par exemple une guidance écrite, ou un tirage en visio de trente minutes. Le format compte : une guidance écrite se reçoit à distance, un tirage en visio demande de caler un rendez-vous. Vous pouvez aussi proposer un montant, que la personne utilise comme elle veut.",
    # 2 décision 2
    "Deuxième décision : les conditions, écrites dès le départ. Une durée de validité, par exemple six mois ou un an. La façon de l'utiliser : on réserve avec un code. Et une règle claire si le rendez-vous est déplacé. Ces trois lignes évitent les malentendus au printemps, quand la carte ressort d'un tiroir.",
    # 3 CTA oral
    "Si ces conseils vous aident, abonnez-vous : deux vidéos par semaine pour les praticiennes en guidance. Et jusqu'au trente et un décembre, Guide Pilote est à quatre-vingt-dix-neuf euros pour un an, payés une seule fois. Le lien est en première ligne de la description.",
    # 4 décision 3
    "Troisième décision : la façon dont la carte arrive. Celle qui offre veut quelque chose de joli à donner : une carte à votre nom, avec un petit mot personnel. Et pensez à la date : certaines préfèrent que la carte arrive le jour de Noël, directement chez la personne qui la reçoit.",
    # 5 décision 4
    "Quatrième décision : l'annoncer. Un message court, sur vos réseaux et à vos clientes fidèles. Par exemple : « Pour Noël, vous pouvez offrir une guidance. La carte cadeau s'achète en ligne, et elle est valable un an. Le lien est dans ma bio. » Et fixez une date limite d'achat, pour ne pas tout gérer le vingt-quatre au soir.",
    # 6 point d'attention
    "Un dernier point : sur la carte, décrivez le format, jamais un résultat. On offre un moment d'écoute et une guidance, pas une réponse garantie.",
    # 7 GuidPilot
    "Dans Guide Pilote, les cartes cadeaux existent déjà. Vous choisissez les prestations ou les montants proposés, et la durée de validité. La carte s'achète depuis votre page et se règle en ligne. Le code arrive par e-mail, avec le petit mot de celle qui offre, et peut être envoyé le jour choisi. Ensuite, la personne réserve avec son code.",
    # 8 récap
    "En résumé : une ou deux prestations simples à offrir. Des conditions écrites, avec une durée de validité. Et un message court pour l'annoncer, avec une date limite.",
    # 9 offre + fin
    "Pour la mettre en place cette année, commencez par les quatorze jours gratuits, sans carte bancaire. Et jusqu'au trente et un décembre, l'offre de Noël : un an de Guide Pilote pour quatre-vingt-dix-neuf euros, payés une seule fois, au lieu de vingt-neuf euros par mois, soit trois cent quarante-huit euros sur un an. Aucun prélèvement automatique : au bout d'un an, vous choisissez. Le lien est dans la description. Et abonnez-vous pour la prochaine vidéo.",
]
if __name__ == "__main__":
    import sys
    t = ' <break time="1.1s" /> '.join(PARAS)
    if len(sys.argv) > 1 and sys.argv[1] == "count":
        print(len(" ".join(PARAS).split()), "mots,", len(t), "caractères")
    else:
        print(t)
