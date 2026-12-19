"""
tp_physique.py — Outils simples pour traiter les mesures des TP de physique
ESP-UCAD — DUT 1re année

========================================================================
 À QUOI SERT CE FICHIER ?
========================================================================
Ce fichier est un MODULE Python : une « boîte à outils » qui contient
sept fonctions prêtes à l'emploi pour traiter les mesures d'un TP.
Vous n'avez pas besoin de le modifier : vous l'utilisez depuis votre
notebook Jupyter.

Pour l'utiliser, le fichier tp_physique.py doit être dans le MÊME
DOSSIER que votre notebook. Dans le notebook, on écrit une seule fois :

    from tp_physique import *

Cette ligne veut dire : « depuis le fichier tp_physique.py, importe
toutes les fonctions ». Ensuite on peut les appeler directement.

========================================================================
 LES SEPT FONCTIONS, DANS L'ORDRE D'UN TP
========================================================================
    1. tableau(...)            affiche les mesures sous forme de tableau
    2. tracer(...)             trace les points de mesure et leurs
                               rectangles d'incertitude
    3. droite_moyenne(...)     trace la droite qui passe au plus près
                               des points
    4. droites_extremes(...)   trace les droites de pente maximale et
                               minimale, et calcule p ± Δp
                               (et, si besoin, l'ordonnée à l'origine b ± Δb)
    5. resultat(...)           écrit le résultat final valeur ± incertitude
                               avec le bon nombre de chiffres
    6. a_reporter()            affiche le récapitulatif des valeurs à
                               recopier sur la fiche de compte rendu
    7. sauver(...)             enregistre le graphique en image
                               (à imprimer et à joindre à la fiche)

 OÙ SERVENT LES OPTIONS PARTICULIÈRES (fascicule 2026-2027)
    - droites_extremes(..., ordonnee=True) : TP 3 (A -> I0),
      TP 4b (E de la pile), TP 9b (θ0 = -b/a)
    - tracer(..., origine="x")             : TP 4b et TP 12
                                             (valeurs de y loin de 0)
    - tracer(...) sans droite              : TP 12 (courbe T = f(t))

Pour lire le mode d'emploi d'une fonction dans le notebook :

    help(tracer)

========================================================================
 COMMENT LIRE CE FICHIER ?
========================================================================
- Les lignes qui commencent par #  sont des COMMENTAIRES : Python les
  ignore, elles servent uniquement à expliquer le code.
- Les textes entre triples guillemets  \"\"\" ... \"\"\"  placés juste sous
  une fonction sont son MODE D'EMPLOI : c'est ce qu'affiche help().
- Les fonctions dont le nom commence par un tiret bas  _  (par exemple
  _verifier) sont des OUTILS INTERNES : les autres fonctions s'en
  servent, mais vous n'avez pas à les appeler vous-même.

========================================================================
 ARGUMENTS OBLIGATOIRES ET OPTIONS (À LIRE UNE FOIS)
========================================================================
Ce qu'on met entre les parenthèses d'une fonction s'appelle les
ARGUMENTS. Il en existe deux sortes :

- Les arguments OBLIGATOIRES : il faut toujours les donner, DANS
  L'ORDRE indiqué. Exemple pour tracer : x, y, dx, dy.

- Les OPTIONS (arguments facultatifs) : elles ont une VALEUR PAR
  DÉFAUT, utilisée si on ne les écrit pas. Dans l'aide, on les
  reconnaît au signe = . Exemple :  origine=True
  On les écrit en donnant leur NOM, puis = , puis la valeur :

      tracer(I, U, dI, dU, origine=False)

  Avec le nom, l'ordre des options n'a pas d'importance.

- True veut dire « oui » et False veut dire « non » (avec une
  majuscule). None veut dire « aucune valeur choisie » : la fonction
  décide alors elle-même.
"""

# ======================================================================
# IMPORTATION DES MODULES DONT ON A BESOIN
# ======================================================================
# Un module apporte des fonctions toutes faites. On en utilise trois :
import math                       # math : fonctions mathématiques de base
                                  #        (logarithme, partie entière...)
import numpy as np                # numpy : calculs sur des listes de nombres
                                  #        (on l'appelle « np » pour aller vite)
import matplotlib.pyplot as plt   # matplotlib : tracé des graphiques
                                  #        (on l'appelle « plt »)


# ======================================================================
# OUTILS INTERNES
# (utilisés par les sept fonctions principales ; les étudiants n'ont pas
#  besoin de les appeler eux-mêmes)
# ======================================================================

def _en_tableau(valeurs, n):
    """Transforme une incertitude unique (ex. 0.1) en liste de n valeurs.

    Pourquoi ? Dans un TP, l'incertitude est souvent la même pour toutes
    les mesures : on écrit alors simplement dU = 0.15. Mais pour dessiner
    les rectangles, on a besoin d'UNE incertitude PAR mesure.
    Exemple : _en_tableau(0.15, 4) donne [0.15, 0.15, 0.15, 0.15].
    """
    # On convertit en tableau numpy de nombres décimaux (float).
    v = np.array(valeurs, dtype=float)

    # v.ndim donne le nombre de « dimensions » :
    #   ndim == 0 -> c'est un seul nombre (ex. 0.15)
    #   ndim == 1 -> c'est déjà une liste (ex. [0.1, 0.2, 0.3])
    if v.ndim == 0:
        # Un seul nombre : on le recopie n fois.
        v = np.full(n, float(v))

    # Si c'était déjà une liste, on la renvoie telle quelle.
    return v


def _verifier(x, y, dx, dy):
    """Vérifie que les mesures sont cohérentes avant de les utiliser.

    On détecte ici les erreurs de saisie les plus fréquentes, et on
    affiche un message clair en français plutôt qu'une erreur
    incompréhensible plus loin dans le calcul.
    """
    # Erreur fréquente n° 0 : une case du modèle pas encore remplie.
    # Dans le notebook modèle, x, y, dx et dy valent None (« rien ») tant
    # que l'étudiant ne les a pas remplis : on le lui dit clairement.
    # (Une incertitude oubliée ne doit pas passer inaperçue : elle
    #  donnerait Δp = 0 et un résultat faux sans aucun message.)
    for nom, valeur in (("x", x), ("y", y), ("dx", dx), ("dy", dy)):
        if valeur is None:
            raise ValueError(f"{nom} n'est pas rempli : remplacez None par "
                             "vos valeurs dans la cellule des grandeurs à tracer.")

    # On convertit les listes de mesures en tableaux numpy.
    # Cela permet ensuite de faire des calculs sur toute la liste
    # d'un coup (par exemple x - dx calcule toutes les différences).
    x = np.array(x, dtype=float)
    y = np.array(y, dtype=float)

    # Erreur fréquente n° 1 : une mesure oubliée dans une des deux listes.
    # Chaque point a besoin d'un x ET d'un y : les deux listes doivent
    # donc avoir exactement le même nombre de valeurs.
    if len(x) != len(y):
        raise ValueError(f"x contient {len(x)} valeurs et y en contient {len(y)} : "
                         "les deux listes doivent avoir la même longueur.")

    # Erreur fréquente n° 2 : pas assez de points.
    # Il faut au moins 2 points pour tracer une droite.
    if len(x) < 2:
        raise ValueError("Il faut au moins 2 points de mesure.")

    # On transforme les incertitudes en listes (une valeur par mesure),
    # qu'elles aient été données sous forme d'un seul nombre ou d'une liste.
    dx = _en_tableau(dx, len(x))
    dy = _en_tableau(dy, len(x))

    # Erreur fréquente n° 3 : une liste d'incertitudes de la mauvaise longueur.
    if len(dx) != len(x) or len(dy) != len(x):
        raise ValueError("Les incertitudes dx et dy doivent être un seul nombre, ou une "
                         f"liste de {len(x)} valeurs (une par mesure).")

    # Erreur fréquente n° 4 : une valeur impossible (division par zéro, racine
    # d'un nombre négatif...) donne « inf » ou « nan » ; ou une incertitude négative.
    for nom, v in (("x", x), ("y", y), ("dx", dx), ("dy", dy)):
        if not np.all(np.isfinite(v)):
            raise ValueError(f"{nom} contient une valeur impossible (inf ou nan) : "
                             "vérifiez vos calculs (division par zéro ?).")
    if np.any(dx < 0) or np.any(dy < 0):
        raise ValueError("Une incertitude ne peut pas être négative : utilisez abs() si besoin.")

    # On renvoie les quatre listes, prêtes à être utilisées.
    return x, y, dx, dy


