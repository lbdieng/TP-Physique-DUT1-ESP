# TP 1 – Question 6 : énergie potentielle du pendule et son approximation
# Seules les données (partie 1) sont à modifier.
import numpy as np
import matplotlib.pyplot as plt

# ---------- 1. DONNÉES (à modifier) ----------
m = 0.050      # masse du pendule, en kg
l = 0.50       # longueur du fil, en m
g = 9.78       # pesanteur à Dakar, en m/s²

# ---------- 2. CALCULS ----------
theta_deg = np.linspace(-90, 90, 181)           # angles de -90° à 90°
theta = np.radians(theta_deg)                   # angles en radians
Ep = m * g * l * (1 - np.cos(theta))            # énergie potentielle exacte, en J
Ep_app = 0.5 * m * g * l * theta**2             # approximation, en J

# ---------- 3. GRAPHIQUE ----------
plt.plot(theta_deg, Ep, label="Ep = mgl(1 - cos θ)")
plt.plot(theta_deg, Ep_app, "--", label="approximation ½ mgl θ²")
plt.xlabel("θ (°)")
plt.ylabel("Ep (J)")
plt.title("TP 1 : énergie potentielle - Groupe ...")
plt.grid(which="both")
plt.minorticks_on()
plt.legend()
plt.savefig("TP1b_graphe.png", dpi=200)
plt.show()
