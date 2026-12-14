"""Stories FACEBOOK (14/12 au 20/12/2026) — reprise des stories Instagram de la semaine (atelier/carrousels/gen_semaine_2026-12-14.py,
base gen_semaine_2026-11-30.py), adaptées à Facebook. Même rendu, même contrôle de zone sûre.
- Calendrier de l'Avent J14 à J20 (12h30) : bandeau d'offre sans « lien en bio » → guidpilot.fr.
- Offre de Noël (16h) : « Lien en bio » → « guidpilot.fr/offre-fondatrice » (prix 99 € et date du 31 décembre autorisés
  pour l'offre de Noël — exception du 09/11/2026, comme sur Instagram).
- Teasers (20h) : carrousels de lun-14, mer-16, ven-18, dim-20 aussi publiés sur la page → « Nouvelle publication sur notre page 👆 ».
- Mot-clé THÉRAPEUTE (sam-19 20h) : sans mot-clé → « 14 jours gratuits, sans carte bancaire · guidpilot.fr ».
- Repris tels quels (image Instagram) : mar-15 20h question « agenda des fêtes », jeu-17 20h fonction « relances ».
Usage : python3 atelier/stories/specs_facebook_2026-12-14.py facebook/stories   → fb_<nom>.jpg
"""
import importlib.util, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
A = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("g", A / "carrousels" / "gen_semaine_2026-11-30.py")
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
st, mk = g.st, g.mk

OFF = "🎁 1 an de GuidPilot pour 99 € · jusqu’au 31 décembre · guidpilot.fr"
def avent(n, cls, label, title, sub):
    return st(cls, f'<div class="door"><div class="n">{n}</div><div class="l">Calendrier de l’Avent<b>{label}</b></div></div><h2 style="font-size:112px">{mk(title)}</h2><p>{mk(sub)}</p><div class="foot">{OFF}</div>', 100 + n)
def offre(cls, title, sub, seed, size=112):
    return st(cls, f'<div class="nk">Offre de Noël 🎁</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="cta">guidpilot.fr/offre-fondatrice</div>', seed)
def teaser(cls, kind, title, sub, seed):
    lab = {"Reel": ("Nouvelle vidéo", "Nouvelle vidéo sur notre page 👆"), "post": ("Nouvelle publication", "Nouvelle publication sur notre page 👆")}[kind]
    return st(cls, f'<div class="nk">{lab[0]}</div><h1 style="font-size:104px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">{lab[1]}</div>', seed)

def motcle(cls, kicker, title, sub, seed, size=104):
    return st(cls, f'<div class="nk">{kicker}</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">14 jours gratuits, sans carte bancaire · guidpilot.fr</div>', seed)