def _chiffres(incertitude):
    """Calcule le nombre de décimales à garder pour écrire l'incertitude.

    Règle des TP :
      - l'incertitude garde 1 chiffre significatif ;
      - sauf si ce chiffre est un 1 : on en garde alors 2.

    Exemples :
      incertitude 0.0347 -> 1 chiffre significatif  -> 0.03  -> 2 décimales
      incertitude 0.0148 -> commence par 1, 2 chiffres -> 0.015 -> 3 décimales
      incertitude 2.416  -> 1 chiffre significatif  -> 2     -> 0 décimale
      incertitude 37     -> 1 chiffre significatif  -> 40    -> arrondi à la dizaine (-1)
    """
    # Cas particulier : une incertitude nulle ou négative n'a pas de sens.
    # On choisit alors arbitrairement 3 décimales.
    if incertitude <= 0:
        return 3

    # L'EXPOSANT est la puissance de 10 du premier chiffre non nul.
    # On l'obtient avec le logarithme décimal, arrondi vers le bas :
    #   0.0347 -> log10 = -1.46 -> exposant = -2  (car 0.0347 = 3.47 × 10^-2)
    #   2.416  -> log10 =  0.38 -> exposant =  0  (car 2.416  = 2.416 × 10^0)
    exposant = math.floor(math.log10(incertitude))

    # Le PREMIER CHIFFRE significatif : on divise par 10^exposant
    # et on garde la partie entière.
    #   0.0347 / 10^-2 = 3.47 -> premier chiffre = 3
    premier = int(incertitude / 10 ** exposant)

    # Nombre de chiffres significatifs à garder : 2 si le premier
    # chiffre est un 1, sinon 1.
    nb = 2 if premier == 1 else 1

    # Nombre de décimales correspondant. Il peut être NÉGATIF pour une grande
    # incertitude : -1 veut dire « arrondir à la dizaine » (37 -> 40),
    # -2 « à la centaine », etc.
    return -(exposant - nb + 1)


# ----------------------------------------------------------------------
# Mémoire du dernier graphique
# ----------------------------------------------------------------------
# Particularité de Jupyter : à la fin de chaque cellule, le graphique
# est affiché puis « fermé ». Si l'étudiant trace les points dans une
# cellule, puis la droite moyenne dans la cellule suivante, la droite
# serait dessinée sur une figure VIDE.
#
# Solution : on mémorise ici ce qui a déjà été tracé (les points, la
# droite moyenne, les droites extrêmes). Quand une nouvelle cellule
# commence, on redessine tout ce qui existait déjà, puis on ajoute
# l'étape suivante. L'étudiant obtient ainsi un graphique complet.
#
# _etat est un DICTIONNAIRE : une boîte avec trois cases nommées.
# None veut dire « case vide, rien n'a encore été tracé ».
_etat = {"points": None, "moyenne": None, "extremes": None}


# ----------------------------------------------------------------------
# Mémoire des RÉSULTATS (pour a_reporter)
# ----------------------------------------------------------------------
# Chaque fonction y range les valeurs qu'elle a calculées, pour que
# a_reporter() puisse les afficher toutes ensemble à la fin.
# Chaque étudiant a son propre Python (son propre « kernel ») : cette
# mémoire lui est personnelle, elle ne se mélange jamais avec celle
# d'un autre étudiant, même sur un serveur partagé.
_resume = {"moyenne": None, "extremes": None, "resultat": None}


def _figure_ouverte():
    """Renvoie True si un graphique est encore ouvert, False sinon."""
    # plt.get_fignums() donne la liste des graphiques ouverts.
    # Si cette liste n'est pas vide, un graphique est ouvert.
    return len(plt.get_fignums()) > 0


def _redessiner(jusqua):
    """Redessine les étapes déjà faites, dans l'ordre.

    jusqua indique jusqu'où redessiner :
      "points"   -> seulement les points et les rectangles
      "moyenne"  -> les points + la droite moyenne
      "tout"     -> les points + la droite moyenne + les droites extrêmes
    """
    # Si aucun point n'a encore été tracé, il n'y a rien à redessiner.
    if _etat["points"] is None:
        return

    # Étape 1 : on redessine toujours les points.
    # (L'étoile * « déballe » les valeurs mémorisées pour les donner
    #  une par une à la fonction.)
    _dessiner_points(*_etat["points"])

    # Étape 2 : la droite moyenne, si elle avait été tracée.
    if jusqua in ("moyenne", "extremes", "tout") and _etat["moyenne"] is not None:
        _dessiner_moyenne(*_etat["moyenne"])

    # Étape 3 : les droites extrêmes, si elles avaient été tracées.
    if jusqua == "tout" and _etat["extremes"] is not None:
        _dessiner_extremes(*_etat["extremes"])


