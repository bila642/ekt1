# Contoh Tuple di Python

# Membuat tuple
data_founder = ("Mohan Hazian", "Thanksinsomnia", 2013)

# Menampilkan isi tuple
print("\nData Founder:")
print(f"Nama          : {data_founder[0]}")
print(f"Brand         : {data_founder[1]}")
print(f"Tahun Berdiri : {data_founder[2]}")

# Tuple bersifat immutable (tidak bisa diubah)
try:
    data_founder[0] = "Mohan Hazian"
except TypeError:
    print("\nTuple tidak bisa diubah nilainya!\n")