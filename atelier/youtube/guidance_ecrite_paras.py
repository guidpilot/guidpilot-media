# Texte de la voix off (« Guide Pilote » écrit pour la prononciation) — vidéo du 01/01/2027 (guidance, conseil)
PARAS = [
    # 0 accroche
    "« J'ai lu votre guidance trois fois. Je ne sais toujours pas quoi en retenir. » Ce message, aucune tarologue n'a envie de le recevoir. Souvent, le tirage était juste. C'est la forme qui a perdu la cliente. Dans cette vidéo, vous allez rédiger une guidance écrite claire et professionnelle, avec une structure en cinq parties, lisible sur un téléphone.",
    # 1 partie 1 : sa question
    "Première partie : sa question, avec ses mots. En deux lignes, reformulez ce qu'elle vous a demandé. Elle se sent écoutée, et vous gardez le fil : chaque paragraphe qui suit répond à cette question, et à rien d'autre.",
    # 2 partie 2 : le tirage
    "Deuxième partie : le tirage. Nommez le jeu utilisé et les cartes sorties, dans l'ordre. Une ligne par carte suffit. Votre cliente comprend d'où vient votre lecture, et elle pourra la relire dans six mois sans se demander ce que vous aviez vu.",
    # 3 CTA oral
    "Si ces conseils vous aident, abonnez-vous : deux vidéos par semaine pour les tarologues, les voyantes et les médiums. Et enregistrez cette vidéo pour votre prochaine guidance.",
    # 4 partie 3 : la lecture
    "Troisième partie : la lecture. C'est le cœur de la guidance. Faites des paragraphes courts, trois ou quatre lignes, avec un petit titre pour chacun. Sur un téléphone, un bloc de vingt lignes ne se lit pas : il se survole.",
    # 5 partie 4 : les pistes
    "Quatrième partie : ce qu'elle peut faire. Deux ou trois pistes concrètes, formulées comme des possibilités, jamais comme des certitudes. Évitez « il reviendra en mars ». Préférez « ce tirage vous invite à… ». Et pour la santé, l'argent ou une question juridique, renvoyez vers un professionnel.",
    # 6 partie 5 : le cadre
    "Cinquième partie : le cadre et la suite. Une phrase pour rappeler qu'une guidance éclaire un moment, et ne décide pas à sa place. Puis dites-lui comment vous poser une question de précision, et dans quel délai. Avant d'envoyer, relisez à voix haute : si une phrase vous essouffle, coupez-la.",
    # 7 livraison
    "Reste la livraison. Évitez le long message privé, perdu entre deux conversations. Envoyez un mot court pour la prévenir, et rangez la guidance dans un endroit qu'elle retrouvera facilement, à son nom.",
    # 8 GuidPilot
    "Dans Guide Pilote, vous rédigez la guidance dans un éditeur simple, avec des titres et des paragraphes. Elle reste en brouillon, invisible pour votre cliente, jusqu'à ce que vous la livriez. Votre cliente reçoit alors une notification, et la retrouve dans son espace privé, avec ses guidances vocales si vous en faites. Vos notes personnelles restent dans sa fiche, jamais visibles par elle.",
    # 9 récap
    "En résumé : sa question d'abord. Puis le tirage, et la lecture en blocs courts. Enfin, des pistes sans certitude, et le cadre.",
    # 10 fin
    "Pour essayer Guide Pilote, quatorze jours gratuits, sans carte bancaire : le lien est dans la description. Et abonnez-vous pour la prochaine vidéo.",
]
if __name__ == "__main__":
    import sys
    t = ' <break time="1.1s" /> '.join(PARAS)
    if len(sys.argv) > 1 and sys.argv[1] == "count":
        print(len(" ".join(PARAS).split()), "mots,", len(t), "caractères")
    else:
        print(t)
