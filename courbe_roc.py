import csv
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score

# 1. On lit les scores calculés
lignes = []
with open("data/scores.csv", encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        lignes.append(ligne)


def preparer(mesure, types_suspects):
    """Renvoie les étiquettes (0 = légitime, 1 = suspect) et la suspicion."""
    y = []
    suspicion = []
    for ligne in lignes:
        if ligne["type"] == "legitime":
            y.append(0)
        elif ligne["type"] in types_suspects:
            y.append(1)
        else:
            continue   # ce type n'est pas dans ce scénario

        if mesure == "fusion":
            sim = (float(ligne["hsv"]) + float(ligne["ssim"])
                   + float(ligne["orb"])) / 3
        else:
            sim = float(ligne[mesure])
        suspicion.append(1 - sim)   # moins la page ressemble, plus elle est suspecte
    return y, suspicion


scenarios = [
    ("Pages sans rapport", ["sans_rapport"]),
    ("Imitations visibles", ["visible"]),
    ("Imitations discrètes", ["discrete"]),
    ("Toutes les paires suspectes", ["discrete", "visible", "sans_rapport"]),
]
mesures = ["hsv", "ssim", "orb", "blocs", "fusion"]

plt.figure(figsize=(21, 5))
for k in range(len(scenarios)):
    titre = scenarios[k][0]
    types = scenarios[k][1]

    plt.subplot(1, 4, k + 1)
    for mesure in mesures:
        y, suspicion = preparer(mesure, types)
        fpr, tpr, seuils = roc_curve(y, suspicion)
        auc = roc_auc_score(y, suspicion)

        # fausses alertes quand on détecte 90 % des paires suspectes
        fpr_90 = 1.0
        for i in range(len(tpr)):
            if tpr[i] >= 0.9:
                fpr_90 = fpr[i]
                break

        plt.plot(fpr, tpr, label=mesure + " (AUC = " + str(round(auc, 2)) + ")")
        print(titre, "|", mesure, "| AUC =", round(auc, 3),
              "| fausses alertes à 90 % de détection =", round(fpr_90, 2))

    plt.plot([0, 1], [0, 1], "k--", alpha=0.4)
    plt.xlabel("Taux de fausses alertes")
    plt.ylabel("Taux de détection")
    plt.title(titre)
    plt.legend()
    plt.grid(True, alpha=0.3)

plt.savefig("data/roc.png", dpi=120)
print("Graphique enregistré : data/roc.png")