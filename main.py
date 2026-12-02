# PROGRAM UTAMA APLIKASI KOLEKSI BUKU
from akun import login, register
from admin import menu_admin
from user import menu_user


def main():
    while True:
        print("\n=== APLIKASI KOLEKSI BUKU ===")
        print("1. Register")
        print("2. Login")
        print("3. Keluar")
        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            register()
        elif pilihan == "2":
            akun = login()
            if akun is None:
                continue
            if akun["role"] == "admin":
                menu_admin()
            else:
                menu_user(akun["username"])
        elif pilihan == "3":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
