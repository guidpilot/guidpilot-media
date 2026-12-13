"""Légendes et payloads Metricool — semaine du 14 au 20/12/2026 (lot automatique du 13/12).
ElevenLabs bloqué le 13/12 (abonnement : paiement échoué) → aucune vidéo : 4 carrousels Instagram à 10h00 (lun, mer, ven, dim,
test Instagram du 01/12 = 4 posts), repris sur Facebook à 12h45 ; 21 stories ; ni Short, ni Reel Facebook, ni TikTok.
Les vidéos prévues sont prêtes à produire : reels/specs_2026-12-14.py (5 vidéos + 14 TikTok).
Usage : python3 posts_2026-12-14.py <SHA>  → build/posts_2026-12-14.json (liste de {date, info})."""
import json, sys, pathlib
SHA = sys.argv[1] if len(sys.argv) > 1 else "SHA"
RAW = f"https://raw.githubusercontent.com/guidpilot/guidpilot-media/{SHA}/"
W = "2026-12-14_au_20/"
TZ = "Europe/Paris"
DEMO = "Écrans : compte de démonstration, données fictives."
OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice"

def pub(dt): return {"dateTime": dt, "timezone": TZ}
POSTS = []
def add(dt, info): POSTS.append({"date": dt + "+01:00", "info": info})
def imgs(name, n): return [RAW + W + f"{name}-{i:02d}.jpg" for i in range(1, n + 1)]

CARR = [
 ("2026-12-14T10:00:00", "lun-14_carrousel-pour-ma-fille", 9,
  "« Vous pouvez regarder pour ma fille ? » Médium, tarologue, voyante : elle a 24 ans et n'est pas au courant. 🔮\n\nUne règle écrite avant le message, une séance proposée pour elle-même, un ton calme : le message prêt à copier est dans le carrousel.\nDans GuidPilot, chaque prestation a son descriptif sur votre page, et vos conditions sont acceptées avant le paiement.\n\nOn vous a déjà demandé une consultation pour quelqu'un d'autre ? 👇\n\n🔖 Enregistrez ce post pour le jour où le message arrivera.\n" + OFFRE + "\n\n#medium #tarologue #voyance #ethique #praticienneguidance"),
 ("2026-12-16T10:00:00", "mer-16_carrousel-cartomancienne-tirage-a-distance", 8,
  "Cartomancienne : votre tirage écrit à distance, il arrive comment chez votre cliente ? 🃏\n\nElle choisit sa prestation sur votre page, elle règle en réservant (carte ou PayPal), votre tirage écrit ou audio arrive dans son espace sécurisé, puis vous lui demandez son avis. Le parcours sur de vrais écrans.\nUn outil pensé pour votre métier, pas un agenda de plus.\n" + DEMO + "\n\nVos tirages à distance, vous les envoyez comment aujourd'hui ? 👇\n\n" + OFFRE + "\n\n#cartomancie #cartomancienne #tiragedecartes #guidance #logicielguidance"),
 ("2026-12-18T10:00:00", "ven-18_carrousel-presentation-en-4-phrases", 10,
  "Et si votre présentation tenait en 4 phrases ? Coach de vie, sophrologue, praticienne Reiki : le modèle à remplir. ✍️\n\nQui vous recevez, comment se passe la séance, votre façon de travailler, comment réserver. Et une règle : décrire la séance, jamais un résultat.\nDans GuidPilot, votre page publique réunit présentation, prestations, avis et réservation : un seul lien à partager.\n\nVotre présentation commence par quelle phrase ? 👇\n\n🔖 Enregistrez ce post et remplissez-le ce week-end.\n" + OFFRE + "\n\n#coachdevie #sophrologue #reiki #praticienbienetre #cabinetbienetre"),
 ("2026-12-20T10:00:00", "dim-20_carrousel-noel-le-2-janvier", 8,
  "Le 2 janvier, vous ne ferez plus ça. Énergéticienne, tarologue, voyante : trois tâches qui peuvent rester en 2026. 🎄\n\nCaler un créneau en dix messages, vérifier un virement, faire une facture à la main. Avec GuidPilot, elle réserve seule, règle en réservant, et la facture est numérotée et rangée.\n\nLaquelle des trois vous prend le plus de temps ? 👇\n\n🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 € au lieu de 348 € (29 €/mois), payé une fois, aucun prélèvement automatique. Après 14 jours d'essai sans carte bancaire.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice\n\n#energeticienne #tarologue #voyance #organisation #logicielguidance"),
]
for dt, name, n, text in CARR:
    add(dt, {"autoPublish": True, "draft": False, "text": text, "media": imgs(name, n), "providers": [{"network": "instagram"}],
             "publicationDate": pub(dt), "instagramData": {"type": "POST", "isAiGenerated": False}})

