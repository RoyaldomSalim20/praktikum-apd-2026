# DATA AKUN DAN FUNGSI LOGIN/REGISTER
# Akun disimpan sementara di dictionary selama program berjalan.
akun = {
    "admin": {"password": "admin123", "role": "admin"},
    "user": {"password": "user123", "role": "user"}
}

def register():
    print("\n--- REGISTER PENGGUNA ---")
    username = input("Buat username: ").strip()
    if username == "":
        print("Username tidak boleh kosong.")
        return
    if username in akun:
        print("Username sudah digunakan.")
        return

    password = input("Buat password: ").strip()
    if password == "":
        print("Password tidak boleh kosong.")
        return

    # Pengguna yang mendaftar otomatis memiliki role user.
    akun[username] = {"password": password, "role": "user"}
    print("Registrasi berhasil. Silakan login.")


def login():
    print("\n--- LOGIN ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username in akun and akun[username]["password"] == password:
        print(f"Login berhasil. Selamat datang, {username}!")
        return {"username": username, "role": akun[username]["role"]}

    print("Username atau password salah.")
    return None
