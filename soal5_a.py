
# Arsip Peserta Praktikum

# 1. Memasukkan data
peserta_awal = ["Eko", "Fani", "Gilang"]; peserta_baru = "Hana"

# 2. Menulis nama awal
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# 3. Menambahkan nama baru
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# 4. Membaca isi file
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

# 5. Menampilkan hasil
print("=== DAFTAR PESERTA ===")
print(isi)