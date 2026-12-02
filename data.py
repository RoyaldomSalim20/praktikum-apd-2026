# Tuple: pilihan kategori tetap yang disediakan aplikasi.
KATEGORI_BUKU = ("Novel", "Pendidikan", "Sejarah", "Teknologi", "Lainnya")

# List: menampung banyak data buku dan transaksi.
DATA_BUKU = []
DATA_PEMINJAMAN = []


def tampilkan_buku():
    """Menampilkan seluruh buku dan mengembalikan list buku."""
    print("\n--- DAFTAR KOLEKSI BUKU ---")
    if len(DATA_BUKU) == 0:
        print("Belum ada buku dalam koleksi.")
        return DATA_BUKU

    for nomor, buku in enumerate(DATA_BUKU, start=1):
        status = "Tersedia" if buku["tersedia"] else "Stok habis"
        print(
            f"{nomor}. {buku['kode']} | {buku['judul']} | {buku['penulis']} | "
            f"{buku['tahun_terbit']} | {buku['kategori']} | "
            f"Rp{buku['harga']:,.2f} | Stok: {buku['stok']} ({status})"
        )
    return DATA_BUKU


def input_angka(pesan, minimum=0):
    """Menerima input bilangan bulat dan memeriksa batas minimum."""
    while True:
        try:
            angka = int(input(pesan))
            if angka >= minimum:
                return angka
            print(f"Angka minimal adalah {minimum}.")
        except ValueError:
            print("Masukkan angka bulat yang benar.")


def input_harga(pesan):
    """Menerima bilangan pecahan (float) untuk nilai/harga buku."""
    while True:
        try:
            harga = float(input(pesan))
            if harga >= 0:
                return harga
            print("Harga tidak boleh negatif.")
        except ValueError:
            print("Masukkan angka yang benar, misalnya 45000 atau 45000.50.")


def pilih_kategori():
    """Memilih kategori berdasarkan tuple KATEGORI_BUKU."""
    print("Pilih kategori buku:")
    for nomor, kategori in enumerate(KATEGORI_BUKU, start=1):
        print(f"{nomor}. {kategori}")
    while True:
        pilihan = input("Nomor kategori: ").strip()
        if pilihan.isdigit():
            nomor = int(pilihan)
            if 1 <= nomor <= len(KATEGORI_BUKU):
                return KATEGORI_BUKU[nomor - 1]
        print("Pilihan kategori tidak tersedia.")


def tambah_buku():
    print("\n--- TAMBAH BUKU ---")
    kode = input("Kode buku: ").strip().upper()
    if kode == "":
        print("Kode buku tidak boleh kosong.")
        return

    for buku in DATA_BUKU:
        if buku["kode"] == kode:
            print("Kode buku sudah digunakan.")
            return

    judul = input("Judul buku: ").strip()
    penulis = input("Penulis: ").strip()
    tahun = input_angka("Tahun terbit: ", 1)
    stok = input_angka("Stok buku: ", 0)
    harga = input_harga("Harga/nilai buku (Rp): ")
    kategori = pilih_kategori()

    if judul == "" or penulis == "":
        print("Judul dan penulis tidak boleh kosong.")
        return

    buku_baru = {
        "kode": kode,
        "judul": judul,
        "penulis": penulis,
        "tahun_terbit": tahun,
        "stok": stok,
        "harga": harga,
        "kategori": kategori,
        "tersedia": stok > 0
    }
    DATA_BUKU.append(buku_baru)
    print(f"Buku '{judul}' berhasil ditambahkan.")


def ubah_buku():
    tampilkan_buku()
    if len(DATA_BUKU) == 0:
        return

    kode = input("Masukkan kode buku yang ingin diubah: ").strip().upper()
    for buku in DATA_BUKU:
        if buku["kode"] == kode:
            print("Kosongkan input jika tidak ingin mengubah data.")
            judul = input(f"Judul baru [{buku['judul']}]: ").strip()
            penulis = input(f"Penulis baru [{buku['penulis']}]: ").strip()
            tahun = input(f"Tahun terbit baru [{buku['tahun_terbit']}]: ").strip()
            stok = input(f"Stok baru [{buku['stok']}]: ").strip()
            harga = input(f"Harga baru [{buku['harga']}]: ").strip()
            kategori = input(f"Kategori baru [{buku['kategori']}]: ").strip()

            if judul:
                buku["judul"] = judul
            if penulis:
                buku["penulis"] = penulis
            if tahun:
                try:
                    tahun_int = int(tahun)
                    if tahun_int > 0:
                        buku["tahun_terbit"] = tahun_int
                    else:
                        print("Tahun harus lebih dari 0. Nilai lama dipertahankan.")
                except ValueError:
                    print("Tahun harus berupa angka. Nilai lama dipertahankan.")
            if stok:
                try:
                    stok_int = int(stok)
                    if stok_int >= 0:
                        buku["stok"] = stok_int
                    else:
                        print("Stok tidak boleh negatif. Nilai lama dipertahankan.")
                except ValueError:
                    print("Stok harus berupa angka. Nilai lama dipertahankan.")
            if harga:
                try:
                    harga_float = float(harga)
                    if harga_float >= 0:
                        buku["harga"] = harga_float
                    else:
                        print("Harga tidak boleh negatif. Nilai lama dipertahankan.")
                except ValueError:
                    print("Harga harus berupa angka. Nilai lama dipertahankan.")
            if kategori:
                daftar_kategori = [item.lower() for item in KATEGORI_BUKU]
                if kategori.lower() in daftar_kategori:
                    posisi = daftar_kategori.index(kategori.lower())
                    buku["kategori"] = KATEGORI_BUKU[posisi]
                else:
                    print("Kategori tidak tersedia. Nilai lama dipertahankan.")

            buku["tersedia"] = buku["stok"] > 0
            print("Data buku berhasil diperbarui.")
            return

    print("Buku dengan kode tersebut tidak ditemukan.")


def hapus_buku():
    tampilkan_buku()
    if len(DATA_BUKU) == 0:
        return

    kode = input("Masukkan kode buku yang ingin dihapus: ").strip().upper()
    for indeks, buku in enumerate(DATA_BUKU):
        if buku["kode"] == kode:
            for transaksi in DATA_PEMINJAMAN:
                if transaksi["kode"] == kode and transaksi["status"] == "Dipinjam":
                    print("Buku masih dipinjam sehingga tidak dapat dihapus.")
                    return
            konfirmasi = input(f"Hapus buku '{buku['judul']}'? (y/n): ").strip().lower()
            if konfirmasi == "y":
                DATA_BUKU.pop(indeks)
                print("Buku berhasil dihapus.")
            else:
                print("Penghapusan dibatalkan.")
            return

    print("Buku dengan kode tersebut tidak ditemukan.")


def laporan_koleksi():
    """Menampilkan ringkasan; set dipakai agar kategori tidak dihitung ganda."""
    kategori_unik = set()
    total_stok = 0
    for buku in DATA_BUKU:
        kategori_unik.add(buku["kategori"])
        total_stok += buku["stok"]

    print("\n--- LAPORAN KOLEKSI ---")
    print("Jumlah judul buku:", len(DATA_BUKU))
    print("Jumlah seluruh stok:", total_stok)
    print("Jumlah kategori unik:", len(kategori_unik))
    print("Kategori:", ", ".join(sorted(kategori_unik)) if kategori_unik else "Belum ada")
