"""Relance partenaires du 15/12/2026 — carrousel 6 slides 1080x1350.
Cible : utilisateurs actuels de GuidPilot (recommander l'outil qu'ils utilisent déjà).
Règles : aucun tarif ni montant, jamais le mot interdit, vouvoiement, aucune personne, aucun superlatif, mot-clé PARTENAIRE.
Format carrousel retenu car la voix ElevenLabs était indisponible le 12/12 (paiement de l'abonnement en échec).
Usage : python3 carrousels/gen_partenaires_2026-12-15.py → build/carrousels/partenaires-utilisateurs-*.png"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import importlib
s19 = importlib.import_module("gen_semaine_2026-10-19")
import gen_carrousels as g

K = s19.K
g.CSS += """
.endlist .li{color:#fff;font-size:42px;align-items:flex-start}
.endlist .li i{background:#E9C46A;color:#0F172A;margin-top:-4px}
.kw{color:#E9C46A}
.site2{margin-top:40px;font-weight:700;font-size:38px;color:#93C5FD}
"""

def final(n, total):
    lis = "".join(f'<div class="li"><i>✓</i><span>{x}</span></div>' for x in (
        'Commentez <span class="kw">PARTENAIRE</span> et recevez le lien pour candidater',
        "Candidature sur guidpilot.fr",
        "Chaque candidature est étudiée personnellement"))
    return (f'<div class="s navy"><div class="page">{n}/{total}</div><img class="biglogo" src="data:image/png;base64,{g.LOGO_W}">'
            f'<h2 style="color:#fff">Recommandez l\'outil que vous utilisez</h2><div class="list endlist">{lis}</div>'
            f'<div class="site2">guidpilot.fr</div></div>')

T = 6
g.C = {
 "partenaires-utilisateurs": [
  s19.cover_v2("Vous utilisez déjà [GuidPilot] ?", "Votre expérience peut servir à d'autres praticiens"),
  s19.second_hook(2, T, "Une question qu'on vous pose ?",
                  "Vous faites comment pour vos rendez-vous et vos factures ?",
                  "Autour de vous, des praticiens et des thérapeutes cherchent encore la réponse."),
  s19.shot(3, T, "Votre quotidien", "Vous connaissez l'outil [de l'intérieur]",
           "Rendez-vous, clients, guidances : vous savez ce qui vous simplifie les journées.",
           K / "dash_np.png", 1270, (840, 580, 1240, 1000), maxh=640),
  s19.check(4, T, "Vous pouvez en parler [concrètement]",
            "Réservation et paiement en ligne, rappels par e-mail, espace client, guidances écrites et vocales : vous l'avez vu fonctionner avec vos propres clients."),
  s19.prob(5, T, "Le programme partenaire", "Recommandez ce que [vous utilisez]",
           "Vous présentez GuidPilot aux tarologues, voyantes, médiums, praticiennes Reiki, sophrologues ou hypnothérapeutes autour de vous, quand il correspond à leur métier."),
  final(6, T),
 ],
}

if __name__ == "__main__":
    g.main()
