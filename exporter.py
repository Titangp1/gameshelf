import os
import shutil
from app import monSite

# GitHub Pages ne fait pas tourner Python : on enregistre la réponse de chaque route /api
# dans un fichier JSON du dossier docs/, avec la page et le dossier static.

if os.path.exists("docs"):
    shutil.rmtree("docs")

shutil.copytree("static", "docs/static")
shutil.copy("templates/index.html", "docs/index.html")

client = monSite.test_client()

for regle in monSite.url_map.iter_rules():
    route = regle.rule
    if route.startswith("/api/"):
        fichier = "docs" + route + ".json"
        os.makedirs(os.path.dirname(fichier), exist_ok=True)
        with open(fichier, "wb") as f:
            f.write(client.get(route).data)
        print("exporté :", fichier)
