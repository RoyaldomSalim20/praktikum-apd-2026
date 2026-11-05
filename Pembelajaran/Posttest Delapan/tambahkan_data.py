import pembagian

def tambahkan_data():
    tanggal = input("Tanggal: ").strip()
    waktu = input("Waktu: ").strip()
    lokasi = input("Lokasi: ").strip()
    jenis = input("Jenis: ").strip()
    while True:
        try:
            jumlah = int(input("Jumlah: "))
            if jumlah < 0:
                raise ValueError("Jumlah tidak boleh negatif.")
            break
        except ValueError as e:
            print("Input jumlah tidak valid:", e)
            print("Masukkan bilangan bulat 0 atau lebih.")

    Pj = input("PJ: ").strip()

    pembagian.data_takjil[pembagian.counter] = {
        "tanggal": tanggal,
        "waktu": waktu,
        "lokasi": lokasi,
        "jenis": jenis,
        "jumlah": jumlah,
        "pj": Pj
    }

    print("Data No.", pembagian.counter, "berhasil ditambahkan!")
    pembagian.counter += 1