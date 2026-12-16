from pathlib import Path
from utils_vision import charger_image

for chemin in sorted(Path("data/pages").glob("*/reference.png")):
    img = charger_image(str(chemin))
    print(chemin.parent.name, img.shape)