from datetime import date

# input data dari keyboard
nama = input("Masukkan Nama: ")
tempat = input("Masukkan Tempat Lahir: ")

# input tanggal lahir
tahun = int(input("Masukkan Tahun Lahir: "))
bulan = int(input("Masukkan Bulan Lahir: "))
hari = int(input("Masukkan Hari Lahir: "))
tanggal_lahir = date(tahun, bulan, hari)

alamat = input("Masukkan Alamat: ")
asal_sekolah = input("Masukkan Asal Sekolah: ")

jarak_rumah = float(input("Masukkan Jarak Rumah ke Sekolah (km): "))

pekerjaan_ayah = input("Masukkan Pekerjaan Ayah: ")
gaji_ayah = int(input("Masukkan Gaji Ayah: "))

pekerjaan_ibu = input("Masukkan Pekerjaan Ibu: ")
gaji_ibu = int(input("Masukkan Gaji Ibu: "))


print("\n=== DATA SISWA ===")
print("Nama                  :", nama, ", type =", type(nama))
print("Tempat                :", tempat, ", type =", type(tempat))
print("Tanggal Lahir         :", tanggal_lahir, ", type =", type(tanggal_lahir))
print("Alamat                :", alamat, ", type =", type(alamat))
print("Asal Sekolah          :", asal_sekolah, ", type =", type(asal_sekolah))
print("Jarak Rumah ke Sekolah:", jarak_rumah, ", type =", type(jarak_rumah))
print("Pekerjaan Ayah        :", pekerjaan_ayah, ", type =", type(pekerjaan_ayah))
print("Gaji Orang Ayah       :", gaji_ayah, ", type =", type(gaji_ayah))
print("Pekerjaan Ibu         :", pekerjaan_ibu, ", type =", type(pekerjaan_ibu))
print("Gaji Ibu              :", gaji_ibu, ", type =", type(gaji_ibu))
