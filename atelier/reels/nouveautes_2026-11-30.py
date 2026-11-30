"""Reel ANNONCE nouveautés (30/11/2026) : relances de fidélisation + studio de numérologie. Demande de Normane :
« annoncer cela sur les réseaux sociaux comme nouveauté en vidéo ». Gabarit V4, les deux publics, fin sur l'offre.
Fonctions vérifiées le 30/11 sur le compte de démonstration (voir tutos/specs/t21 et t22). Capture numérologie = vraie capture démo.
Usage : python3 reels/nouveautes_2026-11-30.py text | <voix.wav>
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_v4 as v4

G = lambda a, b: f'{a} <span style="color:#E9C46A">{b}</span>'
SPEC = {"slug": "2026-11-30_nouveautes-relances-numerologie", "music": "pilote", "mid_cta": "1 an pour 99 € · <span>lien en bio</span>", "scenes": [
  {"k": "hook", "bg": "nuit", "title": "Elle n'est pas revenue depuis [3 mois.]", "size": 124, "top": 430,
   "sub": "Vous lui écrivez… ou vous n'osez pas ?", "subt": 2.0, "subtop": 1090,
   "say": "Elle n'est pas revenue depuis trois mois. Vous lui écrivez, ou vous n'osez pas ?"},
  {"k": "notifs", "bg": "or", "eyebrow": "NOUVEAU", "etop": 224, "title": "Les [relances] partent pour vous", "size": 84, "clock": "09:30", "date": "mardi 1 décembre",
   "items": [("✉️", "E-mail · envoyé en votre nom", "Un petit mot pour vous, Sophie", "Bouton « Prendre rendez-vous »")],
   "say": "Nouveau dans GuidPilot : les relances. Un message part en votre nom, avec votre lien de réservation."},
  {"k": "steps", "bg": "sauge", "title": "Vous gardez [la main]", "size": 96, "y": 600,
   "items": [("1", "Un délai", "30, 60 ou 90 jours"), ("2", "Votre message", "À votre façon"), ("3", "Votre accord", "Un clic avant chaque envoi")],
   "say": "Vous choisissez le délai, vous écrivez le message à votre façon, et rien ne part sans votre accord."},
  {"k": "shot", "bg": "marine", "eyebrow": "NOUVEAU", "etop": 224, "title": "Le studio de [numérologie]", "size": 88, "img": "nouv_numerologie.png",
   "stop": 640, "sh": 400, "ctop": 1090, "checks": ["Les nombres calculés pour vous", "Des textes à personnaliser", "Un rapport PDF à votre nom"],
   "say": "Deuxième nouveauté : le studio de numérologie. Les nombres sont calculés pour vous, vous personnalisez les textes, et le rapport part à votre nom."},
  {"k": "endad", "bg": "nuit", "title": G("Déjà dans", "votre espace."), "pill": "🎁 1 an pour 99 €", "sub": "Jusqu'au 31 décembre · guidpilot.fr",
   "say": "Les deux sont déjà dans votre espace. Jusqu'au trente et un décembre : un an de GuidPilot pour quatre-vingt-dix-neuf euros. Lien en bio."},
]}

if __name__ == "__main__":
    if sys.argv[1] == "text":
        print(" ".join(sc["say"] for sc in SPEC["scenes"]))
    else:
        v4.build(SPEC, sys.argv[1])
