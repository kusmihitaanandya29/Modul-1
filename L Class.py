class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def perkenalan(self):
        return f"Halo, saya Dosen bernama {self.nama} dengan NIDN {self.nidn}"

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"{self.nama} sedang mengajar mata kuliah {mata_kuliah}"


# Instansiasi 2 object dosen
dosen1 = Dosen("Rachmah Agus Putri", "123456")
dosen2 = Dosen("Rianindya Chandra Hardika", "654321")

# Pemanggilan method untuk object pertama
print(dosen1.perkenalan())
print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))

# Pemanggilan method untuk object kedua
print(dosen2.perkenalan())
print(dosen2.ajar_mata_kuliah("Pemikiran Desain"))