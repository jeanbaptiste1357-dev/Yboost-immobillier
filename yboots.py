import requests
import json
from datetime import datetime
# 1. Définir l'URL de base et les paramètres
BASE_URL = "https://api.cquest.org/dvf"
CODE_COMMUNE = 94068 # Paris
DATE_MIN = "2013-01-01"
DATE_MAX = "2020-01-01"
# 2. Construire l'URL avec les paramètres
params = {"code_commune": CODE_COMMUNE, "limit": 50}
# 3. Effectuer la requête
response = requests.get(BASE_URL, params=params, timeout=10)
response.raise_for_status() # Lever une exception si erreur
# 4. Parser le JSON
data = response.json()
# 5. Sauvegarder dans data/raw/
filename = f"dvf_{CODE_COMMUNE}_{datetime.now().strftime('%Y-%m-%d')}.json"
with open(filename, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"{len(data)} transactions sauvegardées dans {filename}")
