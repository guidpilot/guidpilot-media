"""Légendes, titres YouTube et payloads Metricool — semaine du 30/11 au 06/12/2026 (lot lancé à la main par Normane le 29/11).
Chaque post Instagram / Facebook / YouTube = un conseil + l'appel à l'action vers l'offre (1 an pour 99 €, jusqu'au 31 décembre).
TikTok : neutre, aucune mention de l'offre (règle du 20/10 et du 09/11).
Usage : python3 posts_2026-11-30.py <SHA>  → build/posts_2026-11-30.json (liste de {date, info})."""
import json, sys, pathlib, importlib.util
SHA = sys.argv[1] if len(sys.argv) > 1 else "SHA"
CDN = f"https://cdn.jsdelivr.net/gh/guidpilot/guidpilot-media@{SHA}/"
RAW = f"https://raw.githubusercontent.com/guidpilot/guidpilot-media/{SHA}/"
W = "2026-11-30_au_06/"
TZ = "Europe/Paris"
IA = "Voix off générée par IA."
FB_IA = "🤖 Contenu créé avec l'IA : voix off générée par IA."
OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice"

def pub(dt): return {"dateTime": dt, "timezone": TZ}
def yt_short(title, tags): return {"title": title + " #shorts", "type": "short", "privacy": "public", "madeForKids": False, "isAiGeneratedContent": True, "category": "HOWTO_STYLE", "tags": tags}

POSTS = []
def add(dt, info): POSTS.append({"date": dt + "+01:00", "info": info})