STO = {
 "fb_lun-14_1230_avent-j14": avent(14, "no2", "Jour 14 · guidance", "Une guidance écrite se lit [sur un téléphone]", "Des paragraphes de trois lignes, pas plus. Elle la relira jusqu’au bout."),
 "fb_lun-14_1600_noel-17-jours": offre("no1", "Il reste [17 jours]", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 71),
 "fb_lun-14_2000_teaser-pour-ma-fille": teaser("no3", "post", "« Vous pouvez regarder [pour ma fille ?] »", "La règle à écrire avant, et le message à copier.", 72),
 "fb_mar-15_1230_avent-j15": avent(15, "no1", "Jour 15 · thérapeutes", "Un verre d’eau [à portée de main]", "Posé avant qu’elle arrive. Elle n’aura pas à le demander."),
 "fb_mar-15_1600_noel-une-facture": offre("no2", "Votre année à 99 € [est facturée]", "Une facture pour votre comptabilité, comme tout achat professionnel. Payé une fois, jusqu’au 31 décembre.", 73, 104),
 "fb_mer-16_1230_avent-j16": avent(16, "no2", "Jour 16 · guidance", "Une cliente à l’étranger ? [Écrivez le fuseau]", "« 14 h, heure de Paris » dans la confirmation de la visio. Personne ne se trompe d’heure."),
 "fb_mer-16_1600_noel-vos-regles": offre("no3", "Vos prestations, vos tarifs, [vos horaires]", "C’est vous qui réglez tout. 1 an de GuidPilot pour 99 €, payé une fois, jusqu’au 31 décembre.", 75, 104),
 "fb_mer-16_2000_teaser-cartomancienne": teaser("no1", "post", "Cartomancienne : votre tirage écrit, [il arrive comment ?]", "Le parcours en 4 étapes, sur de vrais écrans.", 76),
 "fb_jeu-17_1230_avent-j17": avent(17, "no1", "Jour 17 · thérapeutes", "Notez [l’heure de fin,] pas seulement le début", "Dans votre agenda. Vous saurez quand la pause commence vraiment."),
 "fb_jeu-17_1600_noel-le-17": offre("no2", "Aujourd’hui, le 17 : [14 jours complets] avant le 31", "Un essai commencé ce soir finit le 31 décembre. Sans carte bancaire. Ensuite, 1 an pour 99 €.", 77, 96),
 "fb_ven-18_1230_avent-j18": avent(18, "no2", "Jour 18 · guidance", "« Vous voyez quoi pour moi en 2027 ? » [hors séance]", "Gardez une phrase prête : « Prenons un vrai moment pour ça. » Et votre lien."),
 "fb_ven-18_1600_noel-pas-d-abonnement": offre("no1", "Un seul paiement. [Rien à résilier.]", "99 € pour 12 mois, payé une fois. Aucun prélèvement automatique. Jusqu’au 31 décembre.", 79),
 "fb_ven-18_2000_teaser-4-phrases": teaser("no3", "post", "Votre présentation [en 4 phrases]", "Le modèle à remplir ce week-end.", 80),
 "fb_sam-19_1230_avent-j19": avent(19, "no1", "Jour 19 · thérapeutes", "Vérifiez votre adresse [sur la carte en ligne]", "Le bon numéro, le bon étage, le code. Elle arrivera à l’heure."),
 "fb_sam-19_1600_noel-le-1er-janvier": offre("no2", "Le 1er janvier, [l’offre disparaît]", "Jusqu’au 31 décembre : 1 an de GuidPilot pour 99 €, payé une fois. Ensuite, elle n’est plus proposée.", 81, 104),
 "fb_sam-19_2000_cabinet-therapeute": motcle("no3", "Sophrologue, Reiki, hypnose…", "Votre cabinet, [plus simple en 2027 ?]", "Réservation, paiement, factures et comptes rendus au même endroit.", 82, 100),
 "fb_dim-20_1230_avent-j20": avent(20, "no2", "Jour 20 · guidance", "Regardez [votre agenda de janvier]", "Où sont les trous ? Ouvrez des créneaux là où vous voulez recevoir."),
 "fb_dim-20_1600_noel-demarrer": offre("no1", "Il reste [11 jours.] Démarrer = 3 choses", "Un e-mail, vos prestations, vos horaires. Puis 1 an pour 99 €, payé une fois, jusqu’au 31 décembre.", 83, 100),
 "fb_dim-20_2000_teaser-le-2-janvier": teaser("no3", "post", "Le 2 janvier, [vous ne ferez plus ça.]", "Trois tâches qui peuvent rester en 2026.", 84),
}

def _nb(h):
    for a, c in ((" ?", "&nbsp;?"), (" !", "&nbsp;!"), (" :", "&nbsp;:"), (" ;", "&nbsp;;"), (" €", "&nbsp;€"), ("« ", "«&nbsp;"), (" »", "&nbsp;»")):
        h = h.replace(a, c)
    return h
STO = {k: _nb(v) for k, v in STO.items()}

def main(out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for name, s in STO.items():
            pg.set_content(f"<html><head><meta charset=utf-8><style>{g.CSS}</style></head><body>{s}</body></html>"); pg.wait_for_timeout(150)
            r = pg.evaluate("(()=>{const z=document.getElementById('zone');let t=1e9,b=0;for(const e of z.children){const q=e.getBoundingClientRect();t=Math.min(t,q.top);b=Math.max(b,q.bottom)};return [t,b,document.getElementById('logo').getBoundingClientRect().bottom, z.getBoundingClientRect().bottom]})()")
            ok = r[0] >= 250 and r[1] <= r[3] + 1 and r[2] <= 1580
            f = out / f"{name}.png"; pg.screenshot(path=str(f))
            Image.open(f).convert("RGB").save(f.with_suffix(".jpg"), quality=92); f.unlink()
            print(("OK " if ok else "HORS ZONE ") + name, [round(x) for x in r])
        b.close()

if __name__ == "__main__":
    main(sys.argv[1])
