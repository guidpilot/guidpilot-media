"""Stories FACEBOOK (28/12/2026 au 03/01/2027) — reprise des stories Instagram de la semaine (atelier/carrousels/gen_semaine_2026-12-28.py),
adaptées à Facebook. Même rendu, même contrôle de zone sûre.
- Offre de Noël (16h, 28 → 31/12) : « Lien en bio » → « guidpilot.fr/offre-fondatrice » (99 € et 31 décembre autorisés, exception du 09/11/2026).
- Mot-clé THÉRAPEUTE (mar-29, sam-02 12h30) → « 14 jours gratuits, sans carte bancaire · guidpilot.fr ».
- Teasers (20h) : Reels de lun-28, mer-30 et ven-01 aussi publiés sur la page → « Nouvelle vidéo sur notre page 👆 ».
  Carrousels de jeu-31 et sam-02 : Instagram uniquement → remplacés par un conseil express sur le même thème.
- Repris tels quels (image Instagram) : lun-28 et dim-03 12h30 (questions), mar-29 20h et jeu-31 12h30 (conseils express),
  mer-30 12h30 (fonction avis), ven-01 12h30 (bonne année).
Usage : python3 atelier/stories/specs_facebook_2026-12-28.py facebook/stories   → fb_<nom>.jpg
"""
import importlib.util, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
A = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("w", A / "carrousels" / "gen_semaine_2026-12-28.py")
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
g = w.b
st, st2, mk = g.st, w.st2, g.mk

def offre(cls, title, sub, seed, size=112):
    return st(cls, f'<div class="nk">Offre de Noël 🎁</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="cta">guidpilot.fr/offre-fondatrice</div>', seed)
def teaser(cls, title, sub, seed=None):
    inner = f'<div class="nk">Nouvelle vidéo</div><h1 style="font-size:104px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">Nouvelle vidéo sur notre page 👆</div>'
    return st(cls, inner, seed) if seed is not None else st2(cls, inner)
def motcle(cls, kicker, title, sub, seed=None, size=104):
    inner = f'<div class="nk">{kicker}</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p><div class="rep">14 jours gratuits, sans carte bancaire · guidpilot.fr</div>'
    return st(cls, inner, seed) if seed is not None else st2(cls, inner)
def express(cls, title, sub, seed=None, size=104):
    inner = f'<div class="nk">Conseil express</div><h1 style="font-size:{size}px">{mk(title)}</h1><p>{mk(sub)}</p>'
    return st(cls, inner, seed) if seed is not None else st2(cls, inner)

STO = {
 "fb_lun-28_1600_noel-ce-que-vous-aurez": offre("no1", "Ce que vous aurez [le 1er janvier]", "Une page de réservation, le paiement en ligne, des factures numérotées. 1 an pour 99 €, payé une fois, jusqu’au 31 décembre.", 162, 108),
 "fb_lun-28_2000_teaser-retirer-les-cartes": teaser("no3", "Elle veut qu’on [retire les cartes]", "L’erreur, et les 3 temps pour répondre.", 163),
 "fb_mar-29_1230_motcle-therapeute": motcle("no3", "Réflexologie, hypnose…", "Moins d’onglets ouverts [en 2027 ?]", "Rendez-vous, règlements, factures et comptes rendus au même endroit.", 164, 100),
 "fb_mar-29_1600_noel-une-question": offre("no2", "Une question [à vous poser]", "En 2027, combien d’outils pour gérer vos séances ? 1 an de GuidPilot pour 99 €, payé une fois, jusqu’au 31 décembre.", 165, 108),
 "fb_mer-30_1600_noel-demain-soir": offre("no3", "[Demain soir,] c’est fini", "1 an de GuidPilot pour 99 €, payé une fois. Le 1er janvier, l’offre n’est plus proposée.", 168, 120),
 "fb_mer-30_2000_teaser-energeticienne": teaser("no1", "Énergéticienne : votre séance à distance, [côté cliente]", "Le parcours en 4 étapes.", 169),
 "fb_jeu-31_1600_noel-dernier-jour": offre("no1", "[Dernier jour.] Jusqu’à minuit.", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Demain, l’offre n’existe plus.", 171, 120),
 "fb_jeu-31_2000_conseil-agenda-plein": express("no2", "Agenda plein ? [Proposez une date ferme]", "Dès votre première réponse. Et jamais « je vais essayer de vous caser ».", 172, 100),
 "fb_ven-01_2000_teaser-2026-mon-annee": teaser("no1", "« Vous m’aviez dit que 2026 [serait mon année.] »", "La réponse, sans vous justifier."),
 "fb_sam-02_1230_motcle-therapeute": motcle("no2", "Sophrologue, Reiki…", "Vous reprenez [cette semaine ?]", "Réservation, paiement, factures, comptes rendus au même endroit.", None, 112),
 "fb_sam-02_2000_conseil-une-prestation-par-approche": express("no3", "Plusieurs approches ? [Une prestation par approche]", "Descriptif, durée, tarif : votre cliente choisit seule, avant de réserver.", None, 96),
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
