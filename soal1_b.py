
# Program Kartu Peserta Praktikum

# 1. Mulai
print("=== KARTU PESERTA PRAKTIKUM ===")

# 2. Masukan data
nama = " budi santoso "; nim = "024012"; kelas = " sti-b "

# 3. Membersihkan data
nama = nama.strip().title()
kelas = kelas.strip().upper()

# 4. Membuat kode peserta
kode = kelas + "-" + nim[-3:]

# 5. Menampilkan hasil
print("\n=== HASIL KARTU PESERTA ===")
print("Nama         :", nama)
print("NIM          :", nim)
print("Kelas        :", kelas)
print("Kode Peserta :", kode)

# 6. Selesai
print("\nProgram selesai.")