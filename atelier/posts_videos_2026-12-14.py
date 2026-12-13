"""Publications VIDÉO de la semaine du 14 au 20/12/2026 (produites le 13/12 au soir, ElevenLabs débloqué ; lancé à la main par Normane).
Les 4 carrousels Instagram / Facebook et les 21 stories sont déjà programmés (posts_2026-12-14.py). Pour ne pas publier deux fois
le même sujet le même jour sur un réseau : lun / mer / dim (sujets des carrousels) = Short YouTube seul ;
mar / sam (sujets inédits) = Reel Instagram + Short YouTube + Reel Facebook. TikTok : 14 vidéos neutres.
Usage : python3 posts_videos_2026-12-14.py <SHA> → build/posts_videos_2026-12-14.json"""
import json, sys, pathlib, importlib.util
SHA = sys.argv[1] if len(sys.argv) > 1 else "SHA"
CDN = f"https://raw.githubusercontent.com/guidpilot/guidpilot-media/{SHA}/"
W = "2026-12-14_au_20/"; TZ = "Europe/Paris"
IA = "Voix off générée par IA."
FB_IA = "🤖 Contenu créé avec l'IA : voix off générée par IA."
DEMO = "Écrans : compte de démonstration, données fictives."
OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice"
YT_OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 https://guidpilot.fr/offre-fondatrice"
def pub(dt): return {"dateTime": dt, "timezone": TZ}
def yt_short(title, tags): return {"title": title + " #shorts", "type": "short", "privacy": "public", "madeForKids": False, "isAiGeneratedContent": True, "category": "HOWTO_STYLE", "tags": tags}
POSTS = []
def add(dt, info): POSTS.append({"date": dt + "+01:00", "info": info})

SHORTS = {
 "2026-12-14T18:00:00": dict(file="lun-14_reel-pour-ma-fille.mp4",
  text="« Vous pouvez regarder pour ma fille ? » Elle a 24 ans, et elle n'est pas au courant.\n\nMédium, tarologue, voyante : une règle écrite avant que le message arrive, une séance proposée pour elle-même, et une réponse calme, prête à copier. Dans GuidPilot, chaque prestation a son descriptif sur votre page : votre règle est lue avant la réservation.\n\n" + YT_OFFRE + "\n\n" + IA + "\n\n#medium #tarologue #voyance #logicielguidance",
  yt=yt_short("Médium, tarologue : que répondre à « vous pouvez regarder pour ma fille ? »", ["médium", "tarologue", "voyante", "éthique", "consultation pour un tiers", "logiciel voyance", "logiciel guidance", "GuidPilot"])),
 "2026-12-16T18:00:00": dict(file="mer-16_reel-cartomancienne-tirage-a-distance.mp4",
  text="Cartomancienne : votre tirage écrit à distance, il arrive comment chez votre cliente ?\n\nElle réserve et règle sur votre page (carte ou PayPal). Vous écrivez votre tirage, ou vous l'enregistrez. Elle le retrouve dans son espace sécurisé, puis vous lui demandez son avis. Un outil pensé pour votre métier, pas un agenda de plus.\n\nPour les cartomanciennes, tarologues, voyantes et médiums.\n\n" + YT_OFFRE + "\n\n" + DEMO + " " + IA + "\n\n#cartomancie #tiragedecartes #guidance #logicielvoyance",
  yt=yt_short("Logiciel pour cartomancienne : le tirage écrit à distance, de la réservation à l'avis", ["cartomancienne", "cartomancie", "tirage de cartes", "tirage à distance", "guidance écrite", "logiciel voyance", "espace client", "GuidPilot"])),
 "2026-12-20T18:00:00": dict(file="dim-20_reel-noel-le-2-janvier.mp4",
  text="Le 2 janvier, vous ne ferez plus ça. Énergéticienne, tarologue, voyante : trois tâches qui peuvent rester en 2026. 🎄\n\nCaler un créneau en dix messages, vérifier un virement, faire une facture à la main. Avec GuidPilot, elle réserve seule, règle en réservant, et la facture est numérotée et rangée.\n\n🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 € au lieu de 348 € (29 €/mois), payé une fois, aucun prélèvement automatique. Après 14 jours d'essai sans carte bancaire.\n👉 https://guidpilot.fr/offre-fondatrice\n\n" + IA + "\n\n#energeticienne #tarologue #voyance #logicielguidance",
  yt=yt_short("Tarologue, énergéticienne : 3 tâches à ne plus faire en janvier (logiciel GuidPilot)", ["tarologue", "énergéticienne", "voyante", "prise de rendez-vous", "facturation", "logiciel voyance", "offre de Noël", "GuidPilot"])),
}
for dt, r in SHORTS.items():
    add(dt, {"autoPublish": True, "draft": False, "text": r["text"], "media": [CDN + W + r["file"]],
             "providers": [{"network": "youtube"}], "publicationDate": pub(dt), "youtubeData": r["yt"]})