# ======================================================================
# FONCTION 1 — TABLEAU DE MESURES
# ======================================================================
def tableau(nom_x, x, nom_y, y):
    """Affiche les mesures sous forme de tableau, avec un numéro par mesure.

    CE QUE FAIT LA FONCTION
        Elle présente vos mesures proprement, une ligne par mesure,
        avec un numéro (1, 2, 3...). Ce numéro est le même que celui
        affiché à côté des rectangles par tracer().
        Utile pour vérifier qu'aucune mesure n'a été mal recopiée.

    COMMENT L'ÉCRIRE
        tableau(nom_x, x, nom_y, y)

    ARGUMENTS (tous obligatoires, dans cet ordre)
        nom_x : nom de la grandeur en abscisse AVEC son unité,
                entre guillemets.               Exemple : "I (mA)"
        x     : liste des mesures de cette grandeur.
                                    Exemple : [10, 20, 30, 40, 50, 60]
        nom_y : nom de la grandeur en ordonnée avec son unité.
                                                Exemple : "U (V)"
        y     : liste des mesures de cette grandeur.

    OPTIONS
        Aucune.

    CE QUE LA FONCTION RENVOIE
        Rien : elle affiche le tableau sous la cellule.

    EXEMPLE
        I = [10, 20, 30, 40, 50, 60]                 # mA
        U = [1.02, 1.95, 3.05, 3.98, 5.01, 5.97]     # V
        tableau("I (mA)", I, "U (V)", U)

        Affiche :
         n° |   I (mA) |    U (V)
        -------------------------
          1 |       10 |     1.02
          2 |       20 |     1.95
          ...

    ERREUR FRÉQUENTE
        Oublier les guillemets autour du nom :  tableau(I (mA), I, ...)
        -> SyntaxError. Écrire  tableau("I (mA)", I, ...)
    """
    # Une liste pas encore remplie (None) : message clair.
    if x is None or y is None:
        raise ValueError("Une des deux listes n'est pas remplie : remplacez "
                         "None par vos valeurs.")

    # On s'assure que x et y sont de simples listes.
    x = list(x)
    y = list(y)

    # Largeur des colonnes : assez large pour le plus long des deux noms,
    # et au minimum 8 caractères, pour que le tableau soit bien aligné.
    largeur = max(len(nom_x), len(nom_y), 8)

    # Ligne d'en-tête : n°, nom de x, nom de y.
    # Dans f"...", ce qui est entre accolades {} est remplacé par sa valeur ;
    # :>{largeur} signifie « aligné à droite sur `largeur` caractères ».
    print(f"{'n°':>3} | {nom_x:>{largeur}} | {nom_y:>{largeur}}")

    # Ligne de séparation faite de tirets.
    print("-" * (9 + 2 * largeur))

    # Une ligne par mesure.
    #   zip(x, y)    associe chaque x à son y : (x1, y1), (x2, y2), ...
    #   enumerate(..., start=1) ajoute le numéro de la mesure : 1, 2, 3...
    #   :g           écrit le nombre sans zéros inutiles (1.5 et non 1.500000)
    for k, (a, b) in enumerate(zip(x, y), start=1):
        print(f"{k:>3} | {a:>{largeur}g} | {b:>{largeur}g}")


# ======================================================================
# FONCTION 2 — TRACÉ DES POINTS AVEC RECTANGLES D'INCERTITUDE
# ======================================================================
def tracer(x, y, dx, dy, nom_x="x", nom_y="y", titre="", origine=True):
    """Trace les points de mesure et leurs rectangles d'incertitude.

    CE QUE FAIT LA FONCTION
        Elle commence un NOUVEAU graphique. Chaque mesure y est
        représentée par :
          - une croix + au point (x, y) ;
          - un rectangle centré sur ce point, de demi-largeur dx et de
            demi-hauteur dy : la vraie valeur se trouve quelque part
            dans ce rectangle ;
          - un petit numéro gris (1, 2, 3...) pour repérer la mesure.
            Ces numéros servent ensuite à choisir les rectangles dans
            droites_extremes().

    COMMENT L'ÉCRIRE
        tracer(x, y, dx, dy, nom_x="x", nom_y="y", titre="", origine=True)

    ARGUMENTS OBLIGATOIRES (dans cet ordre)
        x, y   : listes des mesures (même nombre de valeurs).
        dx, dy : incertitudes sur x et sur y. Deux possibilités :
                   - UN SEUL NOMBRE si l'incertitude est la même pour
                     toutes les mesures.          Exemple : dI = 1.5
                   - UNE LISTE, avec une valeur par mesure, si elle
                     change d'une mesure à l'autre.
                                  Exemple : dT2 = [0.016, 0.022, ...]

    OPTIONS (facultatives)
        nom_x   : nom de l'axe horizontal AVEC l'unité.
                  Par défaut : "x".             Exemple : "I (mA)"
        nom_y   : nom de l'axe vertical AVEC l'unité.
                  Par défaut : "y".             Exemple : "U (V)"
        titre   : titre du graphique.
                  Par défaut : "" (pas de titre). Exemple : "Loi d'Ohm"
        origine : choisit quels axes partent de 0. Quatre valeurs :
                  - True  (par défaut) : les DEUX axes partent de 0, pour
                    voir l'origine et vérifier si la droite y passe.
                    TP 1, 2, 3, 4a, 6, 9a, 10, 13.
                  - "x" : seul l'axe HORIZONTAL part de 0 ; l'axe vertical
                    zoome sur les points. Utile quand les valeurs de y
                    sont loin de 0 mais qu'on veut lire la droite en x = 0.
                    TP 4b : U entre 8,4 et 9 V, et on lit E en I = 0.
                    TP 12 : T autour de 25 à 30 °C, temps depuis t = 0.
                  - "y" : seul l'axe VERTICAL part de 0.
                  - False : aucun axe ne part de 0 : zoom sur les points.
        Astuce : nom_x, nom_y et titre peuvent être écrits sans leur nom,
        à condition de respecter l'ordre (voir exemple 1).

    CE QUE LA FONCTION RENVOIE
        Rien : elle dessine le graphique.

    EXEMPLES
        1. Le cas habituel :
           tracer(I, U, 1.5, 0.15, "I (mA)", "U (V)", "Loi d'Ohm")

        2. La même chose en nommant les options (même résultat) :
           tracer(I, U, 1.5, 0.15, nom_x="I (mA)", nom_y="U (V)",
                  titre="Loi d'Ohm")

        3. Une incertitude différente pour chaque mesure (liste) :
           tracer(L, T2, 0.005, dT2, "L (m)", "T² (s²)")

        4. Zoomer sur les points (sans l'origine) :
           tracer(theta, R, 1, 0.5, "θ (°C)", "R (Ω)", origine=False)

        5. Origine seulement sur l'axe horizontal (TP 4b, un graphique
           par montage) :
           tracer(I1, U1, dI1, dU1, "I (A)", "U (V)", "Montage 1",
                  origine="x")

        6. Une courbe qui n'est pas une droite (TP 12) : on trace
           seulement les points, sans droite_moyenne ni droites_extremes,
           puis on enregistre et on imprime le graphique :
           tracer(t, T, dt, dT, "t (s)", "T (°C)", origine="x")
           sauver("TP12_graphe.png")

        7. Deux séries à comparer (TP 4b, montages 1 et 2) : faites DEUX
           graphiques, l'un après l'autre. Chaque tracer() commence un
           nouveau graphique : enregistrez le premier avec sauver()
           AVANT de tracer le second.

    ERREURS FRÉQUENTES
        - « x contient 6 valeurs et y en contient 5 » : une mesure a
          été oubliée dans une des deux listes. Comptez les valeurs.
        - Inverser x et y : le 1er argument est l'axe HORIZONTAL.
        - Oublier les incertitudes : dx et dy sont obligatoires.
          Si une grandeur n'a pas d'incertitude, écrire 0.
        - Écrire origine=x sans guillemets : il faut origine="x".
    """
    # Étape 1 : vérifier les mesures (même longueur, au moins 2 points)
    # et transformer les incertitudes en listes.
    x, y, dx, dy = _verifier(x, y, dx, dy)

    # On vérifie aussi que l'option origine a une valeur prévue.
    # (.lower() accepte aussi "X" ou "Y" écrits en majuscule.)
    if isinstance(origine, str):
        origine = origine.lower()
    elif origine in (True, False):
        origine = bool(origine)
    if not (origine is True or origine is False or origine in ("x", "y")):
        raise ValueError('origine doit valoir True, False, "x" ou "y".')

    # Étape 2 : mémoriser ce tracé pour pouvoir le redessiner dans les
    # cellules suivantes (voir « Mémoire du dernier graphique » plus haut).
    # Comme on commence un NOUVEAU graphique, on efface la mémoire de la
    # droite moyenne et des droites extrêmes de l'ancien graphique,
    # ainsi que les résultats mémorisés pour a_reporter().
    _etat["points"] = (x, y, dx, dy, nom_x, nom_y, titre, origine)
    _etat["moyenne"] = None
    _etat["extremes"] = None
    _resume["moyenne"] = None
    _resume["extremes"] = None
    _resume["resultat"] = None

    # Étape 3 : fermer les anciens graphiques, puis dessiner le nouveau.
    plt.close("all")
    _dessiner_points(x, y, dx, dy, nom_x, nom_y, titre, origine)


