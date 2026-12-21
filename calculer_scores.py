import csv
from utils_vision import charger_image, normaliser
from utils_vision import similarite_hsv, similarite_ssim, similarite_orb
from utils_vision import similarite_blocs

lignes = []

with open("data/paires.csv", encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        a = normaliser(charger_image(ligne["image_a"]))
        b = normaliser(charger_image(ligne["image_b"]))
        site = ligne["image_a"].split("/")[2]

        hsv = similarite_hsv(a, b)
        ssim = similarite_ssim(a, b)
        orb = similarite_orb(a, b)
        blocs = similarite_blocs(a, b)

        lignes.append([site, ligne["type"], ligne["etiquette"],
                       round(hsv, 4), round(ssim, 4),
                       round(orb, 4), round(blocs, 4)])
        print(site.ljust(10), ligne["type"].ljust(13),
              round(hsv, 3), round(ssim, 3),
              round(orb, 3), round(blocs, 3))

with open("data/scores.csv", "w", newline="", encoding="utf-8") as f:
    ecrivain = csv.writer(f)
    ecrivain.writerow(["site", "type", "etiquette",
                       "hsv", "ssim", "orb", "blocs"])
    ecrivain.writerows(lignes)

print("scores.csv écrit")