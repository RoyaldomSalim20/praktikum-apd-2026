# =======================================================
# MODUL UNTUK MEMPERBARUI DATA TAKJIL
# =======================================================

import data_store
from fungsi import hitung_total_data, perbarui_data
from tampilkan_data import tampilkan_data


def proses_perbarui_data():
    """Prosedur interaktif untuk mengubah data yang dipilih."""
    print("\n-- PERBARUI DATA --")

    if hitung_total_data() == 0:
        print("Data kosong. Tambahkan data terlebih dahulu.")
        return

    tampilkan_data()

    try:
        nomor = int(input("Masukkan nomor data yang diubah: "))
    except ValueError:
        print("Nomor harus berupa angka bulat.")
        return

    if nomor not in data_store.data_takjil:
        print("Nomor data tidak ditemukan.")
        return

    data_lama = data_store.data_takjil[nomor]
    perubahan = {}
    daftar_kolom = [
        ("tanggal", "Tanggal"),
        ("waktu", "Waktu"),
        ("lokasi", "Lokasi"),
        ("jenis", "Jenis"),
        ("jumlah", "Jumlah"),
        ("pj", "PJ")
    ]

    print("Tekan Enter jika nilai tidak ingin diubah.")

    for kolom, label in daftar_kolom:
        nilai_baru = input(
            f"{label} baru [{data_lama[kolom]}]: "
        ).strip()

        if nilai_baru == "":
            continue

        if kolom == "jumlah":
            try:
                jumlah_baru = int(nilai_baru)
                if jumlah_baru < 0:
                    raise ValueError("Jumlah tidak boleh negatif.")
            except ValueError as error:
                print("Jumlah tidak diubah:", error)
                continue

            perubahan[kolom] = jumlah_baru
        else:
            perubahan[kolom] = nilai_baru

    if perubahan:
        if perbarui_data(nomor, perubahan):
            print("Data berhasil diperbarui.")
            print("Data terbaru:", data_store.data_takjil[nomor])
        else:
            print("Data gagal diperbarui karena nomor tidak ditemukan.")
    else:
        print("Tidak ada perubahan yang dilakukan.")
