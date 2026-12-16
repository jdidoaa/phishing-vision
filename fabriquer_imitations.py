from utils_vision import charger_image, enregistrer_image
from utils_vision import imitation_discrete, imitation_visible

# Pour chaque site : la zone de l'élément modifié (x0, y0, x1, y1)
# et le décalage de teinte de l'imitation discrète.
# ATTENTION : ces zones ont été relevées sur des captures 1920 x 1080.
# Si une page a changé, vérifier avec controle.py et corriger la zone.
SITES = {
    "linkedin":  ((103, 521, 703, 581), 8),
    "google":    ((1747, 42, 1890, 103), 4),
    "microsoft": ((1039, 754, 1296, 806), 5),
    "facebook":  ((1026, 538, 1818, 607), 6),
    "instagram": ((1026, 458, 1818, 523), 10),
    "paypal":    ((1541, 28, 1673, 99), 10),
    "cih":       ((378, 794, 608, 976), 4),
    "cnss":      ((614, 118, 784, 191), 5),
}
for site in SITES:
    zone = SITES[site][0]
    decalage = SITES[site][1]

    ref = charger_image("data/pages/" + site + "/reference.png")
    discrete = imitation_discrete(ref, zone, decalage)
    visible = imitation_visible(ref, zone)

    enregistrer_image(discrete, "data/pages/" + site + "/imit_discrete.png")
    enregistrer_image(visible, "data/pages/" + site + "/imit_visible.png")
    print(site, "ok")