def _dessiner_points(x, y, dx, dy, nom_x, nom_y, titre, origine):
    """Outil interne : dessine réellement les points et les rectangles."""
    # Création d'un graphique de 8 × 5,5 (largeur × hauteur, en pouces).
    plt.figure(figsize=(8, 5.5))

    # On parcourt les mesures une par une : k = 0, 1, 2, ...
    # (en Python, on commence à compter à 0)
    for k in range(len(x)):
        # Rectangle d'incertitude du point n° k :
        #   coin en bas à gauche : (x - dx, y - dy)
        #   largeur totale       : 2 × dx
        #   hauteur totale       : 2 × dy
        # fill=False : rectangle vide (on ne voit que le contour).
        rect = plt.Rectangle((x[k] - dx[k], y[k] - dy[k]), 2 * dx[k], 2 * dy[k],
                             fill=False, edgecolor="tab:blue", linewidth=1)
        # On ajoute le rectangle au graphique (gca = « le graphique actuel »).
        plt.gca().add_patch(rect)

        # Petit numéro gris près du coin en haut à droite du rectangle.
        # On écrit k + 1 car pour l'étudiant, la 1re mesure porte le n° 1.
        plt.annotate(str(k + 1), (x[k] + dx[k], y[k] + dy[k]), fontsize=8,
                     color="gray", xytext=(2, 2), textcoords="offset points")

    # Les points de mesure : des croix "+", NON reliées entre elles
    # (chaque point est une mesure indépendante).
    plt.plot(x, y, "+", color="tab:blue", markersize=9, label="Mesures")

    # Noms des axes (avec les unités) et titre.
    plt.xlabel(nom_x, fontsize=12)
    plt.ylabel(nom_y, fontsize=12)
    if titre:                     # on ne met un titre que s'il a été donné
        plt.title(titre, fontsize=13)

    # Quadrillage en pointillés, léger, pour faciliter la lecture.
    plt.grid(True, linestyle=":", alpha=0.7)

    # Limites des axes.
    # On décide d'abord, pour CHAQUE axe, s'il doit partir de 0 :
    #   origine=True  -> les deux axes partent de 0
    #   origine="x"   -> seul l'axe horizontal part de 0
    #   origine="y"   -> seul l'axe vertical part de 0
    #   origine=False -> aucun : on zoome sur les points
    zero_x = origine is True or origine == "x"
    zero_y = origine is True or origine == "y"
    _limites(plt.xlim, (x - dx).min(), (x + dx).max(), zero_x)
    _limites(plt.ylim, (y - dy).min(), (y + dy).max(), zero_y)

    # Légende (le petit cadre qui explique les symboles).
    plt.legend()


def _limites(fixer, bas, haut, depuis_zero):
    """Outil interne : fixe les limites d'UN axe.

    fixer       : plt.xlim (axe horizontal) ou plt.ylim (axe vertical)
    bas, haut   : bord inférieur du plus bas rectangle, bord supérieur
                  du plus haut rectangle
    depuis_zero : True si l'axe doit partir de 0
    """
    if depuis_zero:
        # L'axe part de 0, pour que l'origine soit visible. (Si certaines
        # mesures sont négatives, on descend un peu plus bas : 5 % de marge.)
        # En haut, on laisse 8 % de marge pour qu'aucun rectangle ne
        # touche le bord.
        fixer(min(0, bas * 1.05), haut * 1.08)
    else:
        # Zoom sur les points : on laisse une marge de 8 % de l'étendue
        # des mesures de chaque côté.
        marge = 0.08 * (haut - bas)
        if marge == 0:            # tous les rectangles au même niveau
            marge = 0.08 * abs(haut) or 1.0
        fixer(bas - marge, haut + marge)


def _voir_en_zero(valeurs_y):
    """Outil interne : avec origine="x", agrandit l'axe vertical pour que
    les droites restent visibles jusqu'à x = 0.

    Pourquoi ? Avec origine="x" (TP 4b), l'axe vertical zoome sur les
    points. Mais c'est en x = 0 qu'on lit l'ordonnée à l'origine (E de
    la pile) : les droites ne doivent pas sortir du cadre à cet endroit.
    """
    # On ne fait rien dans les autres cas (graphiques inchangés).
    if _etat["points"] is None or _etat["points"][7] != "x":
        return
    bas, haut = plt.ylim()
    mini, maxi = min(valeurs_y), max(valeurs_y)
    marge = 0.05 * (max(haut, maxi) - min(bas, mini))
    if mini < bas:
        bas = mini - marge
    if maxi > haut:
        haut = maxi + marge
    plt.ylim(bas, haut)


