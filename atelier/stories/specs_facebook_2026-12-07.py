"""Stories FACEBOOK (07/12 au 13/12/2026) — reprise des stories Instagram de la semaine (habillage Noël de
atelier/carrousels/gen_semaine_2026-12-07.py, base gen_semaine_2026-11-30.py), adaptées à Facebook. Même rendu, même contrôle de zone sûre.
- Calendrier de l'Avent J7 à J13 (12h30) : bandeau d'offre sans « lien en bio » → guidpilot.fr ;
  J12 « Cliquez sur votre lien en bio » (geste Instagram) → « Testez votre lien de réservation ».
- Offre de Noël (16h) : « Lien en bio » → « guidpilot.fr/offre-fondatrice » ; dim-13 « Répondez à cette story » → même bandeau
  (prix 99 € et date du 31 décembre autorisés pour l'offre de Noël — exception du 09/11/2026, comme sur Instagram).
- Teasers (20h) : Reels de lun-07, mer-09, dim-13 aussi publiés sur la page → « Nouvelle vidéo sur notre page 👆 » ;
  carrousel de ven-11 aussi publié sur la page → « Nouvelle publication sur notre page 👆 ».
Usage : python3 atelier/stories/specs_facebook_2026-12-07.py facebook/stories   → fb_<nom>.jpg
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

STO = {
 "fb_lun-07_1230_avent-j7": avent(7, "no1", "Jour 7 · thérapeutes", "Une photo de [l’entrée de votre cabinet]", "Envoyée avant la première séance : elle sait déjà où sonner."),
 "fb_lun-07_1600_noel-24-jours": offre("no2", "Il reste [24 jours]", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 51),
 "fb_lun-07_2000_teaser-apres-les-fetes": teaser("no3", "Reel", "« Je verrai [après les fêtes.] »", "Trois réponses. Une seule garde la porte ouverte.", 52),
 "fb_mar-08_1230_avent-j8": avent(8, "no2", "Jour 8 · guidance", "Notez [sa question exacte] avant de commencer", "Avec ses mots à elle. Votre guidance y répondra mieux."),
 "fb_mar-08_1600_noel-zero-commission": offre("no1", "[0 % de commission] sur vos séances", "Ce que vos clientes règlent vous revient, hors frais du moyen de paiement. 1 an de GuidPilot : 99 €, jusqu’au 31 décembre.", 53, 104),
 "fb_mer-09_1230_avent-j9": avent(9, "no1", "Jour 9 · thérapeutes", "Votre lien de réservation [dans votre profil WhatsApp]", "Dans la description de votre compte professionnel : il travaille quand vous êtes en séance."),
 "fb_mer-09_1600_noel-pour-qui": offre("no3", "Pensé [pour votre métier]", "Tarologue, voyante, astrologue, sophrologue, praticienne Reiki, hypnothérapeute… 1 an pour 99 €, jusqu’au 31 décembre.", 54),
 "fb_mer-09_2000_teaser-relances": teaser("no2", "Reel", "Qui n’est [pas revenue] cette année ?", "La liste est déjà faite. On vous montre l’écran.", 55),
 "fb_jeu-10_1230_avent-j10": avent(10, "no2", "Jour 10 · guidance", "Répondez à vos messages [à heure fixe]", "Deux fois par jour, par exemple. Vos consultantes s’y habituent vite."),
 "fb_jeu-10_1600_noel-pendant-l-essai": offre("no1", "Déjà en essai ? [L’offre est pour vous aussi]", "Vous pouvez prendre l’année à 99 € pendant vos 14 jours d’essai. Jusqu’au 31 décembre.", 56, 100),
 "fb_ven-11_1230_avent-j11": avent(11, "no1", "Jour 11 · thérapeutes", "Vos [3 questions] les plus fréquentes", "Écrivez les réponses sur votre page. Vous ne les retaperez plus."),
 "fb_ven-11_1600_noel-avant-le-17": offre("no2", "Tester 14 jours avant le 31 ? [Commencez avant le 17]", "L’essai dure 14 jours, sans carte bancaire. L’offre à 99 € se termine le 31 décembre.", 57, 96),
 "fb_ven-11_2000_teaser-seance-cadeau": teaser("no3", "post", "Elle a reçu votre séance [en cadeau.]", "Elle n’a rien demandé. Ce qu’elle pense, ce que vous pouvez dire.", 58),
 "fb_sam-12_1230_avent-j12": avent(12, "no2", "Jour 12 · guidance", "Testez [votre lien de réservation]", "Depuis un autre téléphone. Vous arrivez bien là où vous pensiez ?"),
 "fb_sam-12_1600_noel-rien-a-installer": offre("no3", "[Rien à installer,] aucun frais de mise en place", "Un compte, vos prestations, votre lien. 1 an pour 99 €, payé une fois, jusqu’au 31 décembre.", 59, 104),
 "fb_dim-13_1230_avent-j13": avent(13, "no1", "Jour 13 · thérapeutes", "Choisissez votre [première séance de janvier]", "Fixez la date, puis annoncez-la. Vos clientes attendent de savoir."),
 "fb_dim-13_1600_noel-18-jours": offre("no2", "[18 jours.] Qu’est-ce qui vous retient ?", "1 an de GuidPilot pour 99 €, jusqu’au 31 décembre.", 60, 108),
 "fb_dim-13_2000_teaser-la-vraie-date": teaser("no1", "Reel", "L’offre finit le 31. La vraie date, [c’est le 17.]", "On vous explique pourquoi.", 61),
}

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
