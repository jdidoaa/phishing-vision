# Détection de pages de phishing par comparaison visuelle

Mini-projet du module Vision par Ordinateur, Master ISERT, FST de Mohammedia (Sujet 9, Doaa JDI).

Le programme compare la capture d'une page à tester à celle de la page officielle, calcule un score de similarité entre 0 et 1, et déclare la page **légitime** ou **suspecte**.

## Installation (Windows, Python 3.12)

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

## Exécution

Lancer les commandes depuis la racine du projet, dans cet ordre :

| Commande | Rôle |
|---|---|
| `python generer_legitimes.py` | crée les 8 recaptures légitimes simulées |
| `python fabriquer_imitations.py` | crée les imitations discrètes et visibles |
| `python construire_paires.py` | écrit `data/paires.csv` (32 paires) |
| `python calculer_scores.py` | calcule les scores, dans `data/scores.csv` |
| `python courbe_roc.py` | courbes ROC et AUC (`data/roc.png`) |
| `python decision.py` | score fusionné et seuil (`data/decision.png`) |
| `python montrer_differences.py` | encadre les zones qui diffèrent (`data/diff_*.png`) |
| `python robustesse.py` | extension : taille d'écran (`data/robustesse.png`) |

Les fonctions communes sont dans `utils_vision.py`.

## Données

- 8 pages publiques : LinkedIn, Google, Microsoft, Facebook, Instagram, PayPal, CIH, CNSS.
- Références capturées à la main en 1920 x 1080 (plein écran, zoom 100 %), le 16/12/2026.
- 32 paires : 8 légitimes, 8 imitations discrètes, 8 imitations visibles, 8 sans rapport.
- Les zones modifiées de `fabriquer_imitations.py` correspondent à ces captures. Si on les refait, il faut vérifier les zones.

Les imitations sont des images fabriquées localement. Aucune page de phishing n'est mise en ligne.

## Méthode

Images normalisées (barre de défilement retirée à droite, puis 1280 x 720), puis quatre mesures : histogramme HSV, SSIM, points clés ORB et comparaison HSV par blocs de 80 x 80 pixels.

Score final = 0,7 x blocs + 0,1 x HSV + 0,1 x SSIM + 0,1 x ORB. La page est suspecte si le score est inférieur à 0,671.

## Résultats

| Paires | Déclarées suspectes |
|---|---|
| Légitimes | 0 / 8 (fausses alertes) |
| Imitations discrètes | 3 / 8 |
| Imitations visibles | 8 / 8 |
| Sans rapport | 8 / 8 |

AUC du score final : 0,81.

## Limites

- Les imitations discrètes (simple changement de teinte) sont mal détectées.
- Les poids, la grille et le seuil ont été choisis sur ce même petit jeu de données.
- Les recaptures légitimes et les changements de taille d'écran sont simulés.
- À 960 x 540, on observe 3 fausses alertes sur 8.
