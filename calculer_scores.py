import csv
from utils_vision import charger_image, normaliser
from utils_vision import similarite_hsv, similarite_ssim

lignes = []

with open("data/paires.csv", encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        a = normaliser(charger_image(ligne["image_a"]))
        b = normaliser(charger_image(ligne["image_b"]))
        site = ligne["image_a"].split("/")[2]

        hsv = similarite_hsv(a, b)
        ssim = similarite_ssim(a, b)

        lignes.append([site, ligne["type"], ligne["etiquette"],
                       round(hsv, 4), round(ssim, 4)])
        print(site.ljust(10), ligne["type"].ljust(13),
              round(hsv, 3), round(ssim, 3))

with open("data/scores.csv", "w", newline="", encoding="utf-8") as f:
    ecrivain = csv.writer(f)
    ecrivain.writerow(["site", "type", "etiquette", "hsv", "ssim"])
    ecrivain.writerows(lignes)

print("scores.csv écrit")
