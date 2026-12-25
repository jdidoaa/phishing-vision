import csv
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score

# Poids de chaque mesure dans le score final (la somme vaut 1)
POIDS = {"hsv": 0.1, "ssim": 0.1, "orb": 0.1, "blocs": 0.7}
SEUIL = 0.671   # sous ce score, la page est déclarée suspecte

with open("data/scores.csv", encoding="utf-8") as f:
    lignes = list(csv.DictReader(f))


def score_final(ligne):
    total = 0
    for mesure in POIDS:
        total += POIDS[mesure] * float(ligne[mesure])
    return total


def preparer(donnees):
    y = []
    suspicion = []
    for ligne in donnees:
        y.append(0 if ligne["type"] == "legitime" else 1)
        suspicion.append(1 - score_final(ligne))
    return y, suspicion


# 1. Résultats avec le seuil choisi
types = ["legitime", "discrete", "visible", "sans_rapport"]
for t in types:
    total = 0
    suspectes = 0
    for ligne in lignes:
        if ligne["type"] == t:
            total += 1
            if score_final(ligne) < SEUIL:
                suspectes += 1
    print(t.ljust(13), ":", suspectes, "/", total, "déclarées suspectes")

y, suspicion = preparer(lignes)
print("AUC du score final =", round(roc_auc_score(y, suspicion), 3))

# 2. Vérification : on choisit le seuil sans le site testé
detectees = 0
fausses = 0
for site in sorted(set(l["site"] for l in lignes)):
    apprentissage = [l for l in lignes if l["site"] != site]
    test = [l for l in lignes if l["site"] == site]

    y, suspicion = preparer(apprentissage)
    fpr, tpr, seuils = roc_curve(y, suspicion)
    meilleur = 0
    for i in range(len(tpr)):
        if tpr[i] - fpr[i] > tpr[meilleur] - fpr[meilleur]:
            meilleur = i

    for ligne in test:
        if 1 - score_final(ligne) >= seuils[meilleur]:
            if ligne["type"] == "legitime":
                fausses += 1
            else:
                detectees += 1
print("Site mis de côté : détection =", detectees, "/ 24, fausses alertes =", fausses, "/ 8")

# 3. Graphique
plt.figure(figsize=(8, 5))
for i in range(len(types)):
    scores = [score_final(l) for l in lignes if l["type"] == types[i]]
    plt.scatter([i] * len(scores), scores, s=60)
plt.axhline(SEUIL, color="red", linestyle="--", label="seuil = " + str(SEUIL))
plt.xticks(range(len(types)), types)
plt.ylabel("Score final (1 = identiques)")
plt.title("Score fusionné et seuil de décision")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig("data/decision.png", dpi=120)
print("Graphique enregistré : data/decision.png")