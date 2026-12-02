# MENU KHUSUS PENGGUNA UMUM
from data import tampilkan_buku
from cari import cari_buku
from peminjaman import pinjam_buku, kembalikan_buku, riwayat_peminjaman


def menu_user(username):
    while True:
        print("\n=== MENU PENGGUNA ===")
        print("1. Lihat Buku")
        print("2. Cari Buku")
        print("3. Pinjam Buku")
        print("4. Kembalikan Buku")
        print("5. Riwayat Peminjaman")
        print("6. Logout")
        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            tampilkan_buku()
        elif pilihan == "2":
            cari_buku()
        elif pilihan == "3":
            pinjam_buku(username)
        elif pilihan == "4":
            kembalikan_buku(username)
        elif pilihan == "5":
            riwayat_peminjaman(username)
        elif pilihan == "6":
            print("Pengguna logout.")
            break
        else:
            print("Pilihan tidak valid.")
