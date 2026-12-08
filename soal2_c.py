
# Nota Pembelian Paket

# 1. Masukan data
produk = ("Paket Sensor", 37500.50); jumlah = 4

# 2. Menghitung subtotal
subtotal = produk[1] * jumlah

# 3. Menghitung diskon
if subtotal >= 37500.50:
    diskon = 0.10 * subtotal
else:
    diskon = 0

# 4. Menghitung bayar
bayar = subtotal - diskon

# 5. Menampilkan nota
print("\n=== NOTA PEMBELIAN ===")
print(f"Nama Paket : {produk[0]:<15}")
print(f"Jumlah     : {jumlah:>10}")
print(f"Harga      : Rp {produk[1]:>10,.2f}")
print(f"Subtotal   : Rp {subtotal:>10,.2f}")
print(f"Diskon     : Rp {diskon:>10,.2f}")
print(f"Bayar      : Rp {bayar:>10,.2f}")