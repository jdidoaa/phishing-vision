import cv2
from utils_vision import (charger_image, normaliser, enregistrer_image,
                          part_coloree, similarite_hsv)


def score_bloc(bloc_a, bloc_b):
    """Même règle que dans similarite_blocs."""
    pa = part_coloree(bloc_a)
    pb = part_coloree(bloc_b)
    if pa < 0.10 and pb < 0.10:
        return 1.0
    if pa < 0.03 or pb < 0.03:
        return 0.0
    return similarite_hsv(bloc_a, bloc_b)


def montrer(site, variante):
    dossier = "data/pages/" + site + "/"
    a = normaliser(charger_image(dossier + "reference.png"))
    b = normaliser(charger_image(dossier + variante + ".png"))
    resultat = b.copy()

    for y in range(0, 720, 80):
        for x in range(0, 1280, 80):
            score = score_bloc(a[y:y+80, x:x+80], b[y:y+80, x:x+80])
            if score < 0.5:
                cv2.rectangle(resultat, (x, y), (x+80, y+80), (255, 0, 0), 3)

    nom = "data/diff_" + site + "_" + variante + ".png"
    enregistrer_image(resultat, nom)
    print(nom, "créé")


for site in ["linkedin", "facebook", "cih"]:
    montrer(site, "imit_visible")
    montrer(site, "imit_discrete")