REELS = {
 "2026-12-15T18:00:00": dict(file="mar-15_demo-factures-du-comptable.mp4",
  text="Fin décembre : votre comptable veut toutes vos factures de 2026. Sophrologue, praticienne Reiki, thérapeute holistique : il en manque deux. 🧾\n\nVous cherchez dans vos e-mails, puis dans vos carnets. Dans GuidPilot, chaque séance réglée a sa facture, numérotée automatiquement, en PDF, et votre cliente la retrouve dans son espace. Sur le tableau de bord : ce qui est encaissé, et ce qui reste à encaisser.\n" + DEMO + "\n\nVos factures de 2026, elles sont toutes là ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#sophrologue #reiki #therapeuteholistique #facturation #logicieltherapeute",
  yt=yt_short("Sophrologue, thérapeute : retrouver toutes vos factures de l'année (démo GuidPilot)", ["sophrologue", "praticienne Reiki", "thérapeute holistique", "facturation thérapeute", "factures", "logiciel thérapeute", "cabinet bien-être", "GuidPilot"]),
  fb="Fin décembre : votre comptable veut toutes vos factures de 2026. Et il en manque deux. 🧾\n\nDémonstration : dans GuidPilot, chaque séance réglée a sa facture, numérotée automatiquement, en PDF. Votre cliente la retrouve dans son espace, et votre tableau de bord affiche ce qui est encaissé et ce qui reste à encaisser. Pour une séance de sophrologie ou de Reiki comme pour une consultation de tarot. " + DEMO),
 "2026-12-19T18:00:00": dict(file="sam-19_demo-magnetiseuse-cabinet-ou-distance.mp4",
  text="Magnétiseuse : au cabinet ou à distance ? Ce sont deux organisations différentes. ✋\n\nDans GuidPilot, vous créez deux prestations : au cabinet avec votre adresse, à distance avec Google Meet, chacune avec sa durée et son tarif. La veille, le rappel part par e-mail, avec le lien de la visio si la séance est à distance. Vos notes restent privées, et vous demandez un avis après la séance.\nUn outil pensé pour votre métier, pas un agenda de plus.\n" + DEMO + "\n\nVous recevez plutôt au cabinet ou à distance ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#magnetiseuse #magnetisme #energeticienne #soinsenergetiques #logicieltherapeute",
  yt=yt_short("Magnétiseuse : gérer vos séances au cabinet et à distance (démo GuidPilot)", ["magnétiseuse", "magnétiseur", "énergéticienne", "séance à distance", "prise de rendez-vous", "logiciel thérapeute", "soins énergétiques", "GuidPilot"]),
  fb="Au cabinet ou à distance ? Ce sont deux organisations différentes. ✋\n\nDémonstration : dans GuidPilot, deux prestations, chacune avec sa durée et son tarif ; le rappel part la veille par e-mail, avec le lien de la visio si besoin ; vos notes restent privées, et vous demandez un avis après la séance. Pour une magnétiseuse ou une énergéticienne comme pour une tarologue qui consulte en visio. " + DEMO),
}
PUBLICS = "✨ GuidPilot : un outil conçu pour les praticiens en guidance (tarot, voyance, médiumnité, cartomancie) et les thérapeutes du bien-être (Reiki, LaHoChi, sophrologie, hypnose, magnétisme)."
FB_TAIL = "\n\n" + PUBLICS + "\n👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr\n🎁 Jusqu'au 31 décembre : 1 an pour 99 €, payé une fois → https://guidpilot.fr/offre-fondatrice"
for dt, r in REELS.items():
    add(dt, {"autoPublish": True, "draft": False, "text": r["text"], "media": [CDN + W + r["file"]], "videoCoverMilliseconds": 500,
             "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": pub(dt),
             "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}, "youtubeData": r["yt"]})
    add(dt, {"autoPublish": True, "draft": False, "text": r["fb"] + FB_TAIL + "\n\n" + FB_IA, "media": [CDN + W + r["file"]], "videoCoverMilliseconds": 500,
             "providers": [{"network": "facebook"}], "publicationDate": pub(dt), "facebookData": {"type": "REEL"}})

spec = importlib.util.spec_from_file_location("sp", pathlib.Path(__file__).parent / "reels/specs_2026-12-14.py"); sp = importlib.util.module_from_spec(spec); spec.loader.exec_module(sp)
for k, s in sp.TT.items():
    add(s["date"], {"autoPublish": True, "draft": False, "text": s["caption"], "media": [CDN + "tiktok/lot-2026-12-14/" + s["file"]],
                    "providers": [{"network": "tiktok"}], "publicationDate": pub(s["date"]),
                    "tiktokData": {"privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentOwnBrand": True, "isAigc": True, "title": s["caption"], "disableComment": False, "disableDuet": False, "disableStitch": False}})

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "build" / "posts_videos_2026-12-14.json"
    out.write_text(json.dumps(POSTS, ensure_ascii=False, indent=1))
    for i, p in enumerate(POSTS): pathlib.Path(out.parent / f"pv_{i:02d}.json").write_text(json.dumps(p, ensure_ascii=False))
    print(len(POSTS), "posts"); [print(len(r["yt"]["title"]), r["yt"]["title"]) for r in list(SHORTS.values()) + list(REELS.values())]
