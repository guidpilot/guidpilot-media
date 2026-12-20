"""Publications de la semaine du 21 au 27/12/2026 (semaine de Noël, lot lancé à la main par Normane le 20/12).
Usage : python3 posts_2026-12-21.py <SHA> → build/p21_NN.json (un fichier par publication : {date, info})."""
import json, sys, pathlib, importlib.util
SHA = sys.argv[1] if len(sys.argv) > 1 else "SHA"
RAW = f"https://raw.githubusercontent.com/guidpilot/guidpilot-media/{SHA}/"
W = "2026-12-21_au_27/"; TZ = "Europe/Paris"
IA = "Voix off générée par IA."
FB_IA = "🤖 Contenu créé avec l'IA : voix off générée par IA."
DEMO = "Écrans : compte de démonstration, données fictives."
OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice"
YT_OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 https://guidpilot.fr/offre-fondatrice"
PUBLICS = "✨ GuidPilot : un outil conçu pour les praticiens en guidance (tarot, voyance, médiumnité, numérologie) et les thérapeutes du bien-être (Reiki, LaHoChi, sophrologie, hypnose, massage bien-être)."
FB_TAIL = "\n\n" + PUBLICS + "\n👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr\n🎁 Jusqu'au 31 décembre : 1 an pour 99 €, payé une fois → https://guidpilot.fr/offre-fondatrice"
def pub(dt): return {"dateTime": dt, "timezone": TZ}
def yt_short(title, tags): return {"title": title + " #shorts", "type": "short", "privacy": "public", "madeForKids": False, "isAiGeneratedContent": True, "category": "HOWTO_STYLE", "tags": tags}
POSTS = []
def add(dt, info): POSTS.append({"date": dt + "+01:00", "info": info})
def imgs(name, n): return [RAW + W + f"{name}-{i:02d}.jpg" for i in range(1, n + 1)]