# ======================================================================
# FONCTION 3 — DROITE MOYENNE (MÉTHODE DES MOINDRES CARRÉS)
# ======================================================================
def droite_moyenne(x, y, par_origine=False):
    """Trace la droite qui passe au plus près de tous les points.

    CE QUE FAIT LA FONCTION
        Elle calcule et trace (en rouge) la droite la plus proche de
        l'ensemble des points, par la méthode des MOINDRES CARRÉS :
        les écarts entre les points et la droite sont, globalement,
        les plus petits possibles. Elle s'ajoute au graphique de
        tracer() : appelez donc tracer() AVANT.

    COMMENT L'ÉCRIRE
        a, b = droite_moyenne(x, y, par_origine=False)

    ARGUMENTS OBLIGATOIRES
        x, y : les mêmes listes de mesures que pour tracer().

    OPTION (facultative)
        par_origine : - False (par défaut) : droite y = a·x + b,
                        qui peut couper l'axe vertical ailleurs qu'en 0.
                      - True : droite y = a·x, qui passe OBLIGATOIREMENT
                        par l'origine. À utiliser seulement quand la
                        loi physique l'impose (ex. U = R·I : si I = 0,
                        alors U = 0).

    CE QUE LA FONCTION RENVOIE
        Deux nombres, qu'on récupère avec  a, b = ...
        a : la pente de la droite ;
        b : l'ordonnée à l'origine (toujours 0 si par_origine=True).
        Elle affiche aussi l'équation, par exemple :
            Droite moyenne : y = 0.0996 × x + 0.01067

    EXEMPLES
        1. Droite quelconque y = a·x + b (cas par défaut) :
           a, b = droite_moyenne(I, U)

        2. Droite imposée par l'origine y = a·x :
           a, b = droite_moyenne(I, U, par_origine=True)

        3. Comment savoir si la loi passe par l'origine ? Utiliser
           l'exemple 1 et regarder b : s'il est très petit devant les
           valeurs de y, la droite passe pratiquement par l'origine.

    ERREUR FRÉQUENTE
        Écrire  droite_moyenne(I, U, True)  fonctionne, mais on ne sait
        plus à quoi sert True : préférez  par_origine=True .
    """
    # Conversion des mesures en tableaux numpy.
    x = np.array(x, dtype=float)
    y = np.array(y, dtype=float)

    # Si le graphique des points a été fermé (nouvelle cellule Jupyter),
    # on le redessine d'abord, pour tracer la droite par-dessus.
    if not _figure_ouverte():
        _redessiner("points")

    # Calcul et tracé de la droite.
    a, b = _dessiner_moyenne(x, y, par_origine)

    # On mémorise la droite moyenne. On efface les droites extrêmes
    # éventuelles : elles appartenaient à un tracé précédent.
    _etat["moyenne"] = (x, y, par_origine)
    _etat["extremes"] = None

    # On mémorise aussi le résultat pour a_reporter().
    _resume["moyenne"] = (a, b, par_origine)
    _resume["extremes"] = None

    # Affichage de l'équation de la droite.
    # :.4g écrit le nombre avec 4 chiffres significatifs.
    print(f"Droite moyenne : y = {a:.4g} × x + {b:.4g}")

    # On renvoie la pente et l'ordonnée à l'origine, pour pouvoir
    # les réutiliser dans les calculs suivants.
    return a, b


def _dessiner_moyenne(x, y, par_origine):
    """Outil interne : calcule et dessine la droite moyenne."""
    if par_origine:
        # Droite y = a·x passant par l'origine : la formule des moindres
        # carrés donne  a = Σ(x·y) / Σ(x²)   (Σ = somme sur toutes les mesures)
        a = np.sum(x * y) / np.sum(x * x)
        b = 0.0
    else:
        # Droite y = a·x + b : numpy fait le calcul.
        # polyfit(x, y, 1) cherche le polynôme de degré 1 (une droite)
        # le plus proche des points, et renvoie sa pente et son ordonnée
        # à l'origine.
        a, b = np.polyfit(x, y, 1)

    # Deux points suffisent pour tracer une droite. On la trace :
    #   - à partir de x = 0 (pour voir si elle passe par l'origine),
    #     ou à partir de la plus petite mesure si elle est négative ;
    #   - jusqu'à la plus grande mesure + 5 %.
    xs = np.array([0 if x.min() > 0 else x.min(), x.max() * 1.05])

    # Tracé : trait plein rouge.
    plt.plot(xs, a * xs + b, "-", color="tab:red", linewidth=1.5,
             label=f"Droite moyenne : pente = {a:.4g}")
    _voir_en_zero(a * xs + b)     # utile seulement avec origine="x"
    plt.legend()

    return a, b


