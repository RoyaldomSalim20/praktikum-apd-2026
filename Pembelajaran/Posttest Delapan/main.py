import pembagian
from menu import tampilkan_menu
from tambahkan_data import tambah_data, tambahkan_data
from tampilkan_data import tampilkan_data
from perbarui_data import perbarui_data
from hapus_data import hapus_data
from keluar import keluar_program

def main():
    """Mengatur alur menu dan pemanggilan setiap modul program."""
    print("=" * 55)
    print("     " + pembagian.nama_program)
    print("=" * 55)

    while True:
        tampilkan_menu()

        try:
            pilihan = int(input("Pilih menu: "))

        except ValueError:
            print("Input tidak valid. Menu harus berupa angka 1 sampai 5.")

        else:
            if pilihan == 1:
                tambahkan_data()

            elif pilihan == 2:
                tampilkan_data()

            elif pilihan == 3:
                perbarui_data()

            elif pilihan == 4:
                hapus_data()

            elif pilihan == 5:
                keluar_program()
                break

            else:
                print("Pilihan tidak tersedia. Silakan pilih menu 1 sampai 5.")

        finally:
            print("Pemeriksaan input menu selesai.")

if __name__ == "__main__":
    main()