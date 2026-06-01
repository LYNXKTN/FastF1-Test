import os
import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt

# 1. Pastikan folder cache siap
cache_dir = 'f1_cache'
if not os.path.exists(cache_dir):
    os.makedirs(cache_dir)
fastf1.Cache.enable_cache(cache_dir)

# 2. Aktifkan visualisasi gaya FastF1 (Tema Gelap)
plotting.setup_mpl()

# 3. Muat sesi Balapan (Race) Abu Dhabi 2025
session = fastf1.get_session(2025, 'Abu Dhabi', 'R')
session.load()

# 4. Ambil lap tercepat Max Verstappen
ver_laps = session.laps.pick_driver('VER')
fastest_lap = ver_laps.pick_fastest()

# 5. Ekstrak data telemetri
telemetry = fastest_lap.get_telemetry()

# 6. Buat grid grafik bertumpuk (3 Baris, 1 Kolom) yang berbagi Sumbu X (sharex)
fig, ax = plt.subplots(3, 1, figsize=(12, 8), sharex=True)
fig.suptitle("Analisis Lap Tercepat Max Verstappen - Abu Dhabi 2025", fontsize=14)

# --- Grafik 1: Kecepatan (Speed) ---
ax[0].plot(telemetry['Distance'], telemetry['Speed'], color='#1e41ff', label='VER')
ax[0].set_ylabel('Kecepatan (km/jam)')
ax[0].grid(True, linestyle='--', alpha=0.5)
ax[0].legend(loc='upper right')

# --- Grafik 2: Pedal Gas (Throttle) ---
ax[1].plot(telemetry['Distance'], telemetry['Throttle'], color='#00ff00')
ax[1].set_ylabel('Throttle (%)')
ax[1].set_ylim(-5, 105) # Batas persentase 0-100%
ax[1].grid(True, linestyle='--', alpha=0.5)

# --- Grafik 3: Rem (Brake) ---
# Catatan: Data rem di API publik umumnya berupa nilai Boolean (0 atau 1)
ax[2].plot(telemetry['Distance'], telemetry['Brake'], color='#ff0000')
ax[2].set_ylabel('Brake (On/Off)')
ax[2].set_xlabel('Jarak Lintasan (Meter)')
ax[2].set_ylim(-0.1, 1.1)
ax[2].grid(True, linestyle='--', alpha=0.5)

# Rapikan tata letak agar grafik tidak saling menumpuk
plt.tight_layout()
plt.show()