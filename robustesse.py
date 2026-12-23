import cv2
import matplotlib.pyplot as plt
from utils_vision import charger_image, normaliser
from utils_vision import (similarite_hsv, similarite_ssim,
                          similarite_orb, similarite_blocs)

SEUIL = 0.665
SITES = ["linkedin", "google", "microsoft", "facebook",
         "instagram", "paypal", "cih", "cnss"]
TAILLES = [(960, 540), (1366, 768), (1600, 900), (2560, 1440)]
TYPES = ["legitime", "discrete", "visible"]


def score_final(a, b):
    """Même score que dans decision.py."""
    return (0.1 * similarite_hsv(a, b) + 0.1 * similarite_ssim(a, b)
            + 0.1 * similarite_orb(a, b) + 0.7 * similarite_blocs(a, b))


resultats = {t: [] for t in TYPES}

for taille in TAILLES:
    suspectes = {t: 0 for t in TYPES}
    for site in SITES:
        dossier = "data/pages/" + site + "/"
        reference = charger_image(dossier + "reference.png")
        images = {
            "legitime": reference,
            "discrete": charger_image(dossier + "imit_discrete.png"),
            "visible": charger_image(dossier + "imit_visible.png"),
        }
        a = normaliser(reference)
        for t in TYPES:
            # on simule un autre écran : on change la taille de l'image
            autre = cv2.resize(images[t], taille, interpolation=cv2.INTER_AREA)
            if score_final(a, normaliser(autre)) < SEUIL:
                suspectes[t] += 1
    for t in TYPES:
        resultats[t].append(suspectes[t])
    print(taille, "| fausses alertes :", suspectes["legitime"], "/ 8",
          "| discrètes détectées :", suspectes["discrete"], "/ 8",
          "| visibles détectées :", suspectes["visible"], "/ 8")

largeurs = [t[0] for t in TAILLES]
plt.figure(figsize=(8, 5))
plt.plot(largeurs, resultats["legitime"], "o-", label="fausses alertes")
plt.plot(largeurs, resultats["discrete"], "o-", label="discrètes détectées")
plt.plot(largeurs, resultats["visible"], "o-", label="visibles détectées")
plt.xlabel("Largeur de l'écran simulé (pixels)")
plt.ylabel("Nombre de pages sur 8")
plt.title("Robustesse à la taille d'écran")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig("data/robustesse.png", dpi=120)
print("Graphique enregistré : data/robustesse.png")