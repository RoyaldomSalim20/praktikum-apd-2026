# FITUR PEMINJAMAN, PENGEMBALIAN, DAN RIWAYAT
from data import DATA_BUKU, DATA_PEMINJAMAN


def pinjam_buku(username):
    if not DATA_BUKU:
        print("Belum ada buku dalam koleksi.")
        return

    print("\n--- PEMINJAMAN BUKU ---")
    kode = input("Masukkan kode buku yang ingin dipinjam: ").strip().upper()

    for buku in DATA_BUKU:
        if buku["kode"] == kode:
            if buku["stok"] <= 0:
                print("Stok buku habis.")
                return

            buku["stok"] -= 1
            buku["tersedia"] = buku["stok"] > 0
            nomor = len(DATA_PEMINJAMAN) + 1
            DATA_PEMINJAMAN.append({
                "id": nomor,
                "username": username,
                "kode": kode,
                "judul": buku["judul"],
                "status": "Dipinjam"
            })
            print(f"Buku '{buku['judul']}' berhasil dipinjam. ID transaksi: {nomor}")
            return

    print("Buku dengan kode tersebut tidak ditemukan.")


def kembalikan_buku(username):
    transaksi_aktif = []
    for transaksi in DATA_PEMINJAMAN:
        if transaksi["username"] == username and transaksi["status"] == "Dipinjam":
            transaksi_aktif.append(transaksi)

    if not transaksi_aktif:
        print("Tidak ada buku yang sedang kamu pinjam.")
        return

    print("\n--- PEMINJAMAN AKTIF ---")
    for transaksi in transaksi_aktif:
        print(f"ID: {transaksi['id']} | {transaksi['judul']} | Kode: {transaksi['kode']}")

    try:
        nomor = int(input("Masukkan ID transaksi yang ingin dikembalikan: "))
    except ValueError:
        print("ID transaksi harus berupa angka.")
        return

    for transaksi in DATA_PEMINJAMAN:
        if (transaksi["id"] == nomor and transaksi["username"] == username
                and transaksi["status"] == "Dipinjam"):
            transaksi["status"] = "Dikembalikan"
            for buku in DATA_BUKU:
                if buku["kode"] == transaksi["kode"]:
                    buku["stok"] += 1
                    buku["tersedia"] = True
                    break
            print(f"Buku '{transaksi['judul']}' berhasil dikembalikan.")
            return

    print("ID transaksi tidak ditemukan atau buku sudah dikembalikan.")


def riwayat_peminjaman(username=None):
    print("\n--- RIWAYAT PEMINJAMAN ---")
    ditemukan = False
    for transaksi in DATA_PEMINJAMAN:
        if username is None or transaksi["username"] == username:
            ditemukan = True
            print(
                f"ID: {transaksi['id']} | {transaksi['username']} | "
                f"{transaksi['judul']} | {transaksi['status']}"
            )
    if not ditemukan:
        print("Belum ada riwayat peminjaman.")
