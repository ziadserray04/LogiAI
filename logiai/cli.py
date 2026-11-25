"""Interface en ligne de commande de LogiAI."""

import argparse
import json
import sys
from pathlib import Path

from logiai.config import ALERT_THRESHOLD
from logiai.predict import Predictor


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Prédire le risque de retard d'une livraison."
    )
    parser.add_argument("fichier", help="Chemin vers le fichier JSON")
    args = parser.parse_args(argv)

    chemin = Path(args.fichier)

    if not chemin.is_file():
        print(f"Fichier introuvable : {chemin}", file=sys.stderr)
        return 1

    try:
        livraison = json.loads(chemin.read_text(encoding="utf-8-sig"))
        resultat = Predictor().predict(livraison)
    except (ValueError, KeyError, OSError) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 1

    probabilite = resultat["probabilite_retard"]
    seuil = resultat.get("seuil", ALERT_THRESHOLD)
    statut = "ALERTE" if resultat["alerte"] else "NORMAL"

    print(
        f"Probabilité de retard : {round(probabilite * 100)} % "
        f"({statut})"
    )
    print(f"Seuil d'alerte : {round(seuil * 100)} %")

    return 0


if __name__ == "__main__":
    sys.exit(main())