# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 15/12/2026 (thérapeutes, présentation)
PARAS = [
    # 0 accroche
    "« Bonjour, vous avez de la place cette semaine ? Et c'est combien, la séance ? » Vous recevez ce message entre deux rendez-vous, et vous y répondez le soir. Puis viennent le créneau, le paiement, l'adresse du cabinet. Dans cette vidéo, vous allez créer votre page de thérapeute et votre lien de réservation, en trois étapes. Et vous verrez ce que votre cliente voit de son côté.",
    # 1 pourquoi une page
    "Une page de réservation répond à votre place, même quand vous êtes en séance. Elle dit qui vous êtes, ce que vous proposez, combien cela coûte, et quand vous recevez. Votre cliente choisit, règle, et le rendez-vous arrive dans votre agenda.",
    # 2 étape 1
    "Étape un : votre présentation. Ajoutez votre nom, votre spécialité, une photo ou un logo, et trois ou quatre lignes pour dire qui vous recevez et comment se passe une séance. Décrivez la séance, jamais un résultat. Ajoutez vos liens Instagram et TikTok. Une phrase simple suffit, par exemple : « Sophrologue, je vous reçois au cabinet ou à distance. »",
    # 3 CTA oral
    "Si cette vidéo vous aide, abonnez-vous : deux vidéos par semaine pour les thérapeutes et les praticiennes du bien-être. Et jusqu'au trente et un décembre, Guide Pilote est à quatre-vingt-dix-neuf euros pour un an, payés une seule fois. Le lien est en première ligne de la description.",
    # 4 étape 2 prestations
    "Étape deux : vos prestations, une par type de séance. Une première séance d'une heure quinze. Une séance de suivi d'une heure. Une séance à distance, en visio. Pour chacune : un nom clair, la durée, le tarif et quelques lignes sur le déroulé. Et précisez toujours le lieu, au cabinet ou à distance : c'est la question que l'on vous pose le plus après le prix.",
    # 5 paiement, conditions, disponibilités
    "Ensuite, le paiement. Vous connectez votre compte Stripe pour la carte bancaire, et vous pouvez aussi proposer PayPal ou le virement. Pour limiter les rendez-vous non honorés, vous pouvez demander un acompte à la réservation. Écrivez vos conditions d'annulation, puis vos disponibilités : seulement les créneaux où vous recevez vraiment.",
    # 6 étape 3 partager
    "Étape trois : partagez votre lien. Dans votre bio Instagram et TikTok, dans votre signature d'e-mail, et en réponse aux messages que l'on vous envoie. Au lieu de réexpliquer vos tarifs, vous envoyez une phrase : « Tout est sur ma page, vous pouvez réserver directement. »",
    # 7 côté cliente
    "Voici ce que voit votre cliente. Elle ouvre votre page, choisit une séance de suivi, règle en ligne et reçoit sa confirmation par e-mail, puis un rappel avant le rendez-vous. Pour une séance à distance, le lien Google Meet est prêt. Si vous rédigez un compte rendu, elle le retrouve dans son espace client sécurisé. La facture se fait toute seule, et après la séance, une demande d'avis peut partir. Les avis s'affichent ensuite sur votre page.",
    # 8 récap
    "En résumé : une présentation courte, qui dit qui vous recevez. Une prestation par type de séance, avec le tarif, la durée et le lieu. Et un seul lien, partout où l'on vous écrit.",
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
