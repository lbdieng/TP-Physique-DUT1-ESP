# TP de physique — DUT 1re année — ESP-UCAD

Outils Python pour traiter les mesures des travaux pratiques de physique
(École Supérieure Polytechnique, Université Cheikh Anta Diop de Dakar), année 2026-2027.

> **Votre compte rendu reste la fiche papier du fascicule.**
> Python sert à traiter vos mesures : vous recopiez les résultats sur la fiche
> et vous y joignez le graphique imprimé.

---

## Ce que contient ce dépôt

| Fichier | À quoi il sert |
|---|---|
| `tp_physique.py` | Le module qui fait le traitement : tableau, graphique avec rectangles d'incertitude, droite moyenne, droites extrêmes, résultat final. **Ne le modifiez pas.** |
| `Modele_traitement.ipynb` | Le notebook à **dupliquer pour chaque TP**. Il vous guide étape par étape. |
| `Etape2_Tutoriel_Anaconda_TP.ipynb` | Le tutoriel de la séance d'initiation : Jupyter et le module `tp_physique`, pas à pas. |
| `Cours/Etape1_Introduction_Python.pdf` | Les diapositives de la séance 1 : découvrir Python. |
| `Scripts_particuliers/` | Deux scripts propres à un TP : `TP1b_energie.py` (TP 1, question 6) et `TP12_equivalent_mecanique.py` (TP 12, courbe T = f(t)). |

Vous pouvez **lire les notebooks directement sur cette page** : cliquez sur un fichier `.ipynb`,
GitHub l'affiche avec ses résultats et ses graphiques, même sur un téléphone.

---

## 1. Récupérer les fichiers

1. En haut de cette page, cliquez sur le bouton vert **`<> Code`**, puis sur **Download ZIP**.
2. Ouvrez le fichier `.zip` téléchargé (dossier **Téléchargements**), puis **Extraire tout**
   (sur Mac : double-clic sur le fichier).
3. Déplacez le dossier obtenu sur le **Bureau** et renommez-le **`TP_Physique`**.

> Tous les fichiers doivent rester **dans le même dossier** : le notebook a besoin
> de `tp_physique.py` à côté de lui.

## 2. Ouvrir JupyterLab

1. Menu Démarrer › **Anaconda Navigator**, puis **Launch** sous **JupyterLab**.
   *Autre possibilité :* menu Démarrer › **Anaconda Prompt**, taper `jupyter lab`, puis Entrée.
2. JupyterLab s'ouvre dans le navigateur. Dans le panneau de gauche, double-cliquez sur
   **`Desktop`** (c'est le nom du Bureau dans JupyterLab), puis sur **`TP_Physique`**.
3. Ne fermez pas la fenêtre noire tant que vous travaillez.

## 3. Pour chaque TP

1. Clic droit sur `Modele_traitement.ipynb` › **Duplicate**, puis renommez la copie,
   par exemple `TP1_Groupe3.ipynb`.
2. Suivez les étapes du notebook, votre **fiche visée** à côté de vous.
3. Exécutez chaque cellule avec **Maj + Entrée**, dans l'ordre.
4. Recopiez sur la fiche les valeurs affichées par `a_reporter()`, puis imprimez le graphique.

## 4. Besoin d'aide ?

- Le mode d'emploi de chaque fonction s'affiche dans le notebook :
  `help(tracer)`, `help(droites_extremes)`, `help(a_reporter)`…
- Si une cellule affiche une erreur, **lisez le message** : il dit presque toujours quoi corriger.
- En cas de doute : menu **Kernel › Restart Kernel and Run All Cells**.

### Cinq règles à connaître

1. **Point décimal** : `9.78` et jamais `9,78`.
2. **Commentaires** : tout ce qui suit `#` est ignoré par Python.
3. **Majuscules** : `T` et `t` sont deux noms différents.
4. **Listes** : `np.array([0.20, 0.30, 0.40])` ; deux listes tracées l'une en fonction de l'autre
   ont le même nombre de valeurs.
5. **Opérations** : `2 * T` (jamais `2T`), `T**2` (jamais `T^2`).

---

## Mises à jour

Si l'enseignant annonce une mise à jour de `tp_physique.py`, téléchargez à nouveau le dépôt
(étape 1) et remplacez **uniquement** `tp_physique.py` dans votre dossier `TP_Physique` :
vos propres notebooks ne sont pas touchés.

---

*Abdou Lahat Dieng — École Supérieure Polytechnique, UCAD — 2026-2027*
