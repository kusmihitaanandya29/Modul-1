class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    # Method perkenalan diri
    def perkenalan_diri(self):
        return (f"Perkenalkan, saya {self.nama} "
                f"(NIM: {self.nim}), Jurusan {self.jurusan} "
                f"dari {Mahasiswa.universitas}.")

    # Method update IPK
    def update_ipk(self, ipk_baru):
        self.ipk = ipk_baru
        return f"IPK {self.nama} diperbarui menjadi {self.ipk}"

    # Method predikat kelulusan
    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        return "Tidak Lulus"


# ---------------- INSTANSIASI 3 OBJECT ----------------

m1 = Mahasiswa("Ainun Zaila", "202412036", "Teknik Elektro", 2.4)
m2 = Mahasiswa("Kusmi Hita Anandya", "202412056", "Teknik Informatika", 4.0)
m3 = Mahasiswa("Helwina Destiana Putri", "202412034", "Bisnis Digital", 1.8)

# Memanggil semua method
print(m1.perkenalan_diri())
print(m1.update_ipk(2.4))
print(m1.predikat_kelulusan())

print("\n" + m2.perkenalan_diri())
print(m2.update_ipk(4.0))
print(m2.predikat_kelulusan())

print("\n" + m3.perkenalan_diri())
print(m3.update_ipk(1.8))
print(m3.predikat_kelulusan())