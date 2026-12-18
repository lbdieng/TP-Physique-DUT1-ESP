# TP 12 – Équivalent mécanique de la chaleur : courbe T = f(t)
# 1) Exécuter une première fois, imprimer la courbe, lire T1 et T2 par extrapolation.
# 2) Écrire T1 et T2 dans la partie 1, puis exécuter à nouveau : le script calcule W, Q et W/Q.
import numpy as np
import matplotlib.pyplot as plt

# ---------- 1. MES MESURES (à modifier) ----------
# Attention : point décimal (0.25) et non virgule (0,25)
# instants de mesure, en s
t = np.array([0, 30, 60, 90, 120, 150, 180, 210, 240,
              270, 300, 330, 360, 390, 420, 450,
              480, 540, 600, 660, 720])
# températures lues, en °C
T = np.array([24.4, 24.4, 24.4, 24.3, 24.3, 24.3, 24.3, 24.3, 24.3,
              25.0, 25.7, 26.4, 27.0, 27.6, 28.1, 28.6,
              28.5, 28.3, 28.1, 27.9, 27.7])
# données de l'expérience
r = 0.0235      # rayon du cylindre, en m
n = 200         # nombre de tours de manivelle
M = 5.0         # masse du contrepoids, en kg
FD = 8.5        # force lue sur le dynamomètre, en N
g = 9.78        # pesanteur, en m/s²
Ctot = 254      # capacité thermique totale, en J/K
# températures T1 et T2 lues sur le graphique imprimé (extrapolation)
# -> exécuter une première fois, lire T1 et T2, puis les écrire ici
T1 = 24.3
T2 = 29.0

# ---------- 2. CALCULS ----------
W = 2 * np.pi * r * n * (M * g - FD)
Q = Ctot * (T2 - T1)
print("Travail W =", round(W, 0), "J")
print("Chaleur Q =", round(Q, 0), "J")
print("Rapport W/Q =", round(W / Q, 3))

# ---------- 3. GRAPHIQUE ----------
plt.plot(t, T, "o-", markersize=4, label="mesures")
plt.xlabel("t (s)")
plt.ylabel("T (°C)")
plt.title("TP 12 : T = f(t) - Groupe ...")
plt.grid(which="both")
plt.minorticks_on()
plt.legend()
plt.savefig("TP12_graphe.png", dpi=200)
plt.show()
