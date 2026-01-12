from datetime import date

# input data
nama = "Pak Nasir"                 # string
tempat = "Jakarta"                # string
tanggal_lahir = date(2001, 1, 1)  # date
alamat = "Jl. Merdeka No. 1"      # string
asal_sekolah = "SMA Negeri 1"     # string
jarak_rumah = 3.5                 # float (km)
pekerjaan_ayah = "Petani"         # string
gaji_ayah = 1000000               # int
pekerjaan_ibu = "Ibu Rumah Tangga"# string
gaji_ibu = 0                      # int

# output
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
