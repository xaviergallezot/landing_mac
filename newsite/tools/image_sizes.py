"""Régénère tools/image_sizes.json (largeur, hauteur de chaque image de assets/img/).
À relancer après tout ajout ou remplacement d'image :  python3 tools/image_sizes.py
build.py lit ce fichier pour renseigner width/height des <img> (évite les décalages de mise en page)."""
import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "assets", "img")
sizes = {}
for f in sorted(os.listdir(IMG)):
    if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif")):
        with Image.open(os.path.join(IMG, f)) as im:
            sizes[f] = list(im.size)
json.dump(sizes, open(os.path.join(HERE, "image_sizes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(sizes), "images")