# ======================================================================
# FONCTION 4 — DROITES EXTRÊMES ET INCERTITUDE SUR LA PENTE
# ======================================================================
def droites_extremes(x, y, dx, dy, premier=1, dernier=None, ordonnee=False):
    """Trace les droites de pente maximale et minimale, puis calcule p ± Δp.

    CE QUE FAIT LA FONCTION
        Elle choisit DEUX rectangles d'incertitude (par défaut le 1er
        et le dernier) et relie leurs coins opposés. Elle essaie les
        quatre façons de relier un coin du rectangle de gauche au coin
        opposé du rectangle de droite, et garde :
          - la droite de pente MAX (tirets verts) ;
          - la droite de pente MIN (tirets orange).
        Pour une pente positive, la pente max va du coin bas-droit du
        rectangle de gauche au coin haut-gauche du rectangle de droite.
        Cela marche aussi pour une pente négative (TP 4, partie C) et
        quand les x diminuent (x = 1/V au TP 9).
        Ce sont la droite la plus « penchée » et la moins « penchée »
        qui restent compatibles avec les mesures. On en déduit :
            p  = (p_max + p_min) / 2     (pente retenue)
            Δp = (p_max − p_min) / 2     (incertitude sur la pente)
        Les droites s'ajoutent au graphique : appelez tracer() AVANT.

    COMMENT L'ÉCRIRE
        p, dp = droites_extremes(x, y, dx, dy, premier=1, dernier=None)
        ou, si on a besoin de l'ordonnée à l'origine (voir l'option
        ordonnee plus bas) :
        p, dp, b, db = droites_extremes(x, y, dx, dy, ordonnee=True)

    ARGUMENTS OBLIGATOIRES (dans cet ordre)
        x, y, dx, dy : les MÊMES que pour tracer().

    OPTIONS (facultatives) : 1) le choix des deux rectangles
        premier : numéro du 1er rectangle utilisé.
                  Par défaut : 1 (le premier point).
        dernier : numéro du 2e rectangle utilisé.
                  Par défaut : None, ce qui veut dire « le dernier
                  point », quel que soit le nombre de mesures
                  (6 mesures -> dernier = 6 ; 8 mesures -> dernier = 8).
        Les numéros sont les petits numéros gris affichés à côté des
        rectangles sur le graphique. Il faut :
            1 ≤ premier < dernier ≤ nombre de mesures.

        Écrire droites_extremes(x, y, dx, dy) revient donc exactement
        à écrire droites_extremes(x, y, dx, dy, premier=1, dernier=None).

    OPTION (facultative) : 2) l'ordonnée à l'origine
        ordonnee : - False (par défaut) : la fonction donne seulement la
                     pente p et son incertitude Δp.
                   - True : elle donne EN PLUS l'ordonnée à l'origine b
                     et son incertitude Δb, calculées avec les deux
                     droites extrêmes :
                         b  = (b_max + b_min) / 2
                         Δb = |b_max − b_min| / 2
                     (b_max = ordonnée à l'origine de la droite de pente
                      max, b_min = celle de la droite de pente min)
                     Il faut alors récupérer QUATRE valeurs :
                         p, dp, b, db = droites_extremes(..., ordonnee=True)
        À utiliser seulement dans les TP où la grandeur cherchée se
        déduit de l'ordonnée à l'origine :
          - TP 3  : T² = B·a² + A    -> A ± ΔA, puis I0
          - TP 4b : U = E − r·I      -> E = b ± Δb  (et r = −p ± Δp)
          - TP 9b : P = a·θ + b      -> θ0 = −b / a
        Dans tous les autres TP, laissez ordonnee=False.

    COMMENT BIEN CHOISIR LES DEUX RECTANGLES
        1. Par défaut, gardez le 1er et le dernier : plus les deux
           rectangles sont ÉLOIGNÉS, plus la pente est précise
           (Δp plus petit).
        2. Si un point est douteux (nettement en dehors de
           l'alignement), ne l'utilisez pas : prenez son voisin.
        3. La fonction vérifie que chaque droite traverse TOUS les
           rectangles. Sinon elle affiche par exemple :
              Attention : la droite de pente max ne traverse pas
              le(s) rectangle(s) n° [6]. ...
           Recommencez alors avec d'autres rectangles, jusqu'à ce que
           ce message disparaisse.
        4. Si AUCUN choix ne le fait disparaître (cela arrive quand les
           incertitudes sont petites devant la dispersion des points),
           gardez les rectangles les plus éloignés (1 et le dernier) et
           signalez-le sur la fiche : les incertitudes sont probablement
           sous-estimées.

    CE QUE LA FONCTION RENVOIE
        Avec ordonnee=False (cas habituel), deux nombres, qu'on récupère
        avec  p, dp = ...
            p  : la pente retenue ;
            dp : son incertitude Δp.
        Elle affiche aussi, par exemple :
            Pente max = 0.1117   Pente min = 0.08774
            Pente     = 0.09972 ± 0.012
        Avec ordonnee=True, quatre nombres :  p, dp, b, db = ...
        et une ligne de plus est affichée :
            Ordonnée à l'origine = ... ± ...

    EXEMPLES (6 mesures numérotées de 1 à 6)
        1. Cas habituel : rectangles 1 et 6.
           p, dp = droites_extremes(I, U, dI, dU)

        2. Le point n° 6 est douteux : rectangles 1 et 5.
           p, dp = droites_extremes(I, U, dI, dU, dernier=5)

        3. Le point n° 1 est douteux : rectangles 2 et 6.
           p, dp = droites_extremes(I, U, dI, dU, premier=2)

        4. Les deux bouts sont douteux : rectangles 2 et 5.
           p, dp = droites_extremes(I, U, dI, dU, premier=2, dernier=5)

        5. Avec une incertitude différente pour chaque mesure :
           p, dp = droites_extremes(L, T2, dL, dT2)

        6. TP 4b (une pile, U = E − r·I) : on a besoin de l'ordonnée à
           l'origine. La pente est NÉGATIVE : c'est normal, r = −p.
           p, dp, b, db = droites_extremes(I1, U1, dI1, dU1, ordonnee=True)
           E,  dE = b, db
           r,  dr = -p, dp

        7. TP 9b : θ0 = −b / a, avec les valeurs des droites extrêmes.
           p, dp, b, db = droites_extremes(theta, P, dtheta, dP, ordonnee=True)
           theta0 = -b / p

    ERREURS FRÉQUENTES
        - « too many values to unpack » ou « not enough values » :
          le nombre de variables à gauche du = ne correspond pas.
          Deux variables (p, dp) si ordonnee=False, quatre (p, dp, b, db)
          si ordonnee=True.
        - « Choisir 1 ≤ premier < dernier ≤ 6 » : numéro inexistant
          (ex. dernier=7 avec 6 mesures) ou premier après dernier.
        - Ne pas donner les mêmes dx, dy que dans tracer() : les
          droites ne correspondraient plus aux rectangles dessinés.
        - Limite de la méthode : les droites relient toujours des
          COINS de rectangles ; on ne peut pas choisir deux points
          quelconques du graphique.
    """
    # Vérification des mesures et des incertitudes.
    x, y, dx, dy = _verifier(x, y, dx, dy)
    n = len(x)                    # nombre de mesures

    # Si l'étudiant n'a pas précisé « dernier », on prend le dernier point.
    if dernier is None:
        dernier = n

    # Les numéros des rectangles doivent exister (entre 1 et n), et le
    # premier doit venir avant le dernier.
    if not (1 <= premier <= n and 1 <= dernier <= n and premier < dernier):
        raise ValueError(f"Choisir 1 ≤ premier < dernier ≤ {n}.")

    # Si le graphique a été fermé (nouvelle cellule Jupyter), on redessine
    # d'abord les points et la droite moyenne.
    if not _figure_ouverte():
        _redessiner("moyenne")

    # Calcul et tracé des deux droites extrêmes.
    # La fonction interne renvoie les deux pentes, la liste des rectangles
    # non traversés, et les ordonnées à l'origine des deux droites.
    p_max, p_min, hors, b_max, b_min = _dessiner_extremes(x, y, dx, dy,
                                                          premier, dernier)

    # On mémorise les droites extrêmes pour pouvoir les redessiner.
    _etat["extremes"] = (x, y, dx, dy, premier, dernier)

    # Avertissement si une droite extrême ne traverse pas tous les rectangles.
    # « hors » contient, pour chaque droite, la liste des rectangles manqués.
    for nom, liste in hors.items():
        if liste:                 # la liste n'est pas vide : il y a un problème
            print(f"Attention : la droite de {nom} ne traverse pas le(s) rectangle(s) n° "
                  f"{liste}. Vérifiez ces mesures ou choisissez d'autres rectangles.")
    # Il arrive qu'AUCUN choix de rectangles ne supprime ce message (incertitudes
    # trop petites par rapport à la dispersion des points). On le dit une fois.
    if any(hors.values()):
        print("Si aucun choix de rectangles ne supprime ce message, gardez les rectangles "
              "les plus éloignés et signalez-le sur votre fiche : vos incertitudes sont "
              "probablement sous-estimées.")

    # Pente retenue = moyenne des deux pentes extrêmes ;
    # incertitude = demi-écart entre les deux pentes extrêmes.
    p = (p_max + p_min) / 2
    dp = (p_max - p_min) / 2

    # Ordonnée à l'origine, avec la même méthode :
    # moyenne et demi-écart des ordonnées à l'origine des deux droites.
    # abs() : l'écart peut être négatif (selon le sens de la pente),
    # mais une incertitude est toujours positive.
    b = (b_max + b_min) / 2
    db = abs(b_max - b_min) / 2

    # Affichage des résultats.
    print(f"Pente max = {p_max:.4g}   Pente min = {p_min:.4g}")
    print(f"Pente     = {p:.4g} ± {dp:.2g}")
    if ordonnee:
        print(f"Ordonnée à l'origine = {b:.4g} ± {db:.2g}")

    # On mémorise tout pour a_reporter().
    _resume["extremes"] = {"premier": premier, "dernier": dernier,
                           "p_max": p_max, "p_min": p_min, "p": p, "dp": dp,
                           "b": b, "db": db, "ordonnee": ordonnee,
                           "hors": hors}

    # On renvoie 2 valeurs (cas habituel) ou 4 valeurs (ordonnee=True).
    if ordonnee:
        return p, dp, b, db
    return p, dp


