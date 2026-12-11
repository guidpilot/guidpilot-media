# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 11/12/2026 (guidance, présentation)
PARAS = [
    # 0 accroche
    "« Bonsoir, c'est combien un tirage, et comment je réserve ? » Vous recevez ce message plusieurs fois par semaine, souvent le soir. Puis viennent le créneau, le paiement, le lien de la visio. Dans cette vidéo, vous allez créer votre page de tarologue ou de voyante, avec réservation et paiement en ligne, en trois étapes. Et vous verrez ce que votre cliente voit de son côté.",
    # 1 pourquoi une page
    "Une page de réservation répond aux questions avant qu'on vous les pose : qui vous êtes, ce que vous proposez, combien cela coûte, et quand vous êtes disponible. Votre cliente choisit, règle, et le rendez-vous arrive dans votre agenda.",
    # 2 étape 1
    "Étape un : votre présentation. Ajoutez votre nom, votre spécialité, une photo ou un logo, et trois ou quatre lignes pour dire à qui vous vous adressez. Ajoutez vos liens Instagram et TikTok. Une phrase simple suffit, par exemple : « Tarologue, je vous accompagne en visio ou par guidance écrite. »",
    # 3 CTA oral
    "Si cette vidéo vous aide, abonnez-vous : deux vidéos par semaine pour les praticiennes en guidance. Et jusqu'au trente et un décembre, Guide Pilote est à quatre-vingt-dix-neuf euros pour un an, payés une seule fois. Le lien est en première ligne de la description.",
    # 4 étape 2 prestations
    "Étape deux : vos prestations, une par format. Un tirage en visio de quarante-cinq minutes. Une guidance écrite. Une guidance vocale. Pour chacune : un nom clair, la durée, le tarif et quelques lignes sur le déroulé. Pour l'écrit et le vocal, précisez sous combien de jours vous livrez : c'est la question que l'on vous pose le plus après le prix.",
    # 5 paiement, conditions, disponibilités
    "Ensuite, le paiement. Vous connectez votre compte Stripe pour la carte bancaire, et vous pouvez aussi proposer PayPal ou le virement. Vous pouvez demander un acompte plutôt que le montant complet. Écrivez vos conditions d'annulation, puis vos disponibilités : seulement les créneaux où vous voulez vraiment consulter.",
    # 6 étape 3 partager
    "Étape trois : partagez votre lien. Dans votre bio Instagram et TikTok, dans votre signature d'e-mail, et en réponse aux messages privés. Au lieu de réexpliquer vos tarifs, vous envoyez une phrase : « Tout est sur ma page, vous pouvez réserver directement. »",
    # 7 côté cliente
    "Voici ce que voit votre cliente. Elle ouvre votre page, choisit une guidance écrite, règle en ligne et reçoit sa confirmation par e-mail. Pour une visio, le lien Google Meet est prêt. Pour une guidance écrite ou vocale, elle la retrouve dans son espace client sécurisé. La facture se fait toute seule, et après la consultation, une demande d'avis peut partir. Les avis s'affichent ensuite sur votre page.",
    # 8 récap
    "En résumé : une présentation courte, qui dit à qui vous vous adressez. Une prestation par format, avec le tarif, la durée et le délai de livraison. Et un seul lien, partout où l'on vous écrit.",
    # 9 offre + fin
    "Pour créer votre page, commencez par les quatorze jours gratuits, sans carte bancaire. Et jusqu'au trente et un décembre, l'offre de Noël : un an de Guide Pilote pour quatre-vingt-dix-neuf euros, payés une seule fois, au lieu de vingt-neuf euros par mois, soit trois cent quarante-huit euros sur un an. Aucun prélèvement automatique : au bout d'un an, vous choisissez. Le lien est dans la description. Et abonnez-vous pour la prochaine vidéo.",
]
if __name__ == "__main__":
    import sys
    t = ' <break time="1.1s" /> '.join(PARAS)
    if len(sys.argv) > 1 and sys.argv[1] == "count":
        w = [len(p.split()) for p in PARAS]
        print(sum(w), "mots,", len(t), "caractères", w, "CTA à", f"{sum(w[:3]) / sum(w):.0%}")
    else:
        print(t)