DAY = {"lun": "2026-12-14", "mar": "2026-12-15", "mer": "2026-12-16", "jeu": "2026-12-17", "ven": "2026-12-18", "sam": "2026-12-19", "dim": "2026-12-20"}
for f in sorted((pathlib.Path(__file__).parent.parent / W / "stories").glob("*.jpg")):
    n = f.stem; h = n.split("_")[1]
    dt = f"{DAY[n[:3]]}T{h[:2]}:{h[2:]}:00"
    add(dt, {"autoPublish": True, "draft": False, "media": [RAW + W + "stories/" + n + ".jpg"], "providers": [{"network": "instagram"}],
             "publicationDate": pub(dt), "instagramData": {"type": "STORY", "isAiGenerated": False}})

PUBLICS = "✨ GuidPilot : un outil conçu pour les praticiens en guidance (tarot, voyance, médiumnité, cartomancie) et les thérapeutes du bien-être (Reiki, LaHoChi, sophrologie, hypnose, coaching de vie)."
FB_TAIL = "\n\n" + PUBLICS + "\n👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr\n🎁 Jusqu'au 31 décembre : 1 an pour 99 €, payé une fois → https://guidpilot.fr/offre-fondatrice"
FB = [
 ("2026-12-14T12:45:00", "lun-14_carrousel-pour-ma-fille", 9,
  "« Vous pouvez regarder pour ma fille ? » Elle a 24 ans et n'est pas au courant. 💬\n\nUne règle écrite avant le message, une séance proposée pour elle-même, un ton calme, et le message prêt à copier. Valable pour une consultation de tarot comme pour une séance de Reiki ou de sophrologie demandée « pour quelqu'un d'autre »." + FB_TAIL),
 ("2026-12-16T12:45:00", "mer-16_carrousel-cartomancienne-tirage-a-distance", 8,
  "Un tirage écrit à distance, il arrive comment chez votre cliente ? 🃏\n\nRéservation et règlement sur votre page, tirage ou compte rendu écrit ou audio dans un espace client sécurisé, puis demande d'avis : le parcours sur de vrais écrans. " + DEMO + FB_TAIL),
 ("2026-12-18T12:45:00", "ven-18_carrousel-presentation-en-4-phrases", 10,
  "Et si votre présentation tenait en 4 phrases ? ✍️\n\nQui vous recevez, comment se passe la séance, votre façon de travailler, comment réserver. Le modèle à remplir, pour une praticienne en guidance comme pour une coach de vie ou une sophrologue." + FB_TAIL),
 ("2026-12-20T12:45:00", "dim-20_carrousel-noel-le-2-janvier", 8,
  "Le 2 janvier, vous ne ferez plus ça. 🎄\n\nCaler un créneau en dix messages, vérifier un virement, faire une facture à la main : trois tâches qui peuvent rester en 2026.\n\n🎁 Offre de Noël : 1 an de GuidPilot pour 99 € au lieu de 348 €, payé une fois, aucun prélèvement automatique. Jusqu'au 31 décembre, après 14 jours d'essai sans carte bancaire.\n" + PUBLICS + "\n👉 https://guidpilot.fr/offre-fondatrice"),
]
for dt, name, n, text in FB:
    add(dt, {"autoPublish": True, "draft": False, "text": text, "media": imgs(name, n), "providers": [{"network": "facebook"}],
             "publicationDate": pub(dt), "facebookData": {"type": "POST"}})

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "build" / "posts_2026-12-14.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(POSTS, ensure_ascii=False, indent=1))
    from collections import Counter
    print(len(POSTS), "posts", Counter(p["info"]["providers"][0]["network"] + ":" + p["info"].get("instagramData", p["info"].get("facebookData", {})).get("type", "") for p in POSTS))
