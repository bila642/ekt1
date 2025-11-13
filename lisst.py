
cars = ["Porsche", "McLaren", "Civic", "Mazda"]

print("\n=== DATA AWAL ===")
print("Daftar Mobil:", ", ".join(cars))

# Mengakses elemen tertentu
print("\nMobil Pertama:", cars[0])

# Menambah elemen baru
cars.append("GT-R (R34)")
print("\n=== SETELAH MENAMBAH DATA ===")
print("Daftar Mobil:", ", ".join(cars))

# Menghapus elemen
cars.remove("McLaren")
print("\n=== SETELAH MENGHAPUS DATA ===")
print("Daftar Mobil:", ", ".join(cars))

# Menampilkan semua elemen menggunakan looping
print("\n=== MENAMPILKAN SEMUA MOBIL ===")
for i, car in enumerate(cars, start=1):
    print(f"{i}. {car}\n")