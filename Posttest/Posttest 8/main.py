# =======================================================
# PROGRAM UTAMA PEMBAGIAN TAKJIL - POSTTEST 8
# Jalankan file ini: python main.py
# =======================================================

import data_store
from menu import tampilkan_menu
from tambah_data import tambah_data
from tampilkan_data import tampilkan_data
from perbarui_data import proses_perbarui_data
from hapus_data import proses_hapus_data
from keluar import keluar_program


def main():
    """Mengatur alur menu dan pemanggilan setiap modul program."""
    print("=" * 65)
    print("     " + data_store.nama_program)
    print("=" * 65)

    while True:
        tampilkan_menu()

        try:
            pilihan = int(input("Pilih menu: "))

        except ValueError:
            print("Input tidak valid. Menu harus berupa angka 1 sampai 5.")

        else:
            if pilihan == 1:
                tambah_data()

            elif pilihan == 2:
                tampilkan_data()

            elif pilihan == 3:
                proses_perbarui_data()

            elif pilihan == 4:
                proses_hapus_data()

            elif pilihan == 5:
                keluar_program()
                break

            else:
                print("Pilihan tidak tersedia. Silakan pilih menu 1 sampai 5.")

        finally:
            print("Pemeriksaan input menu selesai.")


if __name__ == "__main__":
    main()
