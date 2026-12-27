"""Publications de la semaine du 28/12/2026 au 03/01/2027 (lot automatique du 27/12).
Offre de Noël jusqu'au 31/12 (dernières heures), plus aucune mention à partir du 01/01/2027.
Mardi 29 : Reel partenaires déjà programmé à 12h15 (Instagram + Short + Facebook) → aucun post Instagram ajouté.
Carrousels : Instagram seul. Reels 18h : Instagram + Short (même post) + Reel Facebook séparé.
Usage : python3 posts_2026-12-28.py <SHA> [descr] → build/p28_NN.json (un fichier par publication : {date, info})."""
import json, sys, pathlib, importlib.util
SHA = sys.argv[1] if len(sys.argv) > 1 else "SHA"
RAW = f"https://raw.githubusercontent.com/guidpilot/guidpilot-media/{SHA}/"
CDN = f"https://cdn.jsdelivr.net/gh/guidpilot/guidpilot-media@{SHA}/"
W = "2026-12-28_au_03/"; TZ = "Europe/Paris"
IA = "Voix off générée par IA."
FB_IA = "🤖 Contenu créé avec l'IA : voix off générée par IA."
DEMO = "Écrans : compte de démonstration, données fictives."
OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice"
YT_OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 https://guidpilot.fr/offre-fondatrice"
ESSAI = "👉 14 jours gratuits, sans carte bancaire : lien en bio, guidpilot.fr"
YT_ESSAI = "👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr"
PUBLICS = "✨ GuidPilot : un outil conçu pour les praticiens en guidance (tarot, voyance, médiumnité, astrologie, numérologie) et les thérapeutes du bien-être (Reiki, LaHoChi, sophrologie, hypnose, réflexologie)."
FB_TAIL_NOEL = "\n\n" + PUBLICS + "\n👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr\n🎁 Jusqu'au 31 décembre : 1 an pour 99 €, payé une fois → https://guidpilot.fr/offre-fondatrice"
FB_TAIL = "\n\n" + PUBLICS + "\n👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr"
def pub(dt): return {"dateTime": dt, "timezone": TZ}
def yt_short(title, tags): return {"title": title + " #shorts", "type": "short", "privacy": "public", "madeForKids": False, "isAiGeneratedContent": True, "category": "HOWTO_STYLE", "tags": tags}
POSTS = []
def add(dt, info, tz="+01:00"): POSTS.append({"date": dt + tz, "info": info})
def imgs(name, n): return [RAW + W + f"{name}-{i:02d}.jpg" for i in range(1, n + 1)]

