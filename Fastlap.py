import os
import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import pandas as pd

# 1. Setup Cache & Desain Tema Gelap
cache_dir = 'f1_cache'
if not os.path.exists(cache_dir):
    os.makedirs(cache_dir)
fastf1.Cache.enable_cache(cache_dir)
plotting.setup_mpl()

# 2. Muat Sesi Kualifikasi ('Q') Abu Dhabi 2025
session = fastf1.get_session(2025, 'Abu Dhabi', 'Q')
session.load()

# 3. Pilih Pembalap yang Ingin Ditampilkan beserta Warnanya
drivers = {
    'VER': plotting.get_team_color('Red Bull Racing', session),
    'NOR': plotting.get_team_color('McLaren', session),
    'PIA': '#ff8700'  # Oranye alternatif untuk membedakan sesama McLaren
}

# 4. Ambil data telemetri lap tercepat kualifikasi
raw_telemetry = {}
for driver in drivers:
    lap = session.laps.pick_driver(driver).pick_fastest()
    # Ubah kolom waktu timedelta menjadi total detik sejak awal lap
    tel = lap.get_telemetry()
    tel['Seconds'] = tel['Time'].dt.total_seconds()
    raw_telemetry[driver] = tel

# 5. SINKRONISASI WAKTU (Membuat sumbu waktu Ghost Car yang seragam)
# Kita buat timeline dari 0.0 detik hingga 82.5 detik dengan resolusi tinggi (setiap 0.1 detik)
target_timeline = np.arange(0.0, 82.5, 0.1)

interpolated_data = {}
for driver, tel in raw_telemetry.items():
    # Lakukan interpolasi linear untuk koordinat X dan Y berdasarkan timeline baru
    interp_x = np.interp(target_timeline, tel['Seconds'], tel['X'])
    interp_y = np.interp(target_timeline, tel['Seconds'], tel['Y'])
    interpolated_data[driver] = {'X': interp_x, 'Y': interp_y}

# 6. Buat Kanvas Lintasan (Menggunakan data VER sebagai background circuit)
fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(aspect='equal'))

# Judul Utama dan Sub-judul Waktu (Akan diperbarui secara real-time di dalam animasi)
title_text = ax.text(0.5, 0.95, "", transform=ax.transAxes, ha="center", fontsize=14, fontweight='bold', color='white')
ax.set_title("Qualifying Ghost Car Tracker — Abu Dhabi 2025", fontsize=11, color='gray', pad=20)

# Gambar rute sirkuit dasar (Garis abu-abu)
ref_x = interpolated_data['VER']['X']
ref_y = interpolated_data['VER']['Y']
ax.plot(ref_x, ref_y, color='#333333', linewidth=4, zorder=1)

# Siapkan objek titik (Dot) dan teks inisial pembalap
# Pembalap utama (VER) dibuat pekat, pembalap lain diberikan efek transparansi (alpha) seperti Ghost Car
dots = {}
texts = {}
for driver, color in drivers.items():
    alpha_val = 1.0 if driver == 'VER' else 0.5  # VER menjadi mobil nyata, NOR/PIA menjadi ghost car
    dots[driver], = ax.plot([], [], marker='o', color=color, markersize=11, alpha=alpha_val, zorder=3, label=driver)
    texts[driver] = ax.text(0, 0, driver, color='white', fontsize=8, fontweight='bold', alpha=alpha_val, zorder=4)

# Atur batas koordinat layar agar pas dengan Sirkuit Yas Marina
ax.set_xlim(ref_x.min() - 800, ref_x.max() + 800)
ax.set_ylim(ref_y.min() - 800, ref_y.max() + 800)
ax.axis('off')
ax.legend(loc='upper right')

# 7. Fungsi Update Animasi per-frame (Berjalan per 0.1 detik nyata)
def update(i):
    current_time = target_timeline[i]
    
    # Format waktu ke gaya stopwatch F1 (MM:SS:ms)
    minutes = int(current_time // 60)
    seconds = int(current_time % 60)
    milliseconds = int((current_time % 1) * 1000)
    time_str = f"Lap Time — {minutes:01d}:{seconds:02d}:{milliseconds:03d}"
    title_text.set_text(time_str)
    
    # Perbarui posisi semua tracker
    for driver in drivers:
        x_pos = interpolated_data[driver]['X'][i]
        y_pos = interpolated_data[driver]['Y'][i]
        
        dots[driver].set_data([x_pos], [y_pos])
        texts[driver].set_position((x_pos + 60, y_pos + 60))
        
    return list(dots.values()) + list(texts.values()) + [title_text]

# 8. Jalankan Animasi
# interval=100 karena timeline kita melompat setiap 0.1 detik (100 milidetik)
ani = animation.FuncAnimation(fig, update, frames=len(target_timeline), interval=100, blit=True)

plt.show()