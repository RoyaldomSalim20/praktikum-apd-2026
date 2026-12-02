# FITUR PENCARIAN DAN PENGURUTAN BUKU
from data import DATA_BUKU


def cari_buku():
    kata = input("Masukkan kata kunci (kode, judul, atau penulis): ").strip().lower()
    hasil = []

    for buku in DATA_BUKU:
        if (kata in buku["kode"].lower()
                or kata in buku["judul"].lower()
                or kata in buku["penulis"].lower()):
            hasil.append(buku)

    if hasil:
        print("\n--- HASIL PENCARIAN ---")
        for buku in hasil:
            print(f"{buku['kode']} | {buku['judul']} | {buku['penulis']} | Stok: {buku['stok']}")
    else:
        print("Buku tidak ditemukan.")
    return hasil


def urutkan_buku():
    if not DATA_BUKU:
        print("Belum ada buku untuk diurutkan.")
        return

    print("1. Urutkan berdasarkan judul (A-Z)")
    print("2. Urutkan berdasarkan tahun terbit (lama ke baru)")
    pilihan = input("Pilih pengurutan: ").strip()

    if pilihan == "1":
        hasil = sorted(DATA_BUKU, key=lambda buku: buku["judul"].lower())
    elif pilihan == "2":
        hasil = sorted(DATA_BUKU, key=lambda buku: buku["tahun_terbit"])
    else:
        print("Pilihan tidak valid.")
        return

    print("\n--- HASIL PENGURUTAN ---")
    for buku in hasil:
        print(f"{buku['judul']} | {buku['penulis']} | {buku['tahun_terbit']}")
