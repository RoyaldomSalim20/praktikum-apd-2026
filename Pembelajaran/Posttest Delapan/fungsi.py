import pembagian

def hitung_total_data():
    """Mengembalikan jumlah data takjil yang tersimpan."""
    return len(pembagian.data_takjil)

def hitung_total_jumlah():
    """Mengembalikan total jumlah/porsi dari seluruh data."""
    total = 0

    for data in pembagian.data_takjil.values():
        total += data["jumlah"]

    return total