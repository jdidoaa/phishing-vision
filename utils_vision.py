import cv2
from skimage.metrics import structural_similarity


def charger_image(chemin, gris=False):
    """Charge une image. Renvoie un tableau RGB (H, W, 3),
    ou un tableau (H, W) si gris=True."""
    if gris:
        img = cv2.imread(chemin, cv2.IMREAD_GRAYSCALE)
    else:
        img = cv2.imread(chemin)
    if img is None:
        raise FileNotFoundError(f"Image introuvable : {chemin}")
    if not gris:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return img


def redimensionner(img, taille=(1280, 720)):
    """Met l'image à la taille (largeur, hauteur)."""
    h, w = img.shape[:2]
    if taille[0] < w or taille[1] < h:
        interp = cv2.INTER_AREA
    else:
        interp = cv2.INTER_LINEAR
    return cv2.resize(img, taille, interpolation=interp)


def recadrer(img, haut=0, bas=0, gauche=0, droite=0):
    """Retire des marges, en pixels, sur chaque bord."""
    h, w = img.shape[:2]
    return img[haut:h - bas, gauche:w - droite]


def normaliser(img, taille=(1280, 720)):
    """Retire la barre de défilement à droite, puis met à la taille."""
    largeur = img.shape[1]
    droite = largeur * 25 // 1920   # 25 pixels sur un écran de 1920
    img = recadrer(img, droite=droite)
    return redimensionner(img, taille)


def enregistrer_image(img_rgb, chemin, qualite_jpeg=None):
    """Enregistre une image RGB (imwrite attend du BGR)."""
    bgr = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)
    if qualite_jpeg is None:
        cv2.imwrite(str(chemin), bgr)
    else:
        cv2.imwrite(str(chemin), bgr, [cv2.IMWRITE_JPEG_QUALITY, qualite_jpeg])


def imitation_discrete(img, zone, decalage_teinte=8):
    """Décale légèrement la teinte de la zone (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = zone
    out = img.copy()
    hsv = cv2.cvtColor(out[y0:y1, x0:x1], cv2.COLOR_RGB2HSV)
    hsv[:, :, 0] = (hsv[:, :, 0].astype(int) + decalage_teinte) % 180
    out[y0:y1, x0:x1] = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    return out


def imitation_visible(img, zone, couleur=(220, 80, 40), texte="Entrer"):
    """Remplace la zone par un bloc d'une autre couleur avec un autre texte."""
    x0, y0, x1, y1 = zone
    out = img.copy()
    cv2.rectangle(out, (x0, y0), (x1, y1), couleur, -1)
    (tw, th), _ = cv2.getTextSize(texte, cv2.FONT_HERSHEY_SIMPLEX, 1.0, 2)
    cx = x0 + (x1 - x0 - tw) // 2
    cy = y0 + (y1 - y0 + th) // 2
    cv2.putText(out, texte, (cx, cy), cv2.FONT_HERSHEY_SIMPLEX, 1.0,
                (255, 255, 255), 2, cv2.LINE_AA)
    return out


def histogramme_hsv(img_rgb, bins_h=30, bins_s=32):
    """Compte les pixels colorés par (teinte, saturation). Somme = 1."""
    hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)
    h, s, v = cv2.split(hsv)
    masque = ((s > 40) & (v > 40)).astype("uint8") * 255
    hist = cv2.calcHist([hsv], [0, 1], masque, [bins_h, bins_s],
                        [0, 180, 0, 256])
    hist = cv2.GaussianBlur(hist, (5, 5), 0)
    total = hist.sum()
    if total > 0:
        hist = hist / total
    return hist.astype("float32")


def similarite_hsv(img_a, img_b):
    """Score entre 0 (très différentes) et 1 (mêmes couleurs)."""
    ha = histogramme_hsv(img_a)
    hb = histogramme_hsv(img_b)
    distance = cv2.compareHist(ha, hb, cv2.HISTCMP_BHATTACHARYYA)
    return 1 - distance


def similarite_ssim(img_a, img_b):
    """Score proche de 1 si la structure est identique (images en gris)."""
    ga = cv2.cvtColor(img_a, cv2.COLOR_RGB2GRAY)
    gb = cv2.cvtColor(img_b, cv2.COLOR_RGB2GRAY)
    return structural_similarity(ga, gb)


def similarite_orb(img_a, img_b):
    """Part des points clés de A retrouvés dans B (entre 0 et 1)."""
    ga = cv2.cvtColor(img_a, cv2.COLOR_RGB2GRAY)
    gb = cv2.cvtColor(img_b, cv2.COLOR_RGB2GRAY)

    orb = cv2.ORB_create(nfeatures=1000)
    points_a, desc_a = orb.detectAndCompute(ga, None)
    points_b, desc_b = orb.detectAndCompute(gb, None)
    if desc_a is None or desc_b is None:
        return 0.0

    # chaque point de A est associé au point de B qui lui ressemble le plus,
    # à condition que ce soit réciproque (crossCheck)
    comparateur = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    associations = comparateur.match(desc_a, desc_b)

    # on garde les associations très proches (distance faible)
    bonnes = 0
    for m in associations:
        if m.distance < 40:
            bonnes += 1
    return bonnes / len(points_a)

def part_coloree(img_rgb):
    """Part des pixels colorés (S > 40 et V > 40), entre 0 et 1."""
    hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)
    h, s, v = cv2.split(hsv)
    return ((s > 40) & (v > 40)).mean()


def similarite_blocs(img_a, img_b, nb_lignes=9, nb_colonnes=16):
    """Similarité HSV du bloc le plus différent (entre 0 et 1)."""
    h, w = img_a.shape[:2]
    pire = 1.0
    for i in range(nb_lignes):
        for j in range(nb_colonnes):
            y0, y1 = i * h // nb_lignes, (i + 1) * h // nb_lignes
            x0, x1 = j * w // nb_colonnes, (j + 1) * w // nb_colonnes
            bloc_a = img_a[y0:y1, x0:x1]
            bloc_b = img_b[y0:y1, x0:x1]
            pa = part_coloree(bloc_a)
            pb = part_coloree(bloc_b)
            if pa < 0.10 and pb < 0.10:
                score = 1.0
            elif pa < 0.03 or pb < 0.03:
                score = 0.0
            else:
                score = similarite_hsv(bloc_a, bloc_b)
            pire = min(pire, score)
    return pire