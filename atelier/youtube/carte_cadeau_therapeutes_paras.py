# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 08/12/2026 (thérapeutes)
PARAS = [
    # 0 accroche
    "« Vous faites des cartes cadeaux ? » En décembre, vos clientes veulent offrir une séance à une proche. Sans réponse prête, vous bricolez un bon le soir, ou le cadeau part ailleurs. Dans cette vidéo, vous allez préparer votre carte cadeau en répondant aux quatre questions de celle qui offre, avec un message prêt à copier.",
    # 1 question 1
    "Première question : « Qu'est-ce que je peux offrir ? » Proposez une ou deux prestations simples, par exemple une première séance de sophrologie d'une heure, ou une séance de Reiki. Pensez à celle qui la reçoit : souvent, elle ne vous connaît pas encore. Une séance découverte lui parle plus qu'un forfait de dix séances. Vous pouvez aussi proposer un montant.",
    # 2 question 2
    "Deuxième question : « Elle est valable combien de temps ? » Écrivez une durée de validité, par exemple six mois ou un an. Précisez comment on l'utilise : on réserve avec un code. Et ajoutez une règle simple si la séance est déplacée. Ces trois lignes vous évitent une discussion gênante au printemps.",
    # 3 CTA oral
    "Si ces conseils vous aident, abonnez-vous : deux vidéos par semaine pour les thérapeutes et les praticiennes du bien-être. Et jusqu'au trente et un décembre, Guide Pilote est à quatre-vingt-dix-neuf euros pour un an, payés une seule fois. Le lien est en première ligne de la description.",
    # 4 question 3
    "Troisième question : « Comment je la donne ? » Celle qui offre veut un joli cadeau : une carte à votre nom, avec un petit mot personnel. Et souvent, qu'elle arrive le jour de Noël, directement chez la personne qui la reçoit.",
    # 5 question 4
    "Quatrième question, celle que l'on oublie : « Et elle, comment elle fait ? » La personne qui reçoit la carte doit savoir trois choses : où réserver, combien de temps dure la séance, et si elle a lieu au cabinet ou à distance. Une ligne de plus sur la carte, et elle réserve sans vous écrire.",
    # 6 annonce
    "Reste à l'annoncer, sur vos réseaux et à vos clientes fidèles. Par exemple : « Cette année, offrez une séance de Reiki ou de sophrologie. La carte cadeau s'achète en ligne, elle est valable un an. Le lien est dans ma bio. » Et fixez une date limite d'achat, pour ne pas tout gérer le vingt-quatre au soir.",
    # 7 point d'attention
    "Un point d'attention : sur la carte, décrivez la séance, jamais un effet. La durée et le déroulé, pas une promesse comme « fini le stress ».",
    # 8 GuidPilot
    "Dans Guide Pilote, les cartes cadeaux existent déjà. Vous choisissez les séances ou les montants proposés, et la durée de validité. La carte s'achète depuis votre page et se règle en ligne. Le code arrive par e-mail, avec le petit mot de celle qui offre, et peut être envoyé le jour choisi. Ensuite, la personne réserve avec son code, depuis votre page.",
    # 9 récap
    "En résumé : une séance simple, pensée pour quelqu'un qui ne vous connaît pas. Des conditions écrites, avec une durée de validité. Et un message court pour l'annoncer, avec une date limite.",
    # 10 offre + fin
    "Pour la proposer dès cette année, commencez par les quatorze jours gratuits, sans carte bancaire. Et jusqu'au trente et un décembre, l'offre de Noël : un an de Guide Pilote pour quatre-vingt-dix-neuf euros, payés une seule fois, au lieu de vingt-neuf euros par mois, soit trois cent quarante-huit euros sur un an. Aucun prélèvement automatique : au bout d'un an, vous choisissez. Le lien est dans la description. Et abonnez-vous pour la prochaine vidéo.",
]
if __name__ == "__main__":
    import sys
    t = ' <break time="1.1s" /> '.join(PARAS)
    if len(sys.argv) > 1 and sys.argv[1] == "count":
        print(len(" ".join(PARAS).split()), "mots,", len(t), "caractères")
    else:
        print(t)
