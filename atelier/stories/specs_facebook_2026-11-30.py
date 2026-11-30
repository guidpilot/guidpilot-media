"""Stories FACEBOOK (30/11 au 06/12/2026) — reprise des stories Instagram de la semaine (habillage Noël de
atelier/carrousels/gen_semaine_2026-11-30.py), adaptées à Facebook. Même habillage, même rendu, même contrôle de zone sûre.
- Reprises telles quelles (pas de « lien en bio », pas de mot-clé) : lun-30 12h30 (avent-demain), ven-04 16h (question).
- Calendrier de l'Avent J1 à J6 (12h30) : bandeau d'offre sans « lien en bio » → guidpilot.fr/offre-fondatrice.
- Offre de Noël (16h) : « Lien en bio · guidpilot.fr » → « guidpilot.fr/offre-fondatrice »
  (prix 99 € et date du 31 décembre autorisés pour l'offre de Noël — exception du 09/11/2026, comme sur Instagram).
- Teasers (20h) : Reels de lun-30, mar-01, mer-02, ven-04 aussi publiés sur la page → « Nouvelle vidéo sur notre page 👆 » ;
  carrousels de jeu-03 et sam-05 aussi publiés sur la page → « Nouvelle publication sur notre page 👆 ».
Usage : python3 atelier/stories/specs_facebook_2026-11-30.py facebook/stories   → fb_<nom>.jpg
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
 "fb_lun-30_1600_noel-j-31": offre("no2", "[31 jours] pour en profiter", "1 an de GuidPilot pour 99 €, payé une fois, aucun prélèvement automatique. Jusqu’au 31 décembre.", 31),
 "fb_lun-30_2000_teaser-retard-visio": teaser("no3", "Reel", "Visio à 14:00. Elle se connecte [à 14:20.]", "Vous faites quoi ? La règle à écrire avant.", 32),
 "fb_mar-01_1230_avent-j1": avent(1, "no1", "Jour 1 · thérapeutes", "Votre lien de réservation [dans votre signature d’e-mail]", "Chaque e-mail que vous envoyez devient une porte d’entrée vers vos créneaux."),
 "fb_mar-01_1600_noel-combien-de-seances": offre("no1", "99 €, c’est [combien de vos séances ?]", "Une ? Deux ? Faites le calcul : c’est le prix d’une année entière de GuidPilot.", 33),
 "fb_mar-01_2000_teaser-voeux": teaser("no2", "Reel", "Vos vœux à vos clientes : [3 lignes,] pas une de plus", "Avec le message prêt à copier.", 34),
 "fb_mer-02_1230_avent-j2": avent(2, "no2", "Jour 2 · guidance", "Une story à la une : [« Comment réserver »]", "Trois écrans : vos prestations, votre lien, ce qui se passe ensuite. Elle répond à votre place."),
 "fb_mer-02_1600_noel-sans-carte": offre("no3", "On ne vous demande [aucune carte] pour essayer", "14 jours pour tout paramétrer. Ensuite seulement, vous décidez : 1 an pour 99 €, jusqu’au 31 décembre.", 35),
 "fb_mer-02_2000_teaser-paye-une-fois": teaser("no1", "Reel", "99 €. Payés [une seule fois.]", "Et après ? Rien ne se prélève. On vous montre.", 36),
 "fb_jeu-03_1230_avent-j3": avent(3, "no1", "Jour 3 · thérapeutes", "Bloquez [aujourd’hui] vos jours de repos des fêtes", "Dans votre agenda, avant que les créneaux ne soient réservés. Se reposer se planifie aussi."),
 "fb_jeu-03_1600_noel-dans-un-an": offre("no2", "Et dans un an ? [C’est vous qui choisissez]", "Renouveler au tarif fondateur (149 € l’année), passer à 29 € par mois, ou arrêter. Rien n’est prélevé automatiquement.", 37, 100),
 "fb_jeu-03_2000_teaser-tarifs-janvier": teaser("no3", "post", "Vos tarifs changent en janvier ? [Dites-le en décembre]", "Le message prêt à copier.", 38),
 "fb_ven-04_1230_avent-j4": avent(4, "no2", "Jour 4 · guidance", "Après chaque guidance, [deux lignes de notes]", "La question posée, et ce que vous avez conseillé. Dans six mois, vous saurez où vous en étiez."),
 "fb_ven-04_2000_teaser-tirage-2027": teaser("no2", "Reel", "« Vous faites un tirage [pour 2027 ?] »", "La prestation à créer avant la mi-décembre.", 40),
 "fb_sam-05_1230_avent-j5": avent(5, "no1", "Jour 5 · thérapeutes", "Relisez votre confirmation [comme une cliente]", "L’adresse, l’heure, comment régler : tout y est ?"),
 "fb_sam-05_1600_noel-cadeau-utile": offre("no3", "Un cadeau qui ne finit pas [au fond d’un placard]", "12 mois de réservations, de paiements et de factures qui se font sans vous. 99 €, payé une fois.", 41, 100),
 "fb_sam-05_2000_teaser-reiki": teaser("no2", "post", "Praticienne Reiki : [5 messages] que vos clientes ne vous envoient plus", "Et ce qu’elles trouvent seules, à la place.", 42),
 "fb_dim-06_1230_avent-j6": avent(6, "no2", "Jour 6 · guidance", "Demandez un avis à votre cliente [la plus enthousiaste]", "Une seule, aujourd’hui, avec son prénom."),
 "fb_dim-06_1600_noel-10-minutes": offre("no1", "Ce soir, [10 minutes] : créez votre compte", "1. Votre compte, sans carte bancaire. 2. Vos prestations. 3. Votre lien de réservation. L’offre à 99 € court jusqu’au 31 décembre.", 43, 100),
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
