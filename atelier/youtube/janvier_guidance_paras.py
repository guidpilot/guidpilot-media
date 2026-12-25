# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 25/12/2026 (guidance)
PARAS = [
    # 0 accroche
    "Premier janvier, neuf heures. Cinq demandes de tirage pour l'année. Une en visio, deux guidances écrites, deux guidances vocales. Votre délai ? Votre tarif ? Et la guidance de l'an dernier de cette cliente, où est-elle ? Dans cette vidéo, vous allez préparer votre activité de tarologue ou de voyante pour janvier, en rangeant trois tiroirs. Comptez environ une heure, avant le trente et un décembre.",
    # 1 tiroir 1 : formats
    "Premier tiroir : vos formats de consultation. Pour chacun, la visio, la guidance écrite et la guidance vocale, écrivez quatre informations : la durée, le tarif, ce que la cliente reçoit, et le délai de livraison. En janvier, les demandes de tirage pour l'année peuvent arriver ensemble. Un délai écrit, par exemple sous cinq jours, vous évite de promettre « ce soir » à tout le monde.",
    # 2 tiroir 2 : agenda
    "Deuxième tiroir : votre agenda. Bloquez d'abord vos jours de repos. Puis réservez des plages pour rédiger et enregistrer vos guidances, pas seulement pour les visios. Une guidance écrite prend du temps : si elle n'a pas sa place dans l'agenda, elle se fait le soir. Enfin, écrivez votre date de reprise dans votre message d'absence.",
    # 3 CTA oral
    "Si ces conseils vous aident, abonnez-vous : deux vidéos par semaine pour les tarologues, les voyantes et les médiums. Et jusqu'au trente et un décembre, Guide Pilote est à quatre-vingt-dix-neuf euros pour un an, payés une seule fois. Le lien est en première ligne de la description.",
    # 4 tiroir 3 : l'année 2026
    "Troisième tiroir : votre année deux mille vingt-six. Trois vérifications. Un : chaque guidance livrée est rangée au nom de la cliente, pour la retrouver si elle revient en janvier. Deux : les paiements encore en attente sont relancés, une seule fois, avec un message court. Trois : vos factures de l'année sont rangées ensemble, prêtes pour votre comptable. En cas de doute, demandez-lui conseil.",
    # 5 message de voeux
    "Une fois les tiroirs rangés, un dernier geste : un message de vœux à vos clientes, sans rien leur vendre. Trois lignes : merci pour leur confiance, votre date de reprise, et le lien de votre page pour réserver. Aucune promesse sur l'année qui vient : vous parlez de vos consultations, jamais d'un résultat.",
    # 6 GuidPilot
    "Dans Guide Pilote, ces trois tiroirs sont au même endroit. Chaque prestation affiche son format, sa durée, son tarif et son déroulé sur votre page. Vos jours et horaires se règlent dans vos disponibilités. Les guidances écrites et vocales sont rangées dans la fiche de chaque cliente, et dans son espace privé. Les factures sont numérotées automatiquement, et le tableau de bord montre ce qui reste à encaisser, avec un rappel de paiement en un clic.",
    # 7 récap
    "En résumé : des formats écrits, avec leur délai de livraison. Un agenda qui garde du temps pour rédiger. Et une année deux mille vingt-six rangée, avant le premier janvier.",
    # 8 offre + fin
    "Pour commencer janvier équipée, démarrez par les quatorze jours gratuits, sans carte bancaire. Et jusqu'au trente et un décembre, l'offre de Noël : un an de Guide Pilote pour quatre-vingt-dix-neuf euros, payés une seule fois, au lieu de vingt-neuf euros par mois, soit trois cent quarante-huit euros sur un an. Vous pouvez la prendre pendant votre essai : vos douze mois commencent à la fin de l'essai. Aucun prélèvement automatique : au bout d'un an, vous choisissez la suite. Le lien est dans la description. Et abonnez-vous pour la prochaine vidéo.",
]
if __name__ == "__main__":
    import sys
    t = ' <break time="1.1s" /> '.join(PARAS)
    if len(sys.argv) > 1 and sys.argv[1] == "count":
        print(len(" ".join(PARAS).split()), "mots,", len(t), "caractères")
    else:
        print(t)