V = {
 "2026-12-21T18:00:00": dict(file="lun-21_reel-c-est-urgent-le-24.mp4", ig=True,
  text="24 décembre, 18 h 40 : « C'est urgent. » Voyante, tarologue, médium : vous êtes en cuisine, et votre téléphone vibre. 🎄\n\nDécidez avant le 24 si vous répondez pendant les fêtes, écrivez-le une fois sur votre page, et gardez une réponse douce prête à copier, avec votre premier créneau. Avec GuidPilot, elle réserve seule et règle en ligne.\nSi elle traverse un moment vraiment difficile, orientez-la vers un proche ou un professionnel.\n\nVous répondez pendant les fêtes ? 👇\n\n{O}\n\n" + IA + "\n\n#voyance #tarologue #medium #praticienneguidance #logicielguidance",
  yt=yt_short("Voyante, tarologue : que répondre à un message « urgent » le soir de Noël ?", ["voyante", "tarologue", "médium", "message urgent", "limites", "Noël", "logiciel voyance", "GuidPilot"]),
  fb="24 décembre, 18 h 40 : « C'est urgent. » Vous êtes en cuisine, et votre téléphone vibre. 🎄\n\nDécidez avant le 24 si vous répondez pendant les fêtes, écrivez-le une fois sur votre page, et gardez une réponse douce prête à copier, avec votre premier créneau. Valable pour une consultation de tarot comme pour une séance de sophrologie ou de Reiki."),
 "2026-12-22T18:00:00": dict(file="mar-22_demo-forfait-bonnes-resolutions.mp4", ig=False,
  text="« En 2027, je prends soin de moi. » Sophrologue, praticienne en massage bien-être : elle veut cinq séances, pas une.\n\nPlutôt qu'un tarif calculé de tête entre deux séances : dans GuidPilot, vous créez un forfait avec le nombre de séances, son tarif et sa durée de validité, et elle le règle en une fois.\n\n{Y}\n\n" + IA + "\n\n#sophrologue #massagebienetre #forfait #logicieltherapeute",
  yt=yt_short("Sophrologue, massage bien-être : proposer un forfait de séances en janvier", ["sophrologue", "massage bien-être", "forfait de séances", "bonnes résolutions", "praticienne Reiki", "logiciel thérapeute", "cabinet bien-être", "GuidPilot"]),
  fb="« En 2027, je prends soin de moi. » Elle veut cinq séances, pas une. Vous répondez quoi ?\n\nDans GuidPilot, vous créez un forfait : le nombre de séances, son tarif, sa durée de validité. Elle le règle en une fois. Pour un suivi en sophrologie ou en massage bien-être comme pour plusieurs consultations de guidance."),
 "2026-12-23T18:00:00": dict(file="mer-23_reel-numerologue-annee-2027.mp4", ig=True,
  text="Numérologue : « C'est quoi, mon année 2027 ? » Fin décembre, on vous le demande partout. 🔢\n\nDans le studio de numérologie de GuidPilot, vous saisissez prénoms, nom et date de naissance : les nombres sont calculés, dont l'année personnelle. Chaque texte reste modifiable, vous partagez l'étude dans l'espace de votre cliente, et le rapport PDF porte votre logo.\nUn outil pensé pour votre métier, pas un agenda de plus.\n" + DEMO + "\n\nVous préparez déjà les études de l'année 2027 ? 👇\n\n{O}\n\n" + IA + "\n\n#numerologie #numerologue #anneepersonnelle #guidance #logicielguidance",
  yt=yt_short("Logiciel pour numérologue : calculer et livrer une étude de l'année personnelle 2027", ["numérologue", "numérologie", "année personnelle 2027", "étude numérologique", "chemin de vie", "logiciel numérologie", "logiciel guidance", "GuidPilot"]),
  fb="Numérologue : « C'est quoi, mon année 2027 ? » 🔢\n\nDans le studio de numérologie de GuidPilot, les nombres sont calculés, dont l'année personnelle ; chaque texte reste modifiable ; l'étude se partage dans l'espace de votre cliente, avec un rapport PDF à votre logo. " + DEMO),
 "2026-12-25T10:00:00": dict(file="ven-25_reel-joyeux-noel.mp4", ig=True,
  text="Aujourd'hui, pas de conseil. Pas d'astuce non plus. 🎄\n\nToute l'année, vous prenez soin des autres. Aujourd'hui, c'est votre tour.\nJoyeux Noël, à vous et à ceux que vous aimez.\n\nGuidPilot\n\n" + IA + "\n\n#joyeuxnoel #praticienneguidance #therapeute #bienetre",
  yt=yt_short("Joyeux Noël aux praticiennes en guidance et aux thérapeutes", ["joyeux Noël", "praticienne", "thérapeute", "guidance", "bien-être", "GuidPilot"]),
  fb="Aujourd'hui, pas de conseil. Pas d'astuce non plus. 🎄\n\nToute l'année, vous prenez soin des autres. Aujourd'hui, c'est votre tour.\nJoyeux Noël, à vous et à ceux que vous aimez.\n\nGuidPilot", greet=True),
 "2026-12-26T18:00:00": dict(file="sam-26_reel-coulisses-trois-choses.mp4", ig=True,
  text="Cet automne, on a changé trois choses dans GuidPilot. La première, à cause d'un bouton. 🛠️\n\n1. L'inscription sur téléphone : le bouton sortait de l'écran, on l'a refaite.\n2. Les relances : vous voyez les clientes qui ne sont pas revenues, et vous décidez de leur écrire, ou pas.\n3. Le studio de numérologie : les nombres sont calculés, les mots restent les vôtres.\n\nPraticiennes en guidance, thérapeutes : qu'est-ce qui vous manque le plus, aujourd'hui ? 👇\n\n{O}\n\n" + IA + "\n\n#coulisses #logicielguidance #logicieltherapeute #praticienbienetre #guidance",
  yt=yt_short("Logiciel pour praticiens en guidance et thérapeutes : 3 nouveautés de l'automne", ["logiciel guidance", "logiciel thérapeute", "nouveautés", "relances clientes", "numérologie", "tarologue", "sophrologue", "GuidPilot"]),
  fb="Cet automne, on a changé trois choses dans GuidPilot. 🛠️\n\n1. L'inscription sur téléphone, refaite.\n2. Les relances des clientes qui ne sont pas revenues : c'est vous qui décidez d'écrire, ou pas.\n3. Le studio de numérologie.\n\nQu'est-ce qui vous manque le plus, aujourd'hui ? Dites-le en commentaire."),
 "2026-12-27T18:00:00": dict(file="dim-27_reel-noel-il-reste-4-jours.mp4", ig=True,
  text="Il reste 4 jours pour l'offre de Noël. Trop tard pour commencer ? Non. 🎄\n\nAujourd'hui, vous créez votre compte, sans carte bancaire. Avant le 31, vous réglez 99 €, une seule fois, même pendant l'essai. Vos 12 mois démarrent après l'essai. Aucun prélèvement automatique.\nPour les praticiennes en guidance et les thérapeutes.\n\nVous commencez ce soir ? 👇\n\n🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 € au lieu de 348 € (29 €/mois).\n👉 {L}\n\n" + IA + "\n\n#logicielguidance #logicieltherapeute #tarologue #sophrologue #offredenoel",
  yt=yt_short("Logiciel tarologue, thérapeute : 1 an pour 99 €, il reste 4 jours", ["logiciel tarologue", "logiciel thérapeute", "logiciel voyance", "logiciel sophrologue", "offre de Noël", "prise de rendez-vous", "facturation", "GuidPilot"]),
  fb="Il reste 4 jours pour l'offre de Noël. Trop tard pour commencer ? Non. 🎄\n\nAujourd'hui, vous créez votre compte, sans carte bancaire. Avant le 31, vous réglez 99 €, une seule fois, même pendant l'essai. Vos 12 mois démarrent après l'essai. Aucun prélèvement automatique."),
}
for dt, r in V.items():
    ig_text = r["text"].replace("{O}", OFFRE).replace("{Y}", YT_OFFRE).replace("{L}", "Lien en bio : guidpilot.fr/offre-fondatrice")
    yt_text = r["text"].replace("{O}", YT_OFFRE).replace("{Y}", YT_OFFRE).replace("{L}", "https://guidpilot.fr/offre-fondatrice")
    media = [RAW + W + r["file"]]
    if r["ig"]:
        add(dt, {"autoPublish": True, "draft": False, "text": ig_text, "media": media, "videoCoverMilliseconds": 500,
                 "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": pub(dt),
                 "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}, "youtubeData": r["yt"]})
    else:
        add(dt, {"autoPublish": True, "draft": False, "text": yt_text, "media": media, "providers": [{"network": "youtube"}],
                 "publicationDate": pub(dt), "youtubeData": r["yt"]})
    fb = r["fb"] + ("" if r.get("greet") else FB_TAIL) + "\n\n" + FB_IA
    add(dt, {"autoPublish": True, "draft": False, "text": fb, "media": media, "videoCoverMilliseconds": 500,
             "providers": [{"network": "facebook"}], "publicationDate": pub(dt), "facebookData": {"type": "REEL"}})

CARR = [
 ("2026-12-22", "mar-22_carrousel-factures-au-1er-janvier", 8,
  "Le 1er janvier, vos factures repartent à 001 ? Sophrologue, praticienne Reiki, réflexologue : une règle, et deux façons de faire. 🧾\n\nUne suite sans trou ni doublon : soit vous continuez vos numéros, soit vous repartez avec l'année devant (2027-001). Et une facture fausse ne se supprime pas, elle s'annule par un avoir. En cas de doute, demandez à votre comptable.\nDans GuidPilot, la facturation est numérotée automatiquement, dans l'ordre.\n\nVous continuez, ou vous repartez ? 👇\n\n🔖 Enregistrez ce post pour le 1er janvier.\n" + OFFRE + "\n\n#sophrologue #reiki #reflexologue #facturation #logicieltherapeute",
  "Le 1er janvier, vos factures repartent à 001 ? 🧾\n\nUne règle : une suite sans trou ni doublon. Deux façons de faire : continuer vos numéros, ou repartir avec l'année devant (2027-001). Valable pour une sophrologue comme pour une tarologue. En cas de doute, demandez à votre comptable." + FB_TAIL),
 ("2026-12-24", "jeu-24_carrousel-joyeux-noel", 4,
  "Ce soir, on ne vous donne aucun conseil. 🎄\n\nToute l'année, vous avez écouté, rassuré, accompagné. Ce soir, c'est votre tour : le téléphone dans une autre pièce, les messages attendront.\n\nJoyeux Noël, à vous et à ceux que vous aimez.\nGuidPilot\n\n#joyeuxnoel #praticienneguidance #therapeute #bienetre",
  "Ce soir, on ne vous donne aucun conseil. 🎄\n\nToute l'année, vous avez écouté, rassuré, accompagné. Ce soir, c'est votre tour : le téléphone dans une autre pièce, les messages attendront.\n\nJoyeux Noël, à vous et à ceux que vous aimez.\nGuidPilot"),
]
for d, name, n, ig, fb in CARR:
    add(d + "T10:00:00", {"autoPublish": True, "draft": False, "text": ig, "media": imgs(name, n), "providers": [{"network": "instagram"}],
                          "publicationDate": pub(d + "T10:00:00"), "instagramData": {"type": "POST", "isAiGenerated": False}})
    add(d + "T12:45:00", {"autoPublish": True, "draft": False, "text": fb, "media": imgs(name, n), "providers": [{"network": "facebook"}],
                          "publicationDate": pub(d + "T12:45:00"), "facebookData": {"type": "POST"}})

DAY = {"lun": "2026-12-21", "mar": "2026-12-22", "mer": "2026-12-23", "jeu": "2026-12-24", "ven": "2026-12-25", "sam": "2026-12-26", "dim": "2026-12-27"}
for f in sorted((pathlib.Path(__file__).parent.parent / W / "stories").glob("*.jpg"), key=lambda f: (DAY[f.stem[:3]], f.stem)):
    n = f.stem; h = n.split("_")[1]; dt = f"{DAY[n[:3]]}T{h[:2]}:{h[2:]}:00"
    add(dt, {"autoPublish": True, "draft": False, "media": [RAW + W + "stories/" + n + ".jpg"], "providers": [{"network": "instagram"}],
             "publicationDate": pub(dt), "instagramData": {"type": "STORY", "isAiGenerated": False}})

spec = importlib.util.spec_from_file_location("sp", pathlib.Path(__file__).parent / "reels/specs_2026-12-21.py"); sp = importlib.util.module_from_spec(spec); spec.loader.exec_module(sp)
for k, s in sp.TT.items():
    add(s["date"], {"autoPublish": True, "draft": False, "text": s["caption"], "media": [RAW + "tiktok/lot-2026-12-21/" + s["file"]],
                    "providers": [{"network": "tiktok"}], "publicationDate": pub(s["date"]),
                    "tiktokData": {"privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentOwnBrand": True, "isAigc": True, "title": s["caption"], "disableComment": False, "disableDuet": False, "disableStitch": False}})

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "build"
    for i, p in enumerate(POSTS): (out / f"p21_{i:02d}.json").write_text(json.dumps(p["info"], ensure_ascii=False))
    (out / "p21_dates.txt").write_text("\n".join(f"{i:02d} {p['date']} {'+'.join(x['network'] for x in p['info']['providers'])}" for i, p in enumerate(POSTS)))
    print(len(POSTS), "posts"); [print(len(r["yt"]["title"]) + 8, r["yt"]["title"]) for r in V.values()]
    if "descr" in sys.argv:
        d = pathlib.Path(__file__).parent.parent / "tiktok/lot-2026-12-21/descriptions.md"
        d.write_text("# TikTok · lot du 21 au 27/12/2026\n" + "\n".join(f"- {s['date'].replace('T', ' ')[:16]} · `{s['file']}` · {s['caption']}" for s in sp.TT.values()) + "\n")
