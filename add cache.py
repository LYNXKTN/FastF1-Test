import os
import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt

# Nama folder cache yang diinginkan
cache_dir = 'f1_cache'

# Buat folder jika belum ada
if not os.path.exists(cache_dir):
    os.makedirs(cache_dir)

# Sekarang aktifkan cache dengan aman
fastf1.Cache.enable_cache(cache_dir)

# ... (sisa kode Anda ke bawah tetap sama)