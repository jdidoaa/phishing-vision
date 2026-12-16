import cv2
import numpy as np
from utils_vision import charger_image

sites = ["linkedin", "google", "microsoft", "facebook",
         "instagram", "paypal", "cih", "cnss"]

petites = []
for site in sites:
    img = charger_image("data/pages/" + site + "/imit_visible.png")
    petite = cv2.resize(img, (480, 270), interpolation=cv2.INTER_AREA)
    petites.append(petite)

ligne1 = np.hstack(petites[0:4])   # 4 images côte à côte
ligne2 = np.hstack(petites[4:8])
mosaique = np.vstack([ligne1, ligne2])   # les deux lignes l'une sur l'autre

cv2.imwrite("data/controle.png", cv2.cvtColor(mosaique, cv2.COLOR_RGB2BGR))
print("controle.png créé")
