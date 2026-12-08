
# Rekap Nilai Praktikum

# 1. Memasukkan data
data = [("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)]

# 2. Menghitung total
total = 0

# 3. Memproses data menggunakan loop
for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir

    # 4. Menampilkan nilai
    print(f"{nama:<10} {tugas:>8.2f} {kuis:>8.2f} {akhir:>10.2f}")

# 5. Menghitung rata-rata
rata = total / len(data)

# 6. Menampilkan rata-rata
print("--------------------------------------")
print(f"Rata-rata nilai akhir: {rata:.2f}")