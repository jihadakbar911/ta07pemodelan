import numpy as np
import matplotlib.pyplot as plt

# Parameter model
E0 = 100.0   # jumlah telur awal (kumulatif) pada t=0
r  = 0.10    # laju produksi per hari
t  = np.linspace(0, 60, 500)  # waktu (hari)

# Fungsi eksponensial
E = E0 * np.exp(r * t)  # E(t) = E0 * exp(r*t)

# Plot
plt.figure(figsize=(10, 6))
plt.plot(t, E, label='E(t) = E0 * exp(r*t)')
plt.axhline(E0, linestyle='--', label='Jumlah awal (E0)')
plt.title('Produksi Telur Ayam - Model Eksponensial')
plt.xlabel('Waktu (hari)')
plt.ylabel('Jumlah Telur (kumulatif)')
plt.grid(True)
plt.legend()
plt.show()
