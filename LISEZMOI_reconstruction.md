# Reconstruction du projet (phishing-vision)

1. Installer Python 3.12, VS Code (extensions Python et Jupyter), Git.
2. Copier ce dossier `phishing-vision` dans C:\Users\<toi>\ puis l'ouvrir dans VS Code (Open Folder, puis "Trust").
3. Terminal VS Code :
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   git init
4. Refaire les 8 captures de référence : navigateur plein écran (F11), zoom 100 %, PNG,
   dans data/pages/<site>/reference.png (même nom pour les 8, le dossier dit le site).
   L'écran doit être en 1920 x 1080, sinon les zones de fabriquer_imitations.py sont décalées.
5. Dans l'ordre :
   python generer_legitimes.py
   python fabriquer_imitations.py
   python controle.py              (vérifier data/controle.png : le bloc orange couvre bien l'élément)
   python construire_paires.py     (doit écrire 32 paires, aucune ligne MANQUANT)
   python calculer_scores.py       (scores HSV et SSIM -> data/scores.csv)
   python detail_hsv.py            (graphique data/resultats_hsv.png)
6. git add . puis git commit -m "Reconstruction du projet"
