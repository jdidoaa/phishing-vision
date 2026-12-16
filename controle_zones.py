import cv2
import numpy as np
from utils_vision import charger_image

sites = ["linkedin", "google", "microsoft", "facebook",
         "instagram", "paypal", "cih", "cnss"]

tuiles = []
for site in sites:
    ref = charger_image("data/pages/" + site + "/reference.png")
    vis = charger_image("data/pages/" + site + "/imit_visible.png")

    # les pixels qui ont changé = le bloc orange
    difference = np.abs(ref.astype(int) - vis.astype(int)).sum(axis=2)
    ys, xs = np.where(difference > 0)
    cx = (xs.min() + xs.max()) // 2
    cy = (ys.min() + ys.max()) // 2

    # fenêtre de 850 x 260 pixels centrée sur le bloc
    h, w = vis.shape[:2]
    gauche = min(max(cx - 425, 0), w - 850)
    haut = min(max(cy - 130, 0), h - 260)
    tuile = vis[haut:haut + 260, gauche:gauche + 850].copy()
    cv2.putText(tuile, site, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                (255, 0, 0), 2, cv2.LINE_AA)
    tuiles.append(tuile)

lignes = []
for i in range(0, 8, 2):
    lignes.append(np.hstack([tuiles[i], tuiles[i + 1]]))
mosaique = np.vstack(lignes)

cv2.imwrite("data/controle_zones.png", cv2.cvtColor(mosaique, cv2.COLOR_RGB2BGR))
print("controle_zones.png créé")