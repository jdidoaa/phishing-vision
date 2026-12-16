import csv
import os

sites = ["linkedin", "google", "microsoft", "facebook",
         "instagram", "paypal", "cih", "cnss"]

lignes = []

for i in range(len(sites)):
    site = sites[i]
    dossier = "data/pages/" + site + "/"
    ref = dossier + "reference.png"

    # la recapture légitime est en .png ou en .jpg selon le site
    legit = dossier + "legitime.png"
    if not os.path.exists(legit):
        legit = dossier + "legitime.jpg"

    lignes.append([ref, legit, "legitime", "legitime"])
    lignes.append([ref, dossier + "imit_discrete.png", "suspect", "discrete"])
    lignes.append([ref, dossier + "imit_visible.png", "suspect", "visible"])

    # paire sans rapport : la référence du site suivant dans la liste
    autre = sites[(i + 1) % len(sites)]
    lignes.append([ref, "data/pages/" + autre + "/reference.png",
                   "suspect", "sans_rapport"])

# on vérifie que tous les fichiers existent
for ligne in lignes:
    for chemin in (ligne[0], ligne[1]):
        if not os.path.exists(chemin):
            print("MANQUANT :", chemin)

with open("data/paires.csv", "w", newline="", encoding="utf-8") as f:
    ecrivain = csv.writer(f)
    ecrivain.writerow(["image_a", "image_b", "etiquette", "type"])
    ecrivain.writerows(lignes)

print(len(lignes), "paires écrites dans data/paires.csv")
