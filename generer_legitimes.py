import cv2
from pathlib import Path
from utils_vision import charger_image, enregistrer_image

# Les 8 références, dans l'ordre alphabétique
references = sorted(Path("data/pages").glob("*/reference.png"))

for i in range(len(references)):
    ref = references[i]
    img = charger_image(str(ref))
    dossier = ref.parent
    k = i % 4   # on alterne 4 variantes

    if k == 0:    # fichier JPEG, qualité 70
        enregistrer_image(img, dossier / "legitime.jpg", qualite_jpeg=70)
    elif k == 1:  # écran plus petit : 1366 x 768
        petit = cv2.resize(img, (1366, 768), interpolation=cv2.INTER_AREA)
        enregistrer_image(petit, dossier / "legitime.png")
    elif k == 2:  # écran plus sombre : -15 % de luminosité
        sombre = cv2.convertScaleAbs(img, alpha=0.85)
        enregistrer_image(sombre, dossier / "legitime.png")
    else:         # fichier JPEG, qualité 50
        enregistrer_image(img, dossier / "legitime.jpg", qualite_jpeg=50)

    print(dossier.name, "-> variante", k)
