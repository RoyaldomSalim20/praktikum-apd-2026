# =======================================================
# MODUL UNTUK MENGHAPUS DATA TAKJIL
# =======================================================

import data_store
from fungsi import hitung_total_data, hapus_data
from tampilkan_data import tampilkan_data


def proses_hapus_data():
    """Prosedur interaktif untuk menghapus data yang dipilih."""
    print("\n-- HAPUS DATA --")

    if hitung_total_data() == 0:
        print("Data kosong. Tidak ada data yang dapat dihapus.")
        return

    tampilkan_data()

    try:
        nomor = int(input("Masukkan nomor data yang dihapus: "))
    except ValueError:
        print("Nomor harus berupa angka bulat.")
        return

    if nomor not in data_store.data_takjil:
        print("Nomor data tidak ditemukan.")
        return

    konfirmasi = input("Yakin menghapus data ini? (y/n): ").strip().lower()

    if konfirmasi == "y":
        if hapus_data(nomor):
            print("Data berhasil dihapus.")
        else:
            print("Data gagal dihapus karena nomor tidak ditemukan.")
    else:
        print("Penghapusan dibatalkan.")