V = {
 "2026-12-28T18:00:00": dict(file="lun-28_reel-retirer-les-cartes.mp4", noel=True,
  text="Tarologue : elle veut qu'on retire les cartes, parce que la réponse ne lui plaît pas. L'erreur : dire oui tout de suite. 🃏\n\nUn second tirage n'efface pas le premier, il ajoute du doute. Laissez passer l'émotion, rappelez votre règle (une question, un tirage), puis ouvrez une autre question : « Qu'est-ce qui dépend de vous, maintenant ? »\nDans GuidPilot, votre règle s'écrit dans le descriptif de la prestation : elle la lit avant de réserver.\n\nVous retirez les cartes, vous ? 👇\n\n{O}\n\n" + IA + "\n\n#tarologue #tiragedecartes #tarot #praticienneguidance #logicielguidance",
  yt=yt_short("Tarologue : la cliente veut qu'on retire les cartes, que répondre ?", ["tarologue", "tarot", "tirage de cartes", "cliente déçue", "cadre de séance", "logiciel tarologue", "logiciel guidance", "GuidPilot"]),
  fb="Elle veut qu'on retire les cartes, parce que la réponse ne lui plaît pas. L'erreur : dire oui tout de suite. 🃏\n\nLaissez passer l'émotion, rappelez votre règle, puis ouvrez une autre question. Et écrivez votre règle dans le descriptif de votre prestation, pour qu'elle la lise avant de réserver. Valable pour une consultation de tarot comme pour une séance de Reiki ou de sophrologie : le cadre se pose avant."),
 "2026-12-30T18:00:00": dict(file="mer-30_reel-energeticienne-seance-a-distance.mp4", noel=True,
  text="Énergéticienne : votre séance à distance, elle se passe comment, côté cliente ? Le parcours en 4 étapes. ✨\n\n1. Elle réserve sur votre page et règle en ligne.\n2. La veille, un rappel part par e-mail.\n3. Après la séance, votre compte rendu, écrit ou audio, arrive dans son espace sécurisé.\n4. Sa facture est numérotée automatiquement.\nUn outil pensé pour votre métier, pas un agenda de plus.\n" + DEMO + "\n\nVous travaillez surtout à distance, ou au cabinet ? 👇\n\n🎁 Jusqu'à demain, 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 {L}\n\n" + IA + "\n\n#energeticienne #soinenergetique #soinadistance #praticienneguidance #logicielguidance",
  yt=yt_short("Logiciel énergéticienne : la séance à distance, de la réservation à la facture", ["énergéticienne", "soin énergétique", "séance à distance", "compte rendu de séance", "réservation en ligne", "logiciel énergéticienne", "logiciel guidance", "GuidPilot"]),
  fb="Énergéticienne : votre séance à distance, elle se passe comment, côté cliente ? ✨\n\nElle réserve sur votre page et règle en ligne, un rappel part la veille par e-mail, votre compte rendu écrit ou audio arrive dans son espace sécurisé, et sa facture est numérotée automatiquement. Le même parcours sert à une praticienne Reiki, une magnétiseuse ou une médium qui reçoit à distance. " + DEMO),
 "2027-01-01T18:00:00": dict(file="ven-01_reel-vous-m-aviez-dit-2026.mp4", noel=False,
  text="« Vous m'aviez dit que 2026 serait mon année. » Médium, voyante : le message du 1er janvier qu'on préfère ne pas recevoir. 🌙\n\nNe vous justifiez pas, lisez d'abord. Relisez vos notes de séance : ce que vous aviez vraiment dit, avec vos mots (dans GuidPilot, elles sont dans sa fiche, jamais visibles par elle). Puis répondez en trois lignes : une séance éclaire un moment, elle ne décide pas à sa place.\n\n🔖 Enregistrez-la pour le jour où ce message arrivera.\nOn vous a déjà écrit ça ? 👇\n\n{E}\n\n" + IA + "\n\n#medium #voyance #voyante #consultationvoyance #praticienneguidance",
  yt=yt_short("Médium, voyante : « Vous m'aviez dit que ce serait mon année », que répondre ?", ["médium", "voyante", "voyance", "cliente déçue", "message à copier", "notes de séance", "logiciel voyance", "GuidPilot"]),
  fb="« Vous m'aviez dit que 2026 serait mon année. » Le message du 1er janvier qu'on préfère ne pas recevoir. 🌙\n\nNe vous justifiez pas, lisez d'abord. Relisez vos notes de séance, puis répondez en trois lignes : une séance éclaire un moment, elle ne décide pas à sa place. Médium, voyante, mais aussi coach de vie ou sophrologue : une séance n'est jamais une promesse."),
 "2027-01-03T18:00:00": dict(file="dim-03_reel-astrologue-heure-de-naissance.mp4", noel=False,
  text="Astrologue : « Je suis née vers midi, je crois. » Et son thème est prévu jeudi. ✨\n\nL'heure de naissance se demande avant la séance, pas pendant. Date, heure et lieu, écrits dès le descriptif de votre prestation. L'heure exacte figure souvent sur l'acte de naissance. Et si elle reste inconnue, dites ce que vous pourrez faire, ou pas.\nDans GuidPilot, elle vous répond dans la messagerie, et tout reste dans sa fiche.\n\n🔖 Enregistrez-la.\nVous demandez l'heure à quel moment ? 👇\n\n{E}\n\n" + IA + "\n\n#astrologue #astrologie #themeastral #heuredenaissance #logicielguidance",
  yt=yt_short("Astrologue : heure de naissance inconnue, quoi faire avant le thème astral ?", ["astrologue", "astrologie", "thème astral", "heure de naissance", "préparer une séance", "logiciel astrologue", "logiciel guidance", "GuidPilot"]),
  fb="« Je suis née vers midi, je crois. » Et son thème astral est prévu jeudi. ✨\n\nL'heure de naissance se demande avant la séance, pas pendant : date, heure et lieu écrits dès le descriptif de la prestation, l'heure exacte souvent sur l'acte de naissance. La même règle vaut pour toutes les praticiennes : ce dont vous avez besoin, demandez-le avant la séance."),
}
for dt, r in V.items():
    tz = "+01:00"
    sub = {"{O}": OFFRE, "{L}": "Lien en bio : guidpilot.fr/offre-fondatrice", "{E}": ESSAI}
    suby = {"{O}": YT_OFFRE, "{L}": "https://guidpilot.fr/offre-fondatrice", "{E}": YT_ESSAI}
    ig_text = r["text"]; yt_text = r["text"]
    for k, v in sub.items(): ig_text = ig_text.replace(k, v)
    media = [CDN + W + r["file"]]
    add(dt, {"autoPublish": True, "draft": False, "text": ig_text, "media": media, "videoCoverMilliseconds": 300,
             "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": pub(dt),
             "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}, "youtubeData": r["yt"]})
    fb = r["fb"] + (FB_TAIL_NOEL if r["noel"] else FB_TAIL) + "\n\n" + FB_IA
    add(dt, {"autoPublish": True, "draft": False, "text": fb, "media": media, "videoCoverMilliseconds": 300,
             "providers": [{"network": "facebook"}], "publicationDate": pub(dt), "facebookData": {"type": "REEL"}})

CARR = [
 ("2026-12-31", "jeu-31_carrousel-agenda-plein-elle-veut-une-place", 9,
  "Agenda plein jusqu'au 20 janvier, et elle veut une place cette semaine. Réflexologue, sophrologue, hypnothérapeute : 3 réponses à copier. 📅\n\nUne date ferme proposée tout de suite, un format court si vous en avez un, ou le lien vers vos créneaux. Et jamais « je vais essayer de vous caser ».\nDans GuidPilot, vos disponibilités sont réglées une fois : votre page n'affiche que vos créneaux libres.\n\nVous dites oui aux séances en plus ? 👇\n\n🔖 Enregistrez ce post pour votre prochaine semaine pleine.\n🎁 Dernier jour : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire. Jusqu'à ce soir minuit.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice\n\n#reflexologue #sophrologue #hypnotherapeute #cabinetbienetre #logicieltherapeute"),
 ("2027-01-02", "sam-02_carrousel-therapeute-holistique-plusieurs-approches", 8,
  "Thérapeute holistique : vous proposez plusieurs approches. Votre cliente s'y retrouve, au moment de réserver ? 🌿\n\nUne prestation par approche (descriptif, durée, tarif), la réservation et le règlement en ligne, votre compte rendu dans son espace sécurisé, puis sa facture numérotée et sa demande d'avis. Le parcours en 4 étapes, sur de vrais écrans.\nUn outil pensé pour votre métier, pas un agenda de plus.\n" + DEMO + "\n\nVos clientes hésitent entre quelles séances ? 👇\n\n💬 Commentez THÉRAPEUTE : je vous envoie la présentation en message privé.\n👉 14 jours gratuits, sans carte bancaire : lien en bio, guidpilot.fr\n\n#therapeuteholistique #praticienbienetre #cabinetbienetre #logicieltherapeute"),
]
for d, name, n, ig in CARR:
    add(d + "T10:00:00", {"autoPublish": True, "draft": False, "text": ig, "media": imgs(name, n), "providers": [{"network": "instagram"}],
                          "publicationDate": pub(d + "T10:00:00"), "instagramData": {"type": "POST", "isAiGenerated": False}})

DAY = {"lun": "2026-12-28", "mar": "2026-12-29", "mer": "2026-12-30", "jeu": "2026-12-31", "ven": "2027-01-01", "sam": "2027-01-02", "dim": "2027-01-03"}
for f in sorted((pathlib.Path(__file__).parent.parent / W / "stories").glob("*.jpg"), key=lambda f: (DAY[f.stem[:3]], f.stem)):
    n = f.stem; h = n.split("_")[1]; dt = f"{DAY[n[:3]]}T{h[:2]}:{h[2:]}:00"
    add(dt, {"autoPublish": True, "draft": False, "media": [RAW + W + "stories/" + n + ".jpg"], "providers": [{"network": "instagram"}],
             "publicationDate": pub(dt), "instagramData": {"type": "STORY", "isAiGenerated": False}})

spec = importlib.util.spec_from_file_location("sp", pathlib.Path(__file__).parent / "reels/specs_2026-12-28.py"); sp = importlib.util.module_from_spec(spec); spec.loader.exec_module(sp)
for k, s in sp.TT.items():
    add(s["date"], {"autoPublish": True, "draft": False, "text": s["caption"], "media": [CDN + "tiktok/lot-2026-12-28/" + s["file"]],
                    "providers": [{"network": "tiktok"}], "publicationDate": pub(s["date"]),
                    "tiktokData": {"privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentOwnBrand": True, "isAigc": True, "title": s["caption"], "disableComment": False, "disableDuet": False, "disableStitch": False}})

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "build"
    for i, p in enumerate(POSTS): (out / f"p28_{i:02d}.json").write_text(json.dumps(p["info"], ensure_ascii=False))
    (out / "p28_dates.txt").write_text("\n".join(f"{i:02d} {p['date']} {'+'.join(x['network'] for x in p['info']['providers'])}" for i, p in enumerate(POSTS)))
    print(len(POSTS), "posts"); [print(len(r["yt"]["title"]) + 8, r["yt"]["title"]) for r in V.values()]
    if "descr" in sys.argv:
        d = pathlib.Path(__file__).parent.parent / "tiktok/lot-2026-12-28/descriptions.md"
        d.write_text("# TikTok · lot du 28/12/2026 au 03/01/2027\n10:00 = conseil « Praticien : … », 18:00 = démo « Comment gagner du temps avec GuidPilot : … ». Aucune capture, aucune personne, aucun mot sensible, aucune offre ni prix.\n\n" + "\n".join(f"- {s['date'].replace('T', ' ')[:16]} · `{s['file']}` · {s['caption']}" for s in sp.TT.values()) + "\n")
