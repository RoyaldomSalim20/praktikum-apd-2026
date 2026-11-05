# =======================================================
# MODUL UNTUK MENAMPILKAN DATA TAKJIL DENGAN PRETTYTABLE
# =======================================================

try:
    from prettytable import PrettyTable
except ModuleNotFoundError as error:
    if error.name == "prettytable":
        raise ModuleNotFoundError(
            "Library PrettyTable belum terpasang. Jalankan perintah:\n"
            "python -m pip install -r requirements.txt"
        ) from error
    raise

import data_store
from fungsi import hitung_total_data, hitung_total_jumlah


def tampilkan_data():
    """Prosedur untuk menampilkan data dan ringkasan menggunakan PrettyTable."""
    print("\n-- DAFTAR DATA TAKJIL --")

    if hitung_total_data() == 0:
        print("Data kosong.")
        return

    tabel = PrettyTable()
    tabel.field_names = [
        "No", "Tanggal", "Waktu", "Lokasi", "Jenis", "Jumlah", "PJ"
    ]

    tabel.align["No"] = "r"
    tabel.align["Tanggal"] = "l"
    tabel.align["Waktu"] = "l"
    tabel.align["Lokasi"] = "l"
    tabel.align["Jenis"] = "l"
    tabel.align["Jumlah"] = "r"
    tabel.align["PJ"] = "l"

    for nomor, data in data_store.data_takjil.items():
        tabel.add_row([
            nomor,
            data["tanggal"],
            data["waktu"],
            data["lokasi"],
            data["jenis"],
            data["jumlah"],
            data["pj"]
        ])

    print(tabel)
    print("Total data         :", hitung_total_data())
    print("Total takjil/porsi :", hitung_total_jumlah())
