"""RÃ©glages du projet LogiAI : tout ce qui peut changer est ici."""

import os
from pathlib import Path

ROOT = Path(os.environ.get("LOGIAI_HOME", str(Path.cwd())))

try:
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")  # lit le fichier .env (jamais versionnÃ©)
except ImportError:
    pass  # sans python-dotenv, on lit seulement les variables d'environnement

DATA_PATH = ROOT / "data" / "livraisons.csv"
MODEL_PATH = ROOT / "models" / "model.joblib"
INFO_PATH = ROOT / "models" / "model_info.json"

TARGET = "retard"  # 1 = livraison en retard, 0 = Ã  l'heure
NUM_FEATURES = [
    "distance_km",
    "poids_kg",
    "heure_depart",
    "pluie_mm",
    "trafic_index",
    "nb_arrets",
]
CAT_FEATURES = ["type_vehicule"]
FEATURES = NUM_FEATURES + CAT_FEATURES

ALERT_THRESHOLD = 0.4  # au-dessus : on prÃ©vient le dispatcher
SEED = 42

# SÃ©curitÃ© : les clÃ©s viennent de l'environnement, jamais du code
API_KEY = os.getenv("LOGIAI_API_KEY")  # clÃ© d'un utilisateur ordinaire
ADMIN_KEY = os.getenv("LOGIAI_ADMIN_KEY")  # clÃ© d'un administrateur

# Pages web autorisÃ©es Ã  appeler l'API depuis un navigateur (CORS)
ALLOWED_ORIGINS = ["http://localhost:5500", "http://127.0.0.1:5500"]
