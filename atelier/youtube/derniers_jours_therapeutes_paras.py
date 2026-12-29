# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 29/12/2026 (thérapeutes, offre de Noël, dernières heures)
PARAS = [
    # 0 accroche
    "Jeudi soir, à vingt-trois heures cinquante-neuf, l'offre de Noël de Guide Pilote s'arrête. Et vous ne savez pas encore si un logiciel est fait pour votre cabinet ? C'est normal. Dans cette vidéo, vous allez le savoir en dix minutes, avec un test en trois étapes. Sans carte bancaire.",
    # 1 les faits
    "D'abord, les faits. Jusqu'au jeudi trente et un décembre, un an de Guide Pilote, c'est quatre-vingt-dix-neuf euros, payés une seule fois, au lieu de vingt-neuf euros par mois, soit trois cent quarante-huit euros sur un an. Aucun prélèvement automatique. Et l'entrée reste la même : quatorze jours gratuits, sans carte bancaire.",
    # 2 CTA oral
    "Si ce test vous aide, abonnez-vous : deux vidéos par semaine pour les thérapeutes du bien-être. Le lien de l'offre est en première ligne de la description.",
    # 3 étape 1
    "Étape un, trois minutes : créez votre prestation principale. Par exemple, une séance de sophrologie d'une heure. Écrivez sa durée, son déroulé, le lieu, cabinet ou visio, et son tarif. Si vous n'arrivez pas à la décrire en quatre lignes, ce n'est pas l'outil : c'est votre fiche à clarifier. Et c'est déjà utile.",
    # 4 étape 2
    "Étape deux, trois minutes : réglez vos disponibilités de janvier. Vos jours de séance, vos horaires, et vos jours de repos. Une règle simple : on bloque d'abord le repos, ensuite on ouvre les créneaux.",
    # 5 étape 3
    "Étape trois, quatre minutes : ouvrez votre page comme si vous étiez une cliente. Est-ce que vous comprenez, en dix secondes, ce que vous proposez, combien de temps dure la séance, et comment réserver ? Puis comptez ce que cette page remplace dans votre semaine : les messages pour caler un rendez-vous, le lien de visio à envoyer, le paiement à vérifier, la facture à faire le soir.",
    # 6 décision
    "Maintenant, décidez, sans pression. Si la réponse est oui, prenez l'offre avant jeudi soir : vous pouvez la prendre pendant votre essai, et vos douze mois commencent à la fin de l'essai. Si c'est « pas encore », continuez simplement l'essai : il n'y a rien à annuler. Et si c'est non, vous n'avez rien à faire : aucune carte n'a été demandée.",
    # 7 dans un an
    "Et dans un an ? Vous choisissez : renouveler, passer au mois, ou arrêter en gardant vos données en lecture. Rien ne se fait sans vous.",
    # 8 récap
    "En résumé : une prestation écrite en quatre lignes. Vos disponibilités de janvier, le repos d'abord. Et votre page, vue comme une cliente. Dix minutes, et vous savez.",
    # 9 offre + fin
    "L'offre de Noël, c'est jusqu'au jeudi trente et un décembre : un an de Guide Pilote pour quatre-vingt-dix-neuf euros, payés une seule fois. Le lien est en première ligne de la description. Merci d'avoir suivi la chaîne cette année, et abonnez-vous pour les vidéos de janvier.",
]
if __name__ == "__main__":
    import sys
    t = ' <break time="1.1s" /> '.join(PARAS)
    if len(sys.argv) > 1 and sys.argv[1] == "count":
        print(len(" ".join(PARAS).split()), "mots,", len(t), "caractères")
        tot = sum(len(p) for p in PARAS)
        print("CTA à", round(sum(len(p) for p in PARAS[:2]) / tot * 100), "%")
    else:
        print(t)
