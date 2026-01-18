from constants import PARKIR_KOSONG, KENDARAAN_TIDAK_ADA

parkir = []

def kendaraan_masuk(plat, merek):
    motor = {
        "plat": plat,
        "merek": merek
    }
    parkir.append(motor)
    return f"Motor {merek} dengan plat {plat} berhasil masuk."

def kendaraan_keluar(plat):
    if not parkir:
        return PARKIR_KOSONG

    for motor in parkir:
        if motor["plat"].lower() == plat.lower():
            parkir.remove(motor)
            return f"Motor {motor['merek']} dengan plat {motor['plat']} keluar parkiran."

    return KENDARAAN_TIDAK_ADA

def lihat_parkir():
    return parkir