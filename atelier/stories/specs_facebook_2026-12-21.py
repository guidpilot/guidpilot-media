"""Stories FACEBOOK (21/12 au 27/12/2026) — reprise des stories Instagram de la semaine de Noël (atelier/carrousels/gen_semaine_2026-12-21.py,
base gen_semaine_2026-11-30.py), adaptées à Facebook. Même rendu, même contrôle de zone sûre.
- Calendrier de l'Avent J21 à J24 (12h30) : bandeau d'offre sans « lien en bio » → guidpilot.fr.
- Offre de Noël (16h) : « Lien en bio » → « guidpilot.fr/offre-fondatrice » (99 € et 31 décembre autorisés, exception du 09/11/2026).
  lun-21 : la mention « 29 € par mois, soit 348 € l'année » (prix de l'abonnement) est remplacée par la phrase standard de l'offre.
  mer-23 « Répondez à cette story » (offre) → même bandeau, comme dim-13.
- Teasers (20h) : Reels de lun-21, mer-23, sam-26, dim-27 et carrousel de mar-22 aussi publiés sur la page → « sur notre page 👆 ».
- Repris tels quels (image Instagram) : jeu-24 16h bon réveillon, ven-25 12h30 Joyeux Noël, sam-26 12h30 et dim-27 12h30 (questions).
Usage : python3 atelier/stories/specs_facebook_2026-12-21.py facebook/stories   → fb_<nom>.jpg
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
 "fb_lun-21_1230_avent-j21": avent(21, "no2", "Jour 21 · guidance", "Regardez ce que la caméra montre [derrière vous]", "Avant une visio : un fond rangé, une lumière de face. Elle ne regardera que vous."),
 "fb_lun-21_1600_noel-10-jours": offre("no1", "Il reste [10 jours]", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 141),
 "fb_lun-21_2000_teaser-c-est-urgent": teaser("no3", "Reel", "24 décembre, 18:40. [« C’est urgent. »]", "Trois réflexes, et la réponse à copier.", 142),
 "fb_mar-22_1230_avent-j22": avent(22, "no1", "Jour 22 · thérapeutes", "Chauffez la pièce [20 minutes avant]", "En décembre, elle arrive du froid. Une pièce tiède, et la séance a déjà commencé."),
 "fb_mar-22_1600_noel-27-centimes": offre("no2", "99 € l’année, c’est [27 centimes par jour]", "1 an de GuidPilot, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 143, 100),
 "fb_mar-22_2000_teaser-factures": teaser("no3", "post", "Le 1er janvier, vos factures [repartent à 001 ?]", "Une règle, et deux façons de faire.", 144),
 "fb_mer-23_1230_avent-j23": avent(23, "no2", "Jour 23 · guidance", "Notez 3 phrases de clientes [qui vous ont touchée]", "Gardez-les pour vous. Vous les relirez un jour de doute."),
 "fb_mer-23_1600_noel-une-question": offre("no1", "Une question [avant de vous décider ?]", "1 an de GuidPilot pour 99 €, payé une fois, jusqu’au 31 décembre. Tout est expliqué sur la page de l’offre.", 145, 104),
 "fb_mer-23_2000_teaser-numerologue": teaser("no3", "Reel", "Numérologue : [« C’est quoi, mon année 2027 ? »]", "Le studio de numérologie, en 3 étapes.", 146),
 "fb_jeu-24_1230_avent-j24": avent(24, "no3", "Jour 24 · pour vous", "Ce soir, [coupez les notifications]", "Dernière case du calendrier. Vos clientes comprendront. Merci de l’avoir suivi."),
 "fb_sam-26_1600_noel-pendant-l-essai": offre("no1", "Il reste [5 jours.] L’offre se prend pendant l’essai", "Un compte créé aujourd’hui, sans carte bancaire. Puis 99 € pour 12 mois, avant le 31 décembre.", 150, 92),
 "fb_sam-26_2000_teaser-coulisses": teaser("no3", "Reel", "Cet automne, on a changé [trois choses]", "La première, à cause d’un bouton.", 151),
 "fb_dim-27_1600_noel-jeudi-minuit": offre("no3", "Jeudi 31, minuit : [la dernière minute]", "1 an de GuidPilot pour 99 €, payé une fois. Ensuite, l’offre n’est plus proposée.", 153, 100),
 "fb_dim-27_2000_teaser-4-jours": teaser("no1", "Reel", "Il reste 4 jours. [Trop tard pour commencer ?]", "Non. Et voici pourquoi.", 154),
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
