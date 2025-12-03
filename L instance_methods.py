class ManajerInventori:
    def __init__(self):
        # inventori dalam format dictionary: {barang: stok}
        self.inventori = {}

    def tambah_barang(self, barang, jumlah=1):
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0."

        if barang in self.inventori:
            self.inventori[barang] += jumlah
        else:
            self.inventori[barang] = jumlah

        return f"Berhasil menambah {jumlah} stok '{barang}'. Total stok: {self.inventori[barang]}"

    def kurangi_barang(self, barang, jumlah=1):
        if barang not in self.inventori:
            return f"Barang '{barang}' tidak ditemukan."
        
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0."

        if jumlah > self.inventori[barang]:
            return f"Stok '{barang}' tidak mencukupi."

        self.inventori[barang] -= jumlah

        if self.inventori[barang] == 0:
            del self.inventori[barang]
            return f"Stok '{barang}' habis dan dihapus dari inventori."

        return f"Berhasil mengurangi {jumlah} stok '{barang}'. Sisa stok: {self.inventori.get(barang, 0)}"

    def lihat_inventori(self):
        if not self.inventori:
            return "Inventori kosong."

        daftar = [f"{barang}: {stok}" for barang, stok in self.inventori.items()]
        return "Daftar Stok Barang:\n" + "\n".join(daftar)


# Testing
inv = ManajerInventori()

print(inv.tambah_barang("Laptop", 5))
print(inv.tambah_barang("Mouse", 10))
print(inv.kurangi_barang("Mouse", 3))
print(inv.kurangi_barang("Laptop", 5))  # habis stok
print(inv.lihat_inventori())