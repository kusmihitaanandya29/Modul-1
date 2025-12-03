class Kendaraan:
    # Class attribute
    bahan_bakar = "Bensin"

    # Constructor
    def __init__(self, merk, warna, tahun):
        # Instance attributes
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"Kendaraan {self.merk} warna {self.warna} ({self.tahun})"


# Instansiasi object
mobil1 = Kendaraan("Toyota Avanza", "Putih", 2020)
motor1 = Kendaraan("Honda Beat", "Hitam", 2022)

# Output instance attribute
print(mobil1.info_kendaraan())
print(motor1.info_kendaraan())

# Demonstrasi perbedaan instance attribute vs class attribute
print(f"Bahan bakar mobil1: {mobil1.bahan_bakar}")
print(f"Bahan bakar motor1: {motor1.bahan_bakar}")

# Mengakses class attribute langsung dari class
print(f"Jenis Bahan Bakar (Class): {Kendaraan.bahan_bakar}")