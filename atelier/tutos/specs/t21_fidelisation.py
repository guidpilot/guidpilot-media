"""Tuto 21 · Relancer vos clients (série « Aller plus loin »).
Vérifié le 30/11/2026 sur le compte de démonstration et en base : menu Fidélisation ; délai 30 / 60 / 90 jours ou personnalisé,
délai propre à une prestation (formulaire de prestation) ; « Me demander avant chaque envoi » activé par défaut ;
objet et message modifiables, variables {{prenom}} et {{praticien}}, bouton « Prendre rendez-vous » et lien de désinscription ajoutés ;
réponses envoyées à l'adresse du compte ; liste « À valider » (Envoyer, Ignorer, Tout envoyer) ; jamais de relance si un rendez-vous
est déjà pris, une relance par client tous les 30 jours au plus ; fiche client : interrupteur et « Relancer maintenant » ;
« Rendez-vous repris » = rendez-vous pris dans les 30 jours suivant la relance."""

CARD = " >> xpath=ancestor::*[contains(@class,'rounded')][1]"
DLG = "[role=dialog]"

TUTO = {
    "slug": "tuto-21-relancer-vos-clients",
    "num": 21, "range": (15, 23),
    "series": "Aller plus loin",
    "title": "Relancer vos clients",
    "subtitle": "Faire revenir les clients qui n'ont pas repris rendez-vous",
    "music": "cocon",
    "next": "Tuto 22 · Réaliser une étude numérologique",
    "scenes": [
        {"type": "intro",
         "voice": "Dans ce tutoriel, vous activez les relances : GuidPilot écrit pour vous aux clients qui n'ont pas repris rendez-vous depuis un certain temps."},
        {"type": "shot", "snap": "f1_fidelisation", "step": 1,
         "caption": "Ouvrez <b>Fidélisation</b> et <b>activez les relances</b>",
         "focus": ":text('Activer les relances')" + CARD, "zoom": 1.25, "click_sel": "main button[role=switch] >> nth=0",
         "voice": "Dans le menu, ouvrez Fidélisation, puis activez les relances. Chaque jour, GuidPilot repère les clients dont la dernière séance remonte au délai que vous avez choisi."},
        {"type": "shot", "snap": "f1_fidelisation", "step": 2,
         "caption": "Choisissez le <b>délai</b> : 30, 60 ou 90 jours",
         "focus": "main button:has-text('30 jours')", "focus2": "main button:has-text('Personnalisé')", "focus_pad": [44, 20, 0, 0], "zoom": 1.7,
         "voice": "Choisissez le délai avant la relance : trente, soixante ou quatre-vingt-dix jours, ou un délai personnalisé."},
        {"type": "shot", "snap": "f4_prestation", "step": None,
         "caption": "Un <b>délai différent</b> pour chaque prestation",
         "focus": f"{DLG} :text('Relance des clients')", "focus2": f"{DLG} :text('Délai par défaut') >> nth=0", "focus_pad": [16, 16, 0, 0], "zoom": 1.5,
         "voice": "Le rythme n'est pas le même pour toutes vos séances. En modifiant une prestation, vous pouvez lui donner son propre délai, ou ne pas relancer du tout après cette prestation."},
        {"type": "shot", "snap": "f1_fidelisation", "step": 3,
         "caption": "Gardez la main : <b>validez avant chaque envoi</b>",
         "focus": ":text('Me demander avant chaque envoi')" + CARD, "zoom": 1.25,
         "voice": "L'option Me demander avant chaque envoi est activée au départ : aucune relance ne part sans votre accord. Vous pourrez la désactiver plus tard pour que tout soit automatique."},
        {"type": "shot", "snap": "f1b_message", "step": 4,
         "caption": "Personnalisez l'<b>objet</b> et le <b>message</b>",
         "focus": ":text(\"Objet de l'e-mail\")", "focus2": "main textarea >> nth=0", "focus_pad": [12, 12, 0, 0], "zoom": 1.15,
         "voice": "Un message vous est proposé. Modifiez-le à votre façon : le prénom de votre client s'insère tout seul, et le bouton Prendre rendez-vous est ajouté automatiquement, avec un lien de désinscription."},
        {"type": "shot", "snap": "f2_apercu", "step": None,
         "caption": "Vérifiez le résultat avec l'<b>aperçu</b>",
         "focus": DLG, "zoom": 1.3,
         "voice": "Cliquez sur Aperçu pour voir l'e-mail tel que votre client le recevra. Il part en votre nom, et les réponses arrivent directement dans votre boîte."},
        {"type": "shot", "snap": "f1c_avalider", "step": 5,
         "caption": "Dans <b>À valider</b> : <b>Envoyer</b> ou <b>Ignorer</b>",
         "focus": ":text('Julien Moreau')" + CARD, "focus2": ":text('Sophie Lambert')" + CARD, "zoom": 1.2,
         "click_sel": "main button:has-text('Envoyer') >> nth=1",
         "voice": "Quand un client atteint le délai, sa relance apparaît dans À valider. Cliquez sur Envoyer, sur Ignorer, ou sur Tout envoyer. Un client qui a déjà repris rendez-vous n'est jamais relancé, et jamais plus d'une fois par mois."},
        {"type": "shot", "snap": "f3_client", "step": None,
         "caption": "Sur une fiche client : <b>exclure</b> ou <b>relancer maintenant</b>",
         "focus": ":text('Relancer automatiquement ce client')", "focus2": "button:has-text('Relancer maintenant')", "focus_pad": [50, 20, 0, 0], "zoom": 1.9,
         "voice": "Sur chaque fiche client, un interrupteur permet de ne jamais relancer cette personne, et le bouton Relancer maintenant envoie le message tout de suite."},
        {"type": "shot", "snap": "f1_fidelisation", "step": None, "kind": "result",
         "caption": "Suivez les <b>rendez-vous repris</b> après vos relances",
         "focus": ":text('Relances envoyées')" + CARD, "focus2": ":text('Rendez-vous repris') >> nth=0" + CARD, "zoom": 1.5,
         "voice": "En haut de la page, suivez vos relances envoyées, et les rendez-vous repris dans les trente jours qui suivent."},
        {"type": "recap",
         "items": ["Un délai de 30, 60 ou 90 jours", "Un message à votre image", "Votre accord avant chaque envoi",
                   "Les rendez-vous repris, en un coup d'œil"],
         "voice": "En résumé : choisissez un délai, personnalisez votre message, validez les relances, et suivez les rendez-vous repris."},
        {"type": "outro",
         "voice": "Dans le prochain tutoriel, vous réaliserez une étude numérologique."},
    ],
}
