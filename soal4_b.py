
# Antrean Konsultasi Mahasiswa

# 1. Memasukkan data
antrean = ["Fani", "Gilang", "Hana"]; nama_baru = "Indra"; nama_prioritas = "Joko"

# 2. Menambahkan nama di belakang
antrean.append(nama_baru)

# 3. Menambahkan nama prioritas di depan
antrean.insert(0, nama_prioritas)

# 4. Melayani orang pertama
dilayani = antrean.pop(0)

# 5. Menampilkan hasil
print("Nama dilayani :", dilayani)
print("Sisa antrean  :", antrean)
print("Jumlah antrean:", len(antrean))
print("Dua terdepan  :", antrean[:2])