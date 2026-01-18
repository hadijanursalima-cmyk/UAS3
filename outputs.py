def tampil_menu():
    print("1. Kendaraan Masuk")
    print("2. Kendaraan Keluar")
    print("3. Lihat Parkir")
    print("4. Keluar")

def tampil_pesan(pesan):
    print(pesan)

def tampil_parkir(data):
    if not data:
        print("Parkiran masih kosong.")
    else:
        print("Daftar Kendaraan Parkir:")
        for i, motor in enumerate(data, start=1):
            print(f"{i}. Plat: {motor['plat']} | Merek: {motor['merek']}")