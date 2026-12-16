import csv
import matplotlib.pyplot as plt
from utils_vision import charger_image, normaliser, similarite_hsv

resultats = []

with open("data/paires.csv", encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        a = normaliser(charger_image(ligne["image_a"]))
        b = normaliser(charger_image(ligne["image_b"]))
        score = similarite_hsv(a, b)
        site = ligne["image_a"].split("/")[2]
        resultats.append((ligne["type"], site, score))

# 1. On affiche les paires (sans les paires sans rapport)
for type_paire, site, score in resultats:
    if type_paire != "sans_rapport":
        print(type_paire.ljust(10), site.ljust(10), round(score, 3))

# 2. Graphique : un point par paire, une colonne par type
types = ["legitime", "discrete", "visible", "sans_rapport"]
plt.figure(figsize=(8, 5))
for i in range(len(types)):
    scores = []
    for r in resultats:
        if r[0] == types[i]:
            scores.append(r[2])
    plt.scatter([i] * len(scores), scores, s=60)
plt.xticks(range(len(types)), types)
plt.ylabel("Similarité HSV (1 = mêmes couleurs)")
plt.title("Scores HSV selon le type de paire")
plt.grid(True, alpha=0.3)
plt.savefig("data/resultats_hsv.png", dpi=120)
print("Graphique enregistré : data/resultats_hsv.png")
