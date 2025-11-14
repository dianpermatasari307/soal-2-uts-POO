# ====== Class Meja ======
class Meja:
    def __init__(self, nomor, kapasitas):
        self.nomorMeja = nomor
        self.kapasitas = kapasitas
        self.status = "Tersedia"

    def cekStatus(self):
        print(f"Meja {self.nomorMeja} (kapasitas {self.kapasitas}) -> {self.status}")


# ====== Class Pelanggan ======
class Pelanggan:
    def __init__(self, nama, nomorHP):
        self.nama = nama
        self.nomorHP = nomorHP

    def pesanMeja(self, restoran, nomorMeja, waktu):
        meja = restoran.cariMejaTersedia(nomorMeja)
        if meja:
            reservasi = Reservasi(len(restoran.daftarReservasi) + 1, waktu, meja, self)
            restoran.daftarReservasi.append(reservasi)
            meja.status = "Dipesan"
            print(f"{self.nama} berhasil memesan meja {meja.nomorMeja} untuk jam {waktu}.")
            return reservasi
        else:
            print(f"❌ Meja {nomorMeja} tidak tersedia.")
            return None


# ====== Class Reservasi ======
class Reservasi:
    def __init__(self, idReservasi, waktu, meja, pelanggan):
        self.idReservasi = idReservasi
        self.waktu = waktu
        self.meja = meja
        self.pelanggan = pelanggan
        self.konfirmasiStatus = False

    def konfirmasi(self):
        self.konfirmasiStatus = True
        print(f"✅ Reservasi #{self.idReservasi} dikonfirmasi untuk {self.pelanggan.nama} pada jam {self.waktu}.")

    def batalkan(self):
        self.meja.status = "Tersedia"
        print(f"❌ Reservasi #{self.idReservasi} oleh {self.pelanggan.nama} dibatalkan.")


# ====== Class Restoran ======
class Restoran:
    def __init__(self, namaRestoran):
        self.namaRestoran = namaRestoran
        self.daftarMeja = []
        self.daftarReservasi = []

    def tambahMeja(self, meja):
        self.daftarMeja.append(meja)

    def cariMejaTersedia(self, nomor):
        for meja in self.daftarMeja:
            if meja.nomorMeja == nomor and meja.status == "Tersedia":
                return meja
        return None

