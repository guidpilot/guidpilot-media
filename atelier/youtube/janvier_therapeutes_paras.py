# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 22/12/2026 (thérapeutes)
PARAS = [
    # 0 accroche
    "« Vous reprenez quand ? » « C'est toujours le même tarif ? » « Vous pouvez me renvoyer ma facture ? » Trois messages, le deux janvier, avant votre première séance. Dans cette vidéo, vous allez préparer votre cabinet pour janvier en trois réglages : votre agenda, vos tarifs et vos factures. Une heure en décembre, et chaque message trouve sa réponse en une phrase.",
    # 1 agenda
    "Premier réglage : votre agenda. Commencez par bloquer ce qui ne se négocie pas : vos jours de repos et vos congés de janvier. Ensuite seulement, ouvrez vos créneaux des quatre premières semaines. Début janvier, beaucoup de personnes prennent de bonnes résolutions : vos créneaux doivent déjà être visibles. Gardez aussi un créneau libre par semaine, pour les imprévus. Et écrivez votre date de reprise dans votre message d'absence.",
    # 2 tarifs
    "Deuxième réglage : vos tarifs. Décidez-les maintenant, pas le cinq janvier au téléphone. Si un tarif change, annoncez-le à l'avance, par écrit, avec sa date. Les séances déjà réservées restent au tarif prévu. Puis relisez chaque prestation : sa durée, son déroulé, le lieu, cabinet ou visio, et son tarif. Quatre informations écrites, et la question « c'est combien ? » ne se pose plus.",
    # 3 CTA oral
    "Si ces conseils vous aident, abonnez-vous : deux vidéos par semaine pour les thérapeutes et les praticiennes du bien-être. Et jusqu'au trente et un décembre, Guide Pilote est à quatre-vingt-dix-neuf euros pour un an, payés une seule fois. Le lien est en première ligne de la description.",
    # 4 factures
    "Troisième réglage : vos factures. Avant le premier janvier, trois vérifications. Un : chaque paiement de l'année est noté, au même endroit. Deux : les paiements encore en attente sont relancés, une seule fois, avec un message court. Trois : vos factures de l'année sont rangées ensemble, prêtes pour votre comptable. Et en janvier, gardez une numérotation qui se suit, sans trou ni doublon. En cas de doute, demandez à votre comptable.",
    # 5 le cadeau
    "Ces trois réglages, c'est le cadeau que vous vous faites cette année. Notez-le dans votre agenda comme un vrai rendez-vous : une heure, par exemple le vingt-huit décembre à dix heures, avec votre cabinet. Téléphone en silencieux, un café, et cette liste.",
    # 6 GuidPilot
    "Dans Guide Pilote, ces trois réglages se font au même endroit. Vos jours et horaires de séance se règlent dans vos disponibilités. Chaque prestation affiche sa durée, son déroulé, son format et son tarif sur votre page. Les factures sont numérotées automatiquement, à la suite, et rangées au même endroit. Et le tableau de bord montre ce qui reste à encaisser, avec un rappel de paiement en un clic.",
    # 7 récap
    "En résumé : un agenda ouvert pour janvier, avec vos repos bloqués d'abord. Des tarifs décidés et écrits, sur chaque prestation. Et des factures vérifiées, avant le premier janvier.",
    # 8 offre + fin
    "Pour commencer janvier équipée, démarrez par les quatorze jours gratuits, sans carte bancaire. Et jusqu'au trente et un décembre, l'offre de Noël : un an de Guide Pilote pour quatre-vingt-dix-neuf euros, payés une seule fois, au lieu de vingt-neuf euros par mois, soit trois cent quarante-huit euros sur un an. Vous pouvez la prendre pendant votre essai : vos douze mois commencent à la fin de l'essai. Aucun prélèvement automatique : au bout d'un an, vous choisissez. Le lien est dans la description. Et abonnez-vous pour la prochaine vidéo.",
]
if __name__ == "__main__":
    import sys
    t = ' <break time="1.1s" /> '.join(PARAS)
    if len(sys.argv) > 1 and sys.argv[1] == "count":
        print(len(" ".join(PARAS).split()), "mots,", len(t), "caractères")
    else:
        print(t)
