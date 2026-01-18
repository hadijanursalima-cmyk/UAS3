from utils import*
from outputs import*
from inputs import*
from services import*
from constants import*

while True:
    clear_screen()
    tampil_menu()
    pilihan = input_menu()

    if pilihan == MENU_MASUK:
        plat = input_plat()
        merek = input_merek()
        tampil_pesan(kendaraan_masuk(plat, merek))

    elif pilihan == MENU_KELUAR:
        tampil_parkir(lihat_parkir())
        plat = input_plat()
        tampil_pesan(kendaraan_keluar(plat))

    elif pilihan == MENU_LIHAT:
        tampil_parkir(lihat_parkir())

    elif pilihan == MENU_EXIT:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")

    input("\nTekan ENTER untuk melanjutkan...")