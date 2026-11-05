# =======================================================
# MODUL UNTUK MENAMBAHKAN DATA TAKJIL
# =======================================================

import data_store


def tambah_data():
    """Prosedur untuk meminta input dan menyimpan data baru."""
    print("\n-- TAMBAH DATA BARU --")

    tanggal = input("Tanggal : ").strip()
    waktu = input("Waktu   : ").strip()
    lokasi = input("Lokasi  : ").strip()
    jenis = input("Jenis   : ").strip()

    # Error Handling: jumlah harus bilangan bulat dan tidak negatif.
    while True:
        try:
            jumlah = int(input("Jumlah  : "))
            if jumlah < 0:
                raise ValueError("Jumlah tidak boleh negatif.")

        except ValueError as error:
            print("Input jumlah tidak valid:", error)
            print("Masukkan bilangan bulat 0 atau lebih.")

        else:
            print("Jumlah berhasil divalidasi.")
            break

    pj = input("PJ      : ").strip()

    data_store.data_takjil[data_store.counter] = {
        "tanggal": tanggal,
        "waktu": waktu,
        "lokasi": lokasi,
        "jenis": jenis,
        "jumlah": jumlah,
        "pj": pj
    }

    print("Data No.", data_store.counter, "berhasil ditambahkan!")
    data_store.counter += 1
