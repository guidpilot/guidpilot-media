"""Légendes, titres YouTube et payloads Metricool — semaine du 07 au 13/12/2026 (lot lancé à la main par Normane le 06/12).
Thématique de Noël : conseil + appel à l'action vers l'offre (1 an pour 99 €, jusqu'au 31 décembre) + démos sur tous les réseaux.
Test Instagram (décision du 01/12) : 4 posts Instagram (lun Reel, mer Reel démo en captures réelles, ven carrousel, dim Reel).
Les démos du mardi et du samedi partent en Short YouTube + Reel Facebook seulement. TikTok : neutre, aucune mention de l'offre.
Usage : python3 posts_2026-12-07.py <SHA>  → build/posts_2026-12-07.json (liste de {date, info})."""
import json, sys, pathlib, importlib.util
SHA = sys.argv[1] if len(sys.argv) > 1 else "SHA"
CDN = f"https://raw.githubusercontent.com/guidpilot/guidpilot-media/{SHA}/"  # 06/12 : jsDelivr refusé par Metricool pour 3 vidéos, URL raw utilisée partout
RAW = f"https://raw.githubusercontent.com/guidpilot/guidpilot-media/{SHA}/"
W = "2026-12-07_au_13/"
TZ = "Europe/Paris"
IA = "Voix off générée par IA."
FB_IA = "🤖 Contenu créé avec l'IA : voix off générée par IA."
DEMO = "Écrans : compte de démonstration, données fictives."
OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 Lien en bio : guidpilot.fr/offre-fondatrice"
YT_OFFRE = "🎁 Jusqu'au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois, après 14 jours d'essai sans carte bancaire.\n👉 https://guidpilot.fr/offre-fondatrice"

def pub(dt): return {"dateTime": dt, "timezone": TZ}
def yt_short(title, tags): return {"title": title + " #shorts", "type": "short", "privacy": "public", "madeForKids": False, "isAiGeneratedContent": True, "category": "HOWTO_STYLE", "tags": tags}

POSTS = []
def add(dt, info): POSTS.append({"date": dt + "+01:00", "info": info})

