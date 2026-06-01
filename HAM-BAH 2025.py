import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt

# 1. Aktifkan cache agar proses download data jauh lebih cepat di percobaan berikutnya
# Folder 'f1_cache' akan otomatis dibuat di direktori yang sama dengan skrip Anda
fastf1.Cache.enable_cache('f1_cache')

# 2. Ambil sesi balapan (Tahun, Nama GP, Kode Sesi)
# 'R' berarti Race (Balapan Utama)
session = fastf1.get_session(2025, 'Bahrain', 'R')
session.load()

# 3. Ambil lap tercepat dari pembalap pilihan Anda (contoh: 'HAM')
ham_laps = session.laps.pick_driver('HAM')
fastest_lap = ham_laps.pick_fastest()

# 4. Ambil data telemetri dari lap tercepat tersebut
telemetry = fastest_lap.get_telemetry()

# 5. Konfigurasi visualisasi bawaan dari FastF1 (membuat tema gelap otomatis)
plotting.setup_mpl()

# 6. Buat grafik Telemetri (Jarak vs Kecepatan)
fig, ax = plt.subplots(figsize=(10, 5))

# Plot data: Jarak di sumbu X, Kecepatan di sumbu Y
ax.plot(telemetry['Distance'], telemetry['Speed'], label='HAM', color='cyan')

# Atur Judul dan Label Grafik
ax.set_title("Telemetri Kecepatan Lap Tercepat Lewis Hamilton - Bahrain 2025")
ax.set_xlabel("Jarak (Meter)")
ax.set_ylabel("Kecepatan (Km/Jam)")
ax.legend()
ax.grid(True, linestyle='--', alpha=0.5)

# Tampilkan grafik di layar
plt.show()