"""Carrousel (1080x1350) et stories (1080x1920) de la semaine du 07 au 13/12/2026 — habillage Noël du lot du 30/11
(module gen_semaine_2026-11-30.py réutilisé : fonctions no / st / avent / offre / teaser).
Carrousel vendredi 11/12 10h : CONSEIL thérapeutes · NOËL · « Elle a reçu votre séance en cadeau » · structure « ce qu'elle
pense / ce que vous pouvez dire » · pilier posture · contexte : cliente venue avec un bon cadeau · lien GuidPilot : carte cadeau.
Stories : calendrier de l'Avent J7 à J13 (12h30), offre de Noël (16h), teasers (20h, les jours de post Instagram).
Usage : python3 carrousels/gen_semaine_2026-12-07.py <dossier_sortie>
"""
import importlib.util, pathlib, sys
P = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("base", P / "gen_semaine_2026-11-30.py"); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
mk, no, st, avent, offre, teaser = b.mk, b.no, b.st, b.avent, b.offre, b.teaser

T = 8
def duo(cls, n, pense, dire, seed):
    return no(cls, f'<div class="bub"><small>Ce qu’elle pense</small>{mk(pense)}</div><div class="ans"><b>Ce que vous pouvez dire</b>{mk(dire)}</div>', n, T, seed)

b.CAR = {
 "ven-11_carrousel-noel-seance-recue-en-cadeau": [
  no("no1", f'<div class="nk">Conseil de décembre</div><h1>{mk("Elle a reçu votre séance [en cadeau.] Elle n’a rien demandé.")}</h1><p>Sophrologue, praticienne Reiki, réflexologue : ce qu’elle pense, et ce que vous pouvez dire.</p>', 1, T, 11),
  duo("no2", 2, "« Je ne sais même pas ce que c’est. »", "« Je vous explique en deux minutes comment ça se passe. Vous me direz si ça vous convient. »", 12),
  duo("no1", 3, "« On m’a un peu forcé la main. »", "« Ce cadeau ne vous oblige à rien. On avance à votre rythme. »", 13),
  duo("no2", 4, "« Elle va vouloir me vendre la suite. »", "Rien, justement. Ne proposez pas de deuxième séance. Si elle veut revenir, elle sait où vous trouver.", 14),
  duo("no1", 5, "« Qui saura ce que j’ai dit ? »", "« Ce qui se dit ici reste ici. La personne qui vous a offert la séance n’en saura rien. »", 15),
  no("no3", f'<div class="nk">Avant qu’elle arrive</div><h2>{mk("Sur le bon cadeau, [trois lignes] évitent les malentendus")}</h2><p>1. La séance concernée<br>2. La durée de validité<br>3. Comment prendre rendez-vous</p>', 6, T, 16),
  no("no2", f'<div class="nk">Dans GuidPilot</div><h2>{mk("La carte cadeau [s’achète sur votre page]")}</h2><p>Vous choisissez les séances concernées, les montants et la durée de validité. Votre message d’accueil accompagne la carte.</p>', 7, T, 17),
  no("no1", f'<h1>{mk("Vous recevez des clientes venues [avec un bon cadeau ?]")}</h1><p>14 jours d’essai sans carte bancaire, puis 1 an pour 99 €, payé une fois.</p><div class="cta">guidpilot.fr/offre-fondatrice</div><div class="foot">Lien en bio · jusqu’au 31 décembre</div>', 8, T, 18),
 ],
}

