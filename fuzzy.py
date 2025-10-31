import numpy as np
import matplotlib.pyplot as plt

# Nilai Permintaan dan Persediaan yang baru
permintaan = 1928   # dari rentang <1000-3000>
persediaan = 622    # dari rentang <200-700>

# === FUNGSI KEANGGOTAAN (Versi Baru) ===
def turun(x):
    return max(0, min(1, (3000 - x) / 2000))

def naik(x):
    return max(0, min(1, (x - 1000) / 2000))

def sedikit(x):
    return max(0, min(1, (500 - x) / 300))

def sedang(x):
    if x <= 200:
        return 0
    elif 200 < x < 500:
        return (x - 200) / (500 - 200)
    elif x == 500:
        return 1
    elif 500 < x < 800:
        return (800 - x) / (800 - 500)
    return 0

def banyak(x):
    return max(0, min(1, (x - 500) / 300))

def berkurang(z):
    return max(0, min(1, (7000 - z) / 5000))

def bertambah(z):
    return max(0, min(1, (z - 2000) / 5000))

# === FUZZIFIKASI ===
mu_turun = turun(permintaan)
mu_naik = naik(permintaan)
mu_sedikit = sedikit(persediaan)
mu_sedang = sedang(persediaan)
mu_banyak = banyak(persediaan)

print("=== Fuzzifikasi ===")
print(f"Permintaan = {permintaan}")
print(f"  turun = {mu_turun:.2f}")
print(f"  naik  = {mu_naik:.2f}")
print(f"Persediaan = {persediaan}")
print(f"  sedikit = {mu_sedikit:.2f}")
print(f"  sedang  = {mu_sedang:.2f}")
print(f"  banyak  = {mu_banyak:.2f}")

# === ATURAN FUZZY (6 aturan) ===
r1 = min(mu_turun, mu_banyak)  # TURUN & BANYAK -> BERKURANG
r2 = min(mu_turun, mu_sedang)  # TURUN & SEDANG -> BERKURANG
r3 = min(mu_turun, mu_sedikit)  # TURUN & SEDIKIT -> BERTAMBAH
r4 = min(mu_naik, mu_banyak)  # NAIK & BANYAK -> BERKURANG
r5 = min(mu_naik, mu_sedang)  # NAIK & SEDANG -> BERTAMBAH
r6 = min(mu_naik, mu_sedikit)  # NAIK & SEDIKIT -> BERTAMBAH

print("\n=== Nilai Aturan ===")
print(f"r1 TURUN & BANYAK -> BERKURANG : {r1:.2f}")
print(f"r2 TURUN & SEDANG -> BERKURANG : {r2:.2f}")
print(f"r3 TURUN & SEDIKIT -> BERTAMBAH : {r3:.2f}")
print(f"r4 NAIK & BANYAK -> BERKURANG : {r4:.2f}")
print(f"r5 NAIK & SEDANG -> BERTAMBAH : {r5:.2f}")
print(f"r6 NAIK & SEDIKIT -> BERTAMBAH : {r6:.2f}")

# === AGREGASI OUTPUT ===
z = np.linspace(0, 8000, 8001)
mu_out = np.zeros_like(z)

# Menghitung strength agregasi
berkurang_strength = max(r1, r2, r4)
bertambah_strength = max(r3, r5, r6)

for i, zi in enumerate(z):
    mu_bk = min(berkurang(zi), berkurang_strength)
    mu_bt = min(bertambah(zi), bertambah_strength)
    mu_out[i] = max(mu_bk, mu_bt)

# === DEFUZZIFIKASI (CENTROID) ===
num = np.trapezoid(z * mu_out, z)
den = np.trapezoid(mu_out, z)
hasil = num / den

print("\n=== HASIL AKHIR ===")
print(f"Produksi barang (defuzzifikasi centroid) = {hasil:.2f} kemasan")

# === GRAFIK OUTPUT ===
plt.figure(figsize=(7,4))
plt.plot(z, [berkurang(zi) for zi in z], label='Berkurang')
plt.plot(z, [bertambah(zi) for zi in z], label='Bertambah')
plt.fill_between(z, 0, mu_out, color='gray', alpha=0.3, label='Agregasi')
plt.title(f'Output Produksi (centroid ≈ {hasil:.0f})')
plt.xlabel('Jumlah Produksi')
plt.ylabel('Derajat Keanggotaan')
plt.legend()
plt.savefig("hasil_fuzzy.png")