def _dessiner_extremes(x, y, dx, dy, premier, dernier):
    """Outil interne : calcule et dessine les deux droites extrêmes."""
    n = len(x)

    # L'étudiant compte les rectangles à partir de 1, Python à partir de 0 :
    # on retire donc 1 pour obtenir les positions dans les listes.
    i, j = premier - 1, dernier - 1

    # On travaille toujours de GAUCHE à DROITE : si le rectangle « premier »
    # est à droite du rectangle « dernier » (par exemple x = 1/V, qui diminue
    # quand V augmente, au TP 9), on échange les deux rectangles.
    if x[j] < x[i]:
        i, j = j, i
    if x[j] - dx[j] <= x[i] + dx[i]:
        raise ValueError(f"Les rectangles n° {premier} et n° {dernier} se chevauchent "
                         "horizontalement : choisissez deux rectangles plus éloignés.")

    # --- Les quatre droites possibles ---
    # Une droite extrême relie un coin du rectangle de GAUCHE à un coin du
    # rectangle de DROITE. On essaie les quatre combinaisons :
    #   - partir du coin haut ou bas du rectangle de gauche (sy = -1 ou +1)
    #     et arriver au coin opposé (bas ou haut) du rectangle de droite ;
    #   - partir du coin droit ou gauche du rectangle de gauche (sx = -1 ou +1)
    #     et arriver au coin opposé (gauche ou droit) du rectangle de droite.
    # On garde la droite la plus « montante » (pente max) et la plus
    # « descendante » (pente min). Cela marche que la pente soit positive
    # (cas habituel) ou négative (TP 4, partie C : la pile).
    droites = []
    for sy in (-1, 1):
        for sx in (-1, 1):
            xa, ya = x[i] - sx * dx[i], y[i] - sy * dy[i]   # coin de départ (gauche)
            xb, yb = x[j] + sx * dx[j], y[j] + sy * dy[j]   # coin d'arrivée (droite)
            p = (yb - ya) / (xb - xa)        # pente : variation de y / variation de x
            b = ya - p * xa                  # ordonnée à l'origine : la droite passe par A
            droites.append((p, b))
    p_max, b_max = max(droites)              # la plus grande pente
    p_min, b_min = min(droites)              # la plus petite pente

    # Tracé des deux droites en tirets, sur la même plage que la droite
    # moyenne : depuis x = 0 jusqu'à la plus grande mesure + 5 %.
    xs = np.array([0 if x.min() > 0 else x.min(), x.max() * 1.05])
    plt.plot(xs, p_max * xs + b_max, "--", color="tab:green", linewidth=1.2,
             label=f"Pente max = {p_max:.4g}")
    plt.plot(xs, p_min * xs + b_min, "--", color="tab:orange", linewidth=1.2,
             label=f"Pente min = {p_min:.4g}")
    _voir_en_zero(np.concatenate([p_max * xs + b_max, p_min * xs + b_min]))
    plt.legend()

    # --- Vérification : chaque droite doit traverser TOUS les rectangles ---
    # Pour chaque rectangle, on calcule la hauteur de la droite au bord
    # gauche (y1) et au bord droit (y2) du rectangle. La droite traverse
    # le rectangle si elle n'est ni entièrement AU-DESSOUS de son bas,
    # ni entièrement AU-DESSUS de son haut.
    hors = {}
    for nom, p, b in (("pente max", p_max, b_max), ("pente min", p_min, b_min)):
        hors[nom] = []            # liste des rectangles manqués par cette droite
        for k in range(n):
            y1 = p * (x[k] - dx[k]) + b      # hauteur au bord gauche
            y2 = p * (x[k] + dx[k]) + b      # hauteur au bord droit
            # Petite tolérance pour les erreurs d'arrondi de l'ordinateur :
            # une droite qui passe EXACTEMENT par un coin doit compter
            # comme « traversant » le rectangle.
            eps = 1e-9 * max(1.0, abs(y[k]) + dy[k])
            if max(y1, y2) < y[k] - dy[k] - eps or min(y1, y2) > y[k] + dy[k] + eps:
                hors[nom].append(k + 1)      # numéro « étudiant » (à partir de 1)
    return p_max, p_min, hors, b_max, b_min


# ======================================================================
# FONCTION 5 — ÉCRITURE DU RÉSULTAT FINAL
# ======================================================================
def resultat(nom, valeur, incertitude, unite=""):
    """Écrit le résultat final « valeur ± incertitude » avec les bons chiffres.

    CE QUE FAIT LA FONCTION
        Elle arrondit correctement et écrit le résultat final.
        Règles appliquées automatiquement :
          - l'incertitude garde 1 chiffre significatif, ou 2 si elle
            commence par un 1 ;
          - la valeur est arrondie au même rang (même nombre de
            décimales) que l'incertitude.
        Elle affiche aussi l'incertitude relative (en %).

    COMMENT L'ÉCRIRE
        resultat(nom, valeur, incertitude, unite="")

    ARGUMENTS OBLIGATOIRES (dans cet ordre)
        nom         : nom de la grandeur, entre guillemets.  Ex. : "R"
        valeur      : la valeur calculée (un nombre ou une variable).
        incertitude : son incertitude (un nombre ou une variable).

    OPTION (facultative)
        unite : l'unité, entre guillemets.   Exemple : "Ω" ou "m/s²"
                Par défaut : "" (pas d'unité, pour une grandeur sans
                dimension comme un rendement).

    CE QUE LA FONCTION RENVOIE
        Le texte du résultat, à recopier dans le compte rendu.

    EXEMPLES
        1. Incertitude qui ne commence pas par 1 -> 1 chiffre :
           resultat("R", 99.37, 2.416, "Ω")
           affiche  R = (99 ± 2) Ω
                    Incertitude relative : 2.4 %

        2. Incertitude qui commence par 1 -> 2 chiffres :
           resultat("g", 9.786, 0.143, "m/s²")
           affiche  g = (9.79 ± 0.14) m/s²

        3. Avec des variables calculées avant :
           R  = p * 1000
           dR = dp * 1000
           resultat("R", R, dR, "Ω")

        4. Grandeur sans unité :
           resultat("rendement", 0.8347, 0.0213)
           affiche  rendement = (0.83 ± 0.02)

    ERREURS FRÉQUENTES
        - Inverser valeur et incertitude : la valeur vient EN PREMIER.
        - Oublier les guillemets autour du nom ou de l'unité.
        - L'unité de la pente est celle de y divisée par celle de x
          (ex. V/mA = kΩ) : convertissez AVANT d'appeler resultat().
    """
    # Nombre de décimales imposé par l'incertitude (voir _chiffres plus haut).
    # Valeur ou incertitude pas encore remplie (None) : message clair.
    if valeur is None or incertitude is None:
        raise ValueError("La valeur ou l'incertitude n'est pas remplie : remplacez "
                         "None par votre calcul.")

    d = _chiffres(abs(incertitude))

    # Écriture de la valeur et de l'incertitude avec d décimales.
    # :.{d}f signifie « écrire avec d chiffres après la virgule ».
    if d >= 0:
        v = f"{valeur:.{d}f}"
        u = f"{abs(incertitude):.{d}f}"
    else:
        # Grande incertitude (ex. 37) : on arrondit à la dizaine, à la
        # centaine... round(897.4, -1) donne 900 et round(37, -1) donne 40.
        v = f"{round(valeur, d):.0f}"
        u = f"{round(abs(incertitude), d):.0f}"

    # Assemblage du texte final, par exemple « R = (99 ± 2) Ω ».
    # .strip() retire l'espace en trop à la fin s'il n'y a pas d'unité.
    texte = f"{nom} = ({v} ± {u}) {unite}".strip()

    # Incertitude relative en % : (incertitude / valeur) × 100.
    # Si la valeur vaut 0, la division est impossible : on écrit « nan »
    # (Not a Number, « pas un nombre »).
    relative = abs(incertitude / valeur) * 100 if valeur != 0 else float("nan")

    print(texte)
    print(f"Incertitude relative : {relative:.1f} %")

    # On mémorise le résultat pour a_reporter(). Une LISTE, car certains
    # TP ont plusieurs résultats (ex. TP 4b : E et r).
    if _resume["resultat"] is None:
        _resume["resultat"] = []
    _resume["resultat"].append(f"{texte}   (incertitude relative {relative:.1f} %)")
    return texte