# ---------- Instagram + YouTube Shorts ----------
REELS = {
 "2026-11-30T18:00:00": dict(file="lun-30_reel-retard-en-visio.mp4",
  text="Visio à 14 h. Votre cliente se connecte à 14 h 20. Voyante, tarologue, médium : vous faites quoi ? ⏰\n\nDécider sur le moment, c'est trop tard. Écrivez votre règle avant (« au-delà de 15 minutes, la séance est écourtée ou reportée »), et gardez une phrase calme pour le jour J.\nDans GuidPilot, vos conditions sont acceptées à la réservation et le rappel part la veille, avec le lien de la visio.\n\nLes retards, vous les gérez comment ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#voyance #tarologue #medium #guidance #praticienneguidance",
  yt=yt_short("Voyante, tarologue : que faire quand une cliente arrive en retard en visio ?", ["voyante", "tarologue", "médium", "consultation en visio", "retard cliente", "guidance", "logiciel voyance", "GuidPilot"])),
 "2026-12-01T18:00:00": dict(file="mar-01_reel-noel-voeux-clientes.mp4",
  text="Sophrologue, réflexologue, praticienne Reiki : vos vœux à vos clientes tiennent en 3 lignes. 🎄\n\nSon prénom. Un souvenir de l'année, sa première séance par exemple. Un souhait sincère. Et rien à vendre : pas de code promo dans un message de vœux.\nDans GuidPilot, la fiche de chaque cliente garde l'historique de ses séances : le souvenir est déjà là.\n\nVos vœux, vous les envoyez quand ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#sophrologue #reflexologue #reiki #praticienbienetre #fideliser",
  yt=yt_short("Sophrologue, Reiki : quel message de vœux envoyer à vos clientes ? 3 lignes", ["sophrologue", "praticienne Reiki", "réflexologue", "message de vœux clientes", "fidéliser ses clientes", "cabinet bien-être", "logiciel thérapeute", "GuidPilot"])),
 "2026-12-02T18:00:00": dict(file="mer-02_reel-noel-paye-une-fois.mp4",
  text="99 €, payés une seule fois. Tarologue, voyante, médium : et après ? Rien ne se prélève. 🎁\n\n14 jours d'essai sans carte bancaire. Puis un seul paiement, avant le 31 décembre, pour 12 mois d'accès. Au mois, c'est 29 €, soit 348 € sur un an.\nDans un an, aucun prélèvement automatique : vous renouvelez, vous passez au mensuel, ou vous arrêtez.\n\nUne question sur l'offre ? Posez-la en commentaire 👇\n\n👉 Lien en bio : guidpilot.fr/offre-fondatrice\n\n" + IA + "\n\n#tarologue #voyance #guidance #praticienneguidance #logicielguidance",
  yt=yt_short("Logiciel pour tarologue et voyante : 1 an pour 99 €, sans prélèvement automatique", ["tarologue", "voyante", "médium", "logiciel voyance", "logiciel guidance", "GuidPilot", "réservation en ligne", "offre de Noël"])),
 "2026-12-04T18:00:00": dict(file="ven-04_reel-tirage-pour-2027.mp4",
  text="« Vous faites un tirage pour 2027 ? » Tarologue, cartomancienne : la question revient chaque décembre. 🔮\n\nPréparez la réponse : une prestation créée exprès, avec un nom clair, un format (écrit, vocal ou visio), un tarif affiché, un délai et un nombre de places.\nDans GuidPilot, vous l'ajoutez à vos prestations : elle réserve, elle règle, et sa guidance l'attend dans son espace.\n\nVotre guidance de l'année, elle est prête ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#tarologue #cartomancie #guidance #tirage2027 #praticienneguidance",
  yt=yt_short("Tarologue : comment proposer votre tirage de l'année 2027 sans improviser", ["tarologue", "cartomancienne", "tirage 2027", "guidance de l'année", "voyance", "prestation tarot", "logiciel tarologue", "GuidPilot"])),
 "2026-12-06T18:00:00": dict(file="dim-06_reel-noel-avant-le-31.mp4",
  text="« Je peux avoir ma guidance avant le 31 ? » Voyante, médium, tarologue : fin décembre, tout le monde la veut. 🎄\n\nFixez une date limite de commande (le 20, par exemple). Écrivez-la partout : bio, story, page de réservation. Après, proposez janvier, avec votre lien.\nDans GuidPilot, vos clientes ne voient que les créneaux que vous ouvrez.\n\nVotre date limite, c'est quand ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#voyance #medium #tarologue #guidance #praticienneguidance",
  yt=yt_short("Voyante, tarologue : gérer les demandes de guidance avant le 31 décembre", ["voyante", "médium", "tarologue", "guidance", "fin d'année", "organisation praticienne", "logiciel voyance", "GuidPilot"])),
}
for dt, r in REELS.items():
    add(dt, {"autoPublish": True, "draft": False, "text": r["text"], "media": [CDN + W + r["file"]], "videoCoverMilliseconds": 500,
             "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": pub(dt),
             "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}, "youtubeData": r["yt"]})

CARR = {
 "2026-12-03T10:00:00": dict(name="jeu-03_carrousel-tarifs-janvier-message", n=9,
  text="Vos tarifs changent en janvier ? Sophrologue, réflexologue, praticienne Reiki : dites-le en décembre. 💬\n\nTrois à quatre semaines avant, comme une information et pas comme une excuse. Les séances déjà réservées restent au tarif actuel. Le message prêt à copier est dans le carrousel.\nDans GuidPilot, le tarif et la durée de chaque prestation sont affichés sur votre page de réservation.\n\nVos tarifs bougent-ils en 2027 ? 👇\n\n🔖 Enregistrez ce post pour le jour où vous écrirez votre message.\n" + OFFRE + "\n\n#sophrologue #reflexologue #reiki #praticienbienetre #tarifs"),
 "2026-12-05T10:00:00": dict(name="sam-05_carrousel-noel-reiki-5-messages", n=8,
  text="Praticienne Reiki : 5 messages que vos clientes ne vous envoient plus. 🎄\n\n« Vous avez une place samedi ? », « Je vous règle comment ? », « C'est à quelle heure, déjà ? », « Vous pouvez m'envoyer la facture ? », « On avait dit quoi, la dernière fois ? » : elles trouvent la réponse seules.\nUn outil pensé pour votre métier, pas un agenda de plus.\n\nLequel recevez-vous le plus souvent ? 👇\n\n" + OFFRE + "\n\n#reiki #praticiennereiki #energeticienne #praticienbienetre #logicieltherapeute"),
}
for dt, c in CARR.items():
    add(dt, {"autoPublish": True, "draft": False, "text": c["text"], "media": [RAW + W + f"{c['name']}-{i:02d}.jpg" for i in range(1, c["n"] + 1)],
             "providers": [{"network": "instagram"}], "publicationDate": pub(dt), "instagramData": {"type": "POST", "isAiGenerated": False}})

# ---------- Stories Instagram (20 : calendrier de l'Avent 12h30, offre de Noël 16h, teaser 20h) ----------
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, pathlib.Path(__file__).parent / path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
DAY = {"lun": "2026-11-30", "mar": "2026-12-01", "mer": "2026-12-02", "jeu": "2026-12-03", "ven": "2026-12-04", "sam": "2026-12-05", "dim": "2026-12-06"}
for f in sorted((pathlib.Path(__file__).parent.parent / W / "stories").glob("*.jpg")):
    n = f.stem; h = n.split("_")[1]
    dt = f"{DAY[n[:3]]}T{h[:2]}:{h[2:]}:00"
    add(dt, {"autoPublish": True, "draft": False, "media": [RAW + W + "stories/" + n + ".jpg"], "providers": [{"network": "instagram"}],
             "publicationDate": pub(dt), "instagramData": {"type": "STORY", "isAiGenerated": False}})

# ---------- TikTok ----------
for k, s in load("reels/specs_2026-11-30.py", "sp").TT.items():
    add(s["date"], {"autoPublish": True, "draft": False, "text": s["caption"], "media": [CDN + "tiktok/lot-2026-11-30/" + s["file"]],
                    "providers": [{"network": "tiktok"}], "publicationDate": pub(s["date"]),
                    "tiktokData": {"privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentOwnBrand": True, "isAigc": True, "title": s["caption"], "disableComment": False, "disableDuet": False, "disableStitch": False}})

# ---------- Facebook ----------
PUBLICS = "✨ GuidPilot : un outil conçu pour les praticiens en guidance (tarot, voyance, médiumnité, astrologie) et les thérapeutes du bien-être (Reiki, LaHoChi, sophrologie, hypnose, réflexologie)."
FB_TAIL = "\n\n" + PUBLICS + "\n👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr\n🎁 Jusqu'au 31 décembre : 1 an pour 99 €, payé une fois → https://guidpilot.fr/offre-fondatrice"
FB_NOEL = "\n\n🎁 Offre de Noël : 1 an de GuidPilot pour 99 € au lieu de 348 €, payé une fois, aucun prélèvement automatique. Jusqu'au 31 décembre, après 14 jours d'essai sans carte bancaire.\n" + PUBLICS + "\n👉 https://guidpilot.fr/offre-fondatrice"
def imgs(name, n): return [RAW + W + f"{name}-{i:02d}.jpg" for i in range(1, n + 1)]
FB = [
 ("2026-11-30T18:00:00", "REEL", [CDN + W + "lun-30_reel-retard-en-visio.mp4"],
  "Visio à 14 h. Votre cliente se connecte à 14 h 20. Vous faites quoi ? ⏰\n\nDécider sur le moment, c'est trop tard. Écrivez votre règle avant (« au-delà de 15 minutes, la séance est écourtée ou reportée ») et gardez une phrase calme pour le jour J. Valable pour une consultation de voyance comme pour une séance de sophrologie à distance." + FB_TAIL + "\n\n" + FB_IA),
 ("2026-12-01T18:00:00", "REEL", [CDN + W + "mar-01_reel-noel-voeux-clientes.mp4"],
  "Vos vœux à vos clientes : 3 lignes, pas une de plus. 🎄\n\nSon prénom, un souvenir de l'année, un souhait sincère. Et rien à vendre. Que vous soyez praticienne Reiki, sophrologue ou tarologue, c'est le message que vos clientes gardent." + FB_TAIL + "\n\n" + FB_IA),
 ("2026-12-02T18:00:00", "REEL", [CDN + W + "mer-02_reel-noel-paye-une-fois.mp4"],
  "99 €, payés une seule fois. Et après ? Rien ne se prélève. 🎁\n\n14 jours d'essai sans carte bancaire, puis un seul paiement pour 12 mois d'accès. Dans un an, vous choisissez : renouveler, passer au mensuel, ou arrêter." + FB_NOEL + "\n\n" + FB_IA),
 ("2026-12-03T12:45:00", "POST", imgs("jeu-03_carrousel-tarifs-janvier-message", 9),
  "Vos tarifs changent en janvier ? Dites-le en décembre. 💬\n\nTrois à quatre semaines avant, comme une information et pas comme une excuse, avec un message prêt à copier. Pour les thérapeutes (sophrologie, Reiki, réflexologie) comme pour les praticiennes en guidance (tarot, voyance)." + FB_TAIL),
 ("2026-12-04T18:00:00", "REEL", [CDN + W + "ven-04_reel-tirage-pour-2027.mp4"],
  "« Vous faites un tirage pour 2027 ? » La question revient chaque décembre. 🔮\n\nPréparez la réponse : une prestation créée exprès, avec un nom clair, un format, un tarif affiché, un délai et un nombre de places. L'idée vaut aussi pour une séance « bilan de l'année » en sophrologie ou en Reiki." + FB_TAIL + "\n\n" + FB_IA),
 ("2026-12-05T12:45:00", "POST", imgs("sam-05_carrousel-noel-reiki-5-messages", 8),
  "Praticienne Reiki : 5 messages que vos clientes ne vous envoient plus. 🎄\n\nLa place du samedi, le règlement, l'heure du rendez-vous, la facture, le compte rendu de la dernière fois : elles trouvent la réponse seules. Et c'est pareil pour une tarologue ou une sophrologue." + FB_NOEL),
 ("2026-12-06T18:00:00", "REEL", [CDN + W + "dim-06_reel-noel-avant-le-31.mp4"],
  "« Je peux l'avoir avant le 31 ? » Fin décembre, tout le monde veut son rendez-vous. 🎄\n\nFixez une date limite, écrivez-la partout, et après cette date proposez janvier avec votre lien. Pour les praticiennes en guidance comme pour les thérapeutes dont l'agenda déborde avant les fêtes." + FB_TAIL + "\n\n" + FB_IA),
]
for dt, typ, media, text in FB:
    info = {"autoPublish": True, "draft": False, "text": text, "media": media, "providers": [{"network": "facebook"}], "publicationDate": pub(dt), "facebookData": {"type": typ}}
    if typ == "REEL": info["videoCoverMilliseconds"] = 500
    add(dt, info)

out = pathlib.Path(__file__).parent / "build" / "posts_2026-11-30.json"
out.write_text(json.dumps(POSTS, ensure_ascii=False, indent=1))
print(len(POSTS), "posts →", out)
