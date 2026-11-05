Takjil = {
    "Penerima" : "Sapri",
    "Nomor" : "005",
    "Jenis" : "Nasi kotak",
    "Pemberi" : "Sadji"
}
Takjil["Alamat"] = "Jalan Jakarta"
Takjil["PJ"] = "Panitia Masjid"

print(Takjil)
Takjil.update({"Pemberi": "Fikri"})
print(len(Takjil))

for i, j in Takjil.items():
    print(f"{i} : {j}")
print(Takjil)

Takjil.pop("PJ")
print(Takjil)