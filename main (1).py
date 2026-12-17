
print("PROGRAM KASIR SEDERHANA")

nama = "Ayam"
harga = 50000
jumlah = 2

subtotal = harga * jumlah

if subtotal >= 100000:
    diskon = subtotal * 0.10
else:
    diskon = 0

total = subtotal - diskon

print("Nama barang:", nama)
print("Harga:", harga)
print("Jumlah:", jumlah)
print("Subtotal:", subtotal)
print("Diskon:", int(diskon))
print("Total bayar:", int(total))

