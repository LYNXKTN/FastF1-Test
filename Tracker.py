import os
import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 1. Setup Cache & Desain Tema Gelap
cache_dir = 'f1_cache'
if not os.path.exists(cache_dir):
    os.makedirs(cache_dir)
fastf1.Cache.enable_cache(cache_dir)
plotting.setup_mpl()

# 2. Muat Sesi Balapan Abu Dhabi 2025
session = fastf1.get_session(2025, 'Abu Dhabi', 'R')
session.load()

# 3. Pilih Pembalap yang Ingin Ditampilkan beserta Warnanya
drivers = {
    'VER': '#1e41ff',  # Red Bull Blue
    'HAM': '#00d2be',  # Mercedes Cyan
    'LEC': '#dc0000'   # Ferrari Red
}

# 4. Ambil data telemetri lap 1 untuk setiap pembalap
telemetry_data = {}
min_length = float('inf')

for driver in drivers:
    # Mengambil lap pertama balapan (Lap nomor 1)
    lap = session.laps.pick_driver(driver).iloc[0] 
    
    # Ambil telemetri (X, Y langsung tersedia otomatis di versi baru)
    tel = lap.get_telemetry()
    telemetry_data[driver] = tel
    
    # Cari durasi data terpendek agar animasi berhenti bersamaan
    if len(tel) < min_length:
        min_length = len(tel)

# 5. Buat Kanvas Lintasan (Gunakan koordinat salah satu pembalap untuk background track)
fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(aspect='equal'))
ax.set_title("GPS Live Tracker (Lap 1) — Abu Dhabi 2025", fontsize=14)

# Gambar garis abu-abu tipis sebagai rute sirkuit dasar
ref_tel = list(telemetry_data.values())[0]
ax.plot(ref_tel['X'], ref_tel['Y'], color='#444444', linewidth=3, zorder=1)

# Siapkan objek titik (Dot) dan teks inisial untuk masing-masing pembalap
dots = {}
texts = {}
for driver, color in drivers.items():
    # Membuat dot kosong yang nanti posisinya di-update oleh animasi
    dots[driver], = ax.plot([], [], marker='o', color=color, markersize=10, zorder=3, label=driver)
    texts[driver] = ax.text(0, 0, driver, color='white', fontsize=9, fontweight='bold', zorder=4)

# Atur batas layar agar pas dengan sirkuit Yas Marina
ax.set_xlim(ref_tel['X'].min() - 800, ref_tel['X'].max() + 800)
ax.set_ylim(ref_tel['Y'].min() - 800, ref_tel['Y'].max() + 800)
ax.axis('off')
ax.legend(loc='upper right')

# 6. Fungsi Update Animasi (Dipanggil berulang kali untuk setiap frame `i`)
def update(i):
    for driver in drivers:
        tel = telemetry_data[driver]
        # Ambil koordinat X dan Y pada index frame saat ini
        x_pos = tel['X'].iloc[i]
        y_pos = tel['Y'].iloc[i]
        
        # Pindahkan titik dan teks pembalap ke koordinat baru
        dots[driver].set_data([x_pos], [y_pos])
        texts[driver].set_position((x_pos + 50, y_pos + 50)) # Beri jarak agar teks tidak menutupi dot
        
    return list(dots.values()) + list(texts.values())

# 7. Jalankan Animasi
# frames: jumlah baris data, interval: jeda antar frame dalam milidetik (makin kecil makin cepat)
ani = animation.FuncAnimation(fig, update, frames=min_length, interval=20, blit=True)

plt.show()