b.STO = {
 "lun-07_1230_avent-j7": avent(7, "no1", "Jour 7 · thérapeutes", "Une photo de [l’entrée de votre cabinet]", "Envoyée avant la première séance : elle sait déjà où sonner."),
 "lun-07_1600_noel-24-jours": offre("no2", "Il reste [24 jours]", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 51),
 "lun-07_2000_teaser-apres-les-fetes": teaser("no3", "Reel", "« Je verrai [après les fêtes.] »", "Trois réponses. Une seule garde la porte ouverte.", 52),
 "mar-08_1230_avent-j8": avent(8, "no2", "Jour 8 · guidance", "Notez [sa question exacte] avant de commencer", "Avec ses mots à elle. Votre guidance y répondra mieux."),
 "mar-08_1600_noel-zero-commission": offre("no1", "[0 % de commission] sur vos séances", "Ce que vos clientes règlent vous revient, hors frais du moyen de paiement. 1 an de GuidPilot : 99 €, jusqu’au 31 décembre.", 53, 104),
 "mer-09_1230_avent-j9": avent(9, "no1", "Jour 9 · thérapeutes", "Votre lien de réservation [dans votre profil WhatsApp]", "Dans la description de votre compte professionnel : il travaille quand vous êtes en séance."),
 "mer-09_1600_noel-pour-qui": offre("no3", "Pensé [pour votre métier]", "Tarologue, voyante, astrologue, sophrologue, praticienne Reiki, hypnothérapeute… 1 an pour 99 €, jusqu’au 31 décembre.", 54),
 "mer-09_2000_teaser-relances": teaser("no2", "Reel", "Qui n’est [pas revenue] cette année ?", "La liste est déjà faite. On vous montre l’écran.", 55),
 "jeu-10_1230_avent-j10": avent(10, "no2", "Jour 10 · guidance", "Répondez à vos messages [à heure fixe]", "Deux fois par jour, par exemple. Vos consultantes s’y habituent vite."),
 "jeu-10_1600_noel-pendant-l-essai": offre("no1", "Déjà en essai ? [L’offre est pour vous aussi]", "Vous pouvez prendre l’année à 99 € pendant vos 14 jours d’essai. Jusqu’au 31 décembre.", 56, 100),
 "ven-11_1230_avent-j11": avent(11, "no1", "Jour 11 · thérapeutes", "Vos [3 questions] les plus fréquentes", "Écrivez les réponses sur votre page. Vous ne les retaperez plus."),
 "ven-11_1600_noel-avant-le-17": offre("no2", "Tester 14 jours avant le 31 ? [Commencez avant le 17]", "L’essai dure 14 jours, sans carte bancaire. L’offre à 99 € se termine le 31 décembre.", 57, 96),
 "ven-11_2000_teaser-seance-cadeau": teaser("no3", "post", "Elle a reçu votre séance [en cadeau.]", "Elle n’a rien demandé. Ce qu’elle pense, ce que vous pouvez dire.", 58),
 "sam-12_1230_avent-j12": avent(12, "no2", "Jour 12 · guidance", "Cliquez sur [votre lien en bio]", "Depuis un autre téléphone. Vous arrivez bien là où vous pensiez ?"),
 "sam-12_1600_noel-rien-a-installer": offre("no3", "[Rien à installer,] aucun frais de mise en place", "Un compte, vos prestations, votre lien. 1 an pour 99 €, payé une fois, jusqu’au 31 décembre.", 59, 104),
 "dim-13_1230_avent-j13": avent(13, "no1", "Jour 13 · thérapeutes", "Choisissez votre [première séance de janvier]", "Fixez la date, puis annoncez-la. Vos clientes attendent de savoir."),
 "dim-13_1600_noel-18-jours": st("no2", f'<div class="nk">Offre de Noël 🎁</div><h1 style="font-size:108px">{mk("[18 jours.] Qu’est-ce qui vous retient ?")}</h1><p>1 an de GuidPilot pour 99 €, jusqu’au 31 décembre.</p><div class="rep">Répondez à cette story 💬<small>Je lis toutes les réponses.</small></div>', 60),
 "dim-13_2000_teaser-la-vraie-date": teaser("no1", "Reel", "L’offre finit le 31. La vraie date, [c’est le 17.]", "On vous explique pourquoi.", 61),
}

if __name__ == "__main__":
    b.main(sys.argv[1])