# ---------- Instagram + YouTube Shorts (3 Reels) ----------
REELS = {
 "2026-12-07T18:00:00": dict(file="lun-07_reel-noel-apres-les-fetes.mp4",
  text="« Je verrai après les fêtes. » Sophrologue, réflexologue, praticienne Reiki : en décembre, vous l'entendez chaque semaine. 🎄\n\nSi vous répondez juste « d'accord », en janvier elle aura oublié. Dites oui, proposez deux dates en janvier, et laissez votre lien de réservation : elle choisit quand elle veut.\nDans GuidPilot, vos créneaux de janvier sont déjà en ligne sur votre page.\n\nVos créneaux de janvier, ils sont ouverts ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#sophrologue #reflexologue #reiki #praticienbienetre #cabinetbienetre",
  yt=yt_short("Sophrologue, Reiki : que répondre à « je verrai après les fêtes » ?", ["sophrologue", "praticienne Reiki", "réflexologue", "prise de rendez-vous", "cliente indécise", "cabinet bien-être", "logiciel thérapeute", "GuidPilot"])),
 "2026-12-09T18:00:00": dict(file="mer-09_reel-demo-relances.mp4",
  text="Qui n'est pas revenue cette année ? Tarologue, voyante, astrologue : la liste est déjà faite. 📋\n\nDans GuidPilot, vous choisissez un délai (30, 60, 90 jours ou sur mesure). Chaque matin, l'outil repère les clientes qui n'ont pas repris rendez-vous : vous cliquez sur « Envoyer » ou sur « Ignorer ». Elle reçoit un e-mail à votre nom, avec un bouton pour reprendre rendez-vous.\n" + DEMO + "\n\nAvant les fêtes, à qui écririez-vous ? 👇\n\n" + OFFRE + "\n\n" + IA + "\n\n#tarologue #voyance #astrologue #logicielguidance #fideliser",
  yt=yt_short("Logiciel pour tarologue et voyante : relancer les clientes qui ne sont pas revenues", ["tarologue", "voyante", "astrologue", "relance clientes", "fidélisation", "logiciel voyance", "logiciel guidance", "GuidPilot"])),
 "2026-12-13T18:00:00": dict(file="dim-13_reel-noel-la-vraie-date.mp4",
  text="L'offre de Noël finit le 31. Tarologue, voyante, médium : la vraie date, c'est le 17. 🎁\n\nL'essai dure 14 jours, sans carte bancaire. Commencé le 17, il se termine le 31 : vous testez avec vos vraies prestations, puis vous décidez. 1 an pour 99 €, payé une fois. Et si ça ne vous convient pas, il ne se passe rien : vous n'avez donné aucune carte.\n\nUne question sur l'offre ? Posez-la en commentaire 👇\n\n👉 Lien en bio : guidpilot.fr/offre-fondatrice\n\n" + IA + "\n\n#tarologue #voyance #guidance #praticienneguidance #logicielguidance",
  yt=yt_short("Logiciel pour tarologue et voyante : 14 jours d'essai, puis 1 an pour 99 €", ["tarologue", "voyante", "médium", "logiciel voyance", "logiciel guidance", "GuidPilot", "essai gratuit", "offre de Noël"])),
}
for dt, r in REELS.items():
    add(dt, {"autoPublish": True, "draft": False, "text": r["text"], "media": [CDN + W + r["file"]], "videoCoverMilliseconds": 500,
             "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": pub(dt),
             "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}, "youtubeData": r["yt"]})

# ---------- YouTube Shorts seuls (2 démos) ----------
SHORTS = {
 "2026-12-08T18:00:00": dict(file="mar-08_demo-avis-en-decembre.mp4",
  text="En décembre, vos clientes vous remercient… en message privé, là où aucune future cliente ne le lira.\n\nDans GuidPilot, après une séance réalisée, vous envoyez une demande d'avis. Vous suivez les réponses et vous relancez si besoin. L'avis publié s'affiche sur votre page de réservation, à côté de vos créneaux.\n\nPour les sophrologues, praticiennes Reiki, réflexologues, hypnothérapeutes, et les praticiennes en guidance.\n\n" + YT_OFFRE + "\n\n" + DEMO + " " + IA + "\n\n#sophrologue #reiki #avisclients #logicieltherapeute",
  yt=yt_short("Sophrologue, Reiki : comment obtenir des avis clients (démo GuidPilot)", ["sophrologue", "praticienne Reiki", "réflexologue", "avis clients", "demande d'avis", "logiciel thérapeute", "cabinet bien-être", "GuidPilot"])),
 "2026-12-12T18:00:00": dict(file="sam-12_demo-guidances-de-l-annee.mp4",
  text="« Vous avez encore ma guidance de mars ? » En fin d'année, la question revient.\n\nDans GuidPilot, chaque guidance, écrite ou audio, est rangée : vous cherchez par titre ou par cliente. Et votre cliente la retrouve seule, dans son espace privé.\n\nPour les tarologues, voyantes, médiums, astrologues, cartomanciennes.\n\n" + YT_OFFRE + "\n\n" + DEMO + " " + IA + "\n\n#tarologue #voyance #guidance #logicielvoyance",
  yt=yt_short("Tarologue, voyante : retrouver toutes vos guidances écrites et audio (démo GuidPilot)", ["tarologue", "voyante", "médium", "guidance écrite", "guidance audio", "logiciel voyance", "espace client", "GuidPilot"])),
}
for dt, r in SHORTS.items():
    add(dt, {"autoPublish": True, "draft": False, "text": r["text"], "media": [CDN + W + r["file"]],
             "providers": [{"network": "youtube"}], "publicationDate": pub(dt), "youtubeData": r["yt"]})

# ---------- Instagram : carrousel ----------
CARR = {
 "2026-12-11T10:00:00": dict(name="ven-11_carrousel-noel-seance-recue-en-cadeau", n=8,
  text="Elle a reçu votre séance en cadeau. Sophrologue, praticienne Reiki, réflexologue : elle n'a rien demandé. 🎁\n\n« Je ne sais même pas ce que c'est », « on m'a un peu forcé la main », « elle va vouloir me vendre la suite » : ce qu'elle pense, et ce que vous pouvez dire, est dans le carrousel.\nDans GuidPilot, la carte cadeau s'achète sur votre page : vous choisissez les séances, les montants et la durée de validité.\n\nVous recevez des clientes venues avec un bon cadeau ? 👇\n\n🔖 Enregistrez ce post avant les fêtes.\n" + OFFRE + "\n\n#sophrologue #reiki #reflexologue #praticienbienetre #cartecadeau"),
}
for dt, c in CARR.items():
    add(dt, {"autoPublish": True, "draft": False, "text": c["text"], "media": [RAW + W + f"{c['name']}-{i:02d}.jpg" for i in range(1, c["n"] + 1)],
             "providers": [{"network": "instagram"}], "publicationDate": pub(dt), "instagramData": {"type": "POST", "isAiGenerated": False}})

# ---------- Stories Instagram (18 : calendrier de l'Avent 12h30, offre de Noël 16h, teaser 20h) ----------
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, pathlib.Path(__file__).parent / path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
DAY = {"lun": "2026-12-07", "mar": "2026-12-08", "mer": "2026-12-09", "jeu": "2026-12-10", "ven": "2026-12-11", "sam": "2026-12-12", "dim": "2026-12-13"}
for f in sorted((pathlib.Path(__file__).parent.parent / W / "stories").glob("*.jpg")):
    n = f.stem; h = n.split("_")[1]
    dt = f"{DAY[n[:3]]}T{h[:2]}:{h[2:]}:00"
    add(dt, {"autoPublish": True, "draft": False, "media": [RAW + W + "stories/" + n + ".jpg"], "providers": [{"network": "instagram"}],
             "publicationDate": pub(dt), "instagramData": {"type": "STORY", "isAiGenerated": False}})

# ---------- TikTok ----------
for k, s in load("reels/specs_2026-12-07.py", "sp").TT.items():
    add(s["date"], {"autoPublish": True, "draft": False, "text": s["caption"], "media": [CDN + "tiktok/lot-2026-12-07/" + s["file"]],
                    "providers": [{"network": "tiktok"}], "publicationDate": pub(s["date"]),
                    "tiktokData": {"privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentOwnBrand": True, "isAigc": True, "title": s["caption"], "disableComment": False, "disableDuet": False, "disableStitch": False}})

# ---------- Facebook ----------
PUBLICS = "✨ GuidPilot : un outil conçu pour les praticiens en guidance (tarot, voyance, médiumnité, astrologie) et les thérapeutes du bien-être (Reiki, LaHoChi, sophrologie, hypnose, réflexologie)."
FB_TAIL = "\n\n" + PUBLICS + "\n👉 14 jours gratuits, sans carte bancaire : https://guidpilot.fr\n🎁 Jusqu'au 31 décembre : 1 an pour 99 €, payé une fois → https://guidpilot.fr/offre-fondatrice"
FB_NOEL = "\n\n🎁 Offre de Noël : 1 an de GuidPilot pour 99 € au lieu de 348 €, payé une fois, aucun prélèvement automatique. Jusqu'au 31 décembre, après 14 jours d'essai sans carte bancaire.\n" + PUBLICS + "\n👉 https://guidpilot.fr/offre-fondatrice"
def imgs(name, n): return [RAW + W + f"{name}-{i:02d}.jpg" for i in range(1, n + 1)]
FB = [
 ("2026-12-07T18:00:00", "REEL", [CDN + W + "lun-07_reel-noel-apres-les-fetes.mp4"],
  "« Je verrai après les fêtes. » En décembre, vous l'entendez chaque semaine. 🎄\n\nDites oui, proposez tout de suite deux dates en janvier, et laissez votre lien de réservation. Valable pour une séance de sophrologie ou de Reiki comme pour une consultation de tarot." + FB_TAIL + "\n\n" + FB_IA),
 ("2026-12-08T18:00:00", "REEL", [CDN + W + "mar-08_demo-avis-en-decembre.mp4"],
  "En décembre, vos clientes vous remercient… et ces mots disparaissent dans vos messages privés. 💬\n\nDémonstration : dans GuidPilot, vous envoyez une demande d'avis après une séance réalisée, vous suivez les réponses, et l'avis publié s'affiche sur votre page, à côté de vos créneaux. " + DEMO + FB_TAIL + "\n\n" + FB_IA),
 ("2026-12-09T18:00:00", "REEL", [CDN + W + "mer-09_reel-demo-relances.mp4"],
  "Qui n'est pas revenue cette année ? La liste est déjà faite. 📋\n\nDémonstration : vous choisissez un délai, GuidPilot repère chaque matin les clientes qui n'ont pas repris rendez-vous, et vous décidez d'envoyer ou d'ignorer. Pour les praticiennes en guidance comme pour les thérapeutes. " + DEMO + FB_TAIL + "\n\n" + FB_IA),
 ("2026-12-11T12:45:00", "POST", imgs("ven-11_carrousel-noel-seance-recue-en-cadeau", 8),
  "Elle a reçu votre séance en cadeau. Elle n'a rien demandé. 🎁\n\nCe qu'elle pense en arrivant, et ce que vous pouvez lui dire : quatre situations, quatre phrases. Pour une séance de Reiki ou de sophrologie comme pour une guidance offerte à Noël." + FB_TAIL),
 ("2026-12-12T18:00:00", "REEL", [CDN + W + "sam-12_demo-guidances-de-l-annee.mp4"],
  "« Vous avez encore ma guidance de mars ? » En fin d'année, la question revient. 🔎\n\nDémonstration : dans GuidPilot, chaque guidance ou compte rendu, écrit ou audio, est rangé. Vous cherchez par titre ou par cliente, et elle le retrouve seule dans son espace privé. " + DEMO + FB_TAIL + "\n\n" + FB_IA),
 ("2026-12-13T18:00:00", "REEL", [CDN + W + "dim-13_reel-noel-la-vraie-date.mp4"],
  "L'offre de Noël finit le 31. La vraie date, c'est le 17. 🎁\n\nL'essai dure 14 jours, sans carte bancaire : commencé le 17, il se termine le 31. Vous testez avec vos vraies prestations, puis vous décidez." + FB_NOEL + "\n\n" + FB_IA),
]
for dt, typ, media, text in FB:
    info = {"autoPublish": True, "draft": False, "text": text, "media": media, "providers": [{"network": "facebook"}],
            "publicationDate": pub(dt), "facebookData": {"type": typ}}
    if typ == "REEL": info["videoCoverMilliseconds"] = 500
    add(dt, info)

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "build" / "posts_2026-12-07.json"
    out.write_text(json.dumps(POSTS, ensure_ascii=False, indent=1))
    from collections import Counter
    print(len(POSTS), "posts", Counter("+".join(p["network"] for p in x["info"]["providers"]) for x in POSTS))
