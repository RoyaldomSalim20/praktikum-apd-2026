# MENU KHUSUS ADMINISTRATOR
from data import tampilkan_buku, tambah_buku, ubah_buku, hapus_buku, laporan_koleksi
from cari import cari_buku, urutkan_buku
from peminjaman import riwayat_peminjaman


def menu_admin():
    while True:
        print("\n=== MENU ADMIN ===")
        print("1. Tambah Buku")
        print("2. Tampilkan Buku")
        print("3. Ubah Buku")
        print("4. Hapus Buku")
        print("5. Cari Buku")
        print("6. Urutkan Buku")
        print("7. Riwayat Peminjaman")
        print("8. Laporan Koleksi")
        print("9. Logout")
        pilihan = input("Pilih menu (1-9): ").strip()

        if pilihan == "1":
            tambah_buku()
        elif pilihan == "2":
            tampilkan_buku()
        elif pilihan == "3":
            ubah_buku()
        elif pilihan == "4":
            hapus_buku()
        elif pilihan == "5":
            cari_buku()
        elif pilihan == "6":
            urutkan_buku()
        elif pilihan == "7":
            riwayat_peminjaman()
        elif pilihan == "8":
            laporan_koleksi()
        elif pilihan == "9":
            print("Admin logout.")
            break
        else:
            print("Pilihan tidak valid.")