# ======================================================================
# FONCTION 6 — RÉCAPITULATIF À REPORTER SUR LA FICHE
# ======================================================================
def a_reporter():
    """Affiche, dans un seul encadré, les valeurs à recopier sur la fiche.

    CE QUE FAIT LA FONCTION
        Elle ne calcule rien de nouveau. Elle rassemble les valeurs
        déjà obtenues avec droite_moyenne(), droites_extremes() et
        resultat() pour le DERNIER graphique tracé, et les affiche
        dans l'ordre de la partie « graphique » de la fiche de compte
        rendu. Vous n'avez plus qu'à les recopier.
        Elle sert dans tous les TP qui ont un traitement Python
        (TP 1, 2, 3, 4, 6, 9, 10, 13). Pas au TP 12, où il
        n'y a pas de droite.

    COMMENT L'ÉCRIRE
        a_reporter()

    ARGUMENTS
        Aucun : les parenthèses restent vides.

    CE QUE LA FONCTION RENVOIE
        Rien : elle affiche l'encadré.

    EXEMPLE (pendule simple, TP 1)
        tracer(L, T2, dL, dT2, "L (m)", "T² (s²)")
        a, b = droite_moyenne(L, T2)
        p, dp = droites_extremes(L, T2, dL, dT2)
        g  = 4 * np.pi**2 / p
        dg = g * dp / p
        resultat("g", g, dg, "m/s²")
        a_reporter()

        Affiche :
        ============== À REPORTER SUR LA FICHE ==============
        Droite moyenne      : a = 4.019     b = 0.003161
        Rectangles utilisés : n° 1 et n° 6
        Pente maximale      : p_max = 4.308
        Pente minimale      : p_min = 3.736
        Pente retenue       : p = 4.022 ± 0.29
        Résultat final      : g = (9.8 ± 0.7) m/s²   (incertitude relative 7.1 %)
        =====================================================

    À SAVOIR
        - Si une étape n'a pas été faite, la ligne l'indique, par
          exemple « non calculé — exécutez resultat() ».
        - Chaque tracer() commence un nouveau graphique et EFFACE le
          récapitulatif précédent. Dans un TP à deux graphiques
          (TP 2 : 2a et 2b ; TP 4 : 4a et 4b ; TP 9 : 9a et 9b),
          appelez a_reporter() APRÈS CHAQUE graphique.
        - Après « Restart Kernel », tout est effacé : réexécutez les
          cellules dans l'ordre.
    """
    # Largeur de l'encadré, en nombre de caractères.
    ligne = "=" * 53
    print("============== À REPORTER SUR LA FICHE ==============")

    # Si aucun graphique n'a été tracé, il n'y a rien à reporter.
    if _etat["points"] is None:
        print("Aucun graphique : commencez par tracer().")
        print(ligne)
        return

    # --- Droite moyenne ---
    if _resume["moyenne"] is None:
        print("Droite moyenne      : non calculée — exécutez droite_moyenne()")
    else:
        a, b, par_origine = _resume["moyenne"]
        if par_origine:
            print(f"Droite moyenne      : a = {a:.4g}     (droite imposée par l'origine)")
        else:
            print(f"Droite moyenne      : a = {a:.4g}     b = {b:.4g}")

    # --- Droites extrêmes ---
    ext = _resume["extremes"]
    if ext is None:
        print("Droites extrêmes    : non calculées — exécutez droites_extremes()")
    else:
        print(f"Rectangles utilisés : n° {ext['premier']} et n° {ext['dernier']}")
        print(f"Pente maximale      : p_max = {ext['p_max']:.4g}")
        print(f"Pente minimale      : p_min = {ext['p_min']:.4g}")
        print(f"Pente retenue       : p = {ext['p']:.4g} ± {ext['dp']:.2g}")
        if ext["ordonnee"]:
            print(f"Ordonnée à l'origine: b = {ext['b']:.4g} ± {ext['db']:.2g}")
        # Rappel si une droite extrême manque des rectangles.
        for nom, liste in ext["hors"].items():
            if liste:
                print(f"  ! La droite de {nom} ne traverse pas le(s) rectangle(s) "
                      f"n° {liste} : essayez d'autres rectangles ; si rien n'y fait, "
                      "signalez-le sur la fiche.")

    # --- Résultat(s) final(s) ---
    if _resume["resultat"] is None:
        print("Résultat final      : non calculé — exécutez resultat()")
    else:
        for texte in _resume["resultat"]:
            print(f"Résultat final      : {texte}")

    print(ligne)


# ======================================================================
# FONCTION 7 — ENREGISTREMENT DU GRAPHIQUE
# ======================================================================
def sauver(nom_fichier="graphique.png"):
    """Enregistre le graphique en cours dans un fichier image (PNG).

    CE QUE FAIT LA FONCTION
        Elle enregistre le DERNIER graphique tracé, complet (points,
        droite moyenne, droites extrêmes), dans un fichier image.
        Le fichier est créé dans le même dossier que le notebook ;
        il apparaît dans le panneau de gauche de JupyterLab.

    COMMENT L'ÉCRIRE
        sauver(nom_fichier="graphique.png")

    ARGUMENTS OBLIGATOIRES
        Aucun.

    OPTION (facultative)
        nom_fichier : nom du fichier, entre guillemets, terminé par .png
                      Par défaut : "graphique.png".
                      Choisissez un nom clair, sans espace ni accent.

    CE QUE LA FONCTION RENVOIE
        Rien. Elle affiche le nom du fichier créé.

    EXEMPLES
        1. Le cas habituel, avec un nom clair :
           sauver("TP3_loi_ohm.png")

        2. Sans nom : le fichier s'appelle graphique.png
           sauver()
           Attention : un 2e appel sans nom REMPLACE ce fichier.
           Donnez donc toujours un nom différent à chaque graphique.

    ERREURS FRÉQUENTES
        - Oublier .png à la fin du nom.
        - Appeler sauver() AVANT droites_extremes() : l'image ne
          contiendra pas les droites extrêmes. Enregistrez en dernier.
    """
    # Si le graphique a été fermé (nouvelle cellule Jupyter), on le
    # redessine en entier : points, droite moyenne et droites extrêmes.
    if not _figure_ouverte():
        # Aucun graphique n'a encore été tracé : rien à enregistrer.
        if _etat["points"] is None:
            print("Aucun graphique à enregistrer : commencez par tracer().")
            return
        _redessiner("tout")

    # Enregistrement :
    #   dpi=200             -> bonne résolution, nette à l'impression
    #   bbox_inches="tight" -> supprime les marges blanches inutiles
    plt.savefig(nom_fichier, dpi=200, bbox_inches="tight")
    print(f"Graphique enregistré dans : {nom_fichier}")
