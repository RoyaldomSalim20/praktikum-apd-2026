# =======================================================
# KUMPULAN FUNGSI PROGRAM PEMBAGIAN TAKJIL
# Fungsi menggunakan return untuk mengembalikan nilai.
# =======================================================

import data_store


# -------------------------------------------------------
# 2 FUNGSI TANPA PARAMETER
# -------------------------------------------------------
def hitung_total_data():
    """Mengembalikan jumlah data takjil yang tersimpan."""
    return len(data_store.data_takjil)


def hitung_total_jumlah():
    """Mengembalikan total jumlah/porsi dari seluruh data."""
    total = 0

    for data in data_store.data_takjil.values():
        total += data["jumlah"]

    return total


# -------------------------------------------------------
# 2 FUNGSI DENGAN PARAMETER
# -------------------------------------------------------
def perbarui_data(nomor, perubahan):
    """Memperbarui data berdasarkan nomor dan dictionary perubahan."""
    if nomor not in data_store.data_takjil:
        return False

    kolom_valid = ("tanggal", "waktu", "lokasi", "jenis", "jumlah", "pj")

    for kolom, nilai in perubahan.items():
        if kolom in kolom_valid:
            data_store.data_takjil[nomor][kolom] = nilai

    return True


def hapus_data(nomor):
    """Menghapus data berdasarkan nomor; True jika berhasil."""
    if nomor in data_store.data_takjil:
        del data_store.data_takjil[nomor]
        return True

    return False
