import matplotlib.pyplot as plt
from utils_vision import charger_image

sites = ["linkedin", "google", "microsoft", "facebook",
         "instagram", "paypal", "cih", "cnss"]

for site in sites:
    img = charger_image("data/pages/" + site + "/reference.png")

    plt.figure(figsize=(14, 8))
    plt.imshow(img)
    plt.xticks(range(0, 1921, 100))
    plt.yticks(range(0, 1081, 100))
    plt.grid(True, color="red", alpha=0.4)
    plt.title(site)

    plt.savefig("data/grille_" + site + ".png", dpi=100, bbox_inches="tight")
    plt.close()
    print(site, "ok")
