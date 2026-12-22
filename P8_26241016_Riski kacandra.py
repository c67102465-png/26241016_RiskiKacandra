nama = input("Masukkan Nama Anda:")
nim = input("Masukkan Nim Anda:")
print("============================================")
dua_digit = nim[-2:]
angka=int(dua_digit)
print("Nama:",nama.title())
print("NIM:",nim)
print("Dua Digit Terakhir NIM:",dua_digit)
if angka % 2 == 0:
    print("Jenis Bilangan: Genap")
else:
    print("Jenis Bilangan: Ganjil")
if angka >= 50:
    print("Kategori angka: 50 atau lebih")
else:
    print("Kategori angka: Kurang Dari 50")
    print("Program Selesai")
    print("============================================")