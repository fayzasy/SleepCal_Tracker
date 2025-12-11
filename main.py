# Tugas Besar Mata Kuliah Berfikir Komputasional (WI1102)
# Pembuatan Program Sleep - Cal Tracker
# Kelompok 6 = [Arini Karimatunnikmah, Maharani Puan Satira, Annissa Valiqa Fazni, Fayza Kamilia]
# Dosen Pengampu: Dr. Maya Nabila, S.Si., M.Si. 
# Asisten Pendamping: Matilda Angelina Sumaryo


# import function
from sleeping_tracker import input_data_tidur, analisis_tidur, format_jam_titik_menit
from calorie_tracker import (
    database_makanan,
    input_data_makanan,
    analisis_kalori,
    hitung_kalori_ideal
)

print("\n=======================================================")
print("     SELAMAT DATANG DI PROGRAM SLEEP-CAL TRACKER    ") #header
print("=======================================================\n")

def main():
    jumlah_hari_tidur = 7   # jumlah hari untuk sleep tracker

    # array untuk menyimpan durasi tidur 7 hari dan kalori 1 hari
    history_tidur = []
    history_kalori = None

    # ambil semua data nama makanan + kalorinya
    daftar_nama, daftar_kalori = database_makanan()

    while True:
        print("--------------- MENU ---------------")
        print("1. Sleeping Tracker (7 hari)")
        print("2. Calorie Tracker (1 hari)")
        print("3. Tampilkan History")
        print("4. Exit")
        print("------------------------------------")

        pilih = int(input("Pilih menu: "))
        print()  

        # 1. SLEEP TRACKER
        if pilih == 1:
            history_tidur = input_data_tidur(jumlah_hari_tidur)
            analisis_tidur(history_tidur, jumlah_hari_tidur)

        # 2. CALORIE TRACKER
        elif pilih == 2:
            
            print("======== INPUT DATA PENGGUNA =======")
            while True:
                gender = input("Masukkan gender (L/P): ").strip().upper()
                if gender in ("L", "P"):
                    break
                print("Gender tidak valid! Masukkan hanya L atau P.\n")

            usia = int(input("Masukkan usia (tahun): "))
            berat = float(input("Masukkan berat badan (kg): "))
            tinggi = float(input("Masukkan tinggi badan (cm): "))

            kebutuhan = hitung_kalori_ideal(gender, berat, tinggi, usia)

            if kebutuhan is None:
                print("Terjadi kesalahan saat menghitung kalori.\n")
                continue

            print("\nKebutuhan kalori harian:", int(round(kebutuhan)), "kkal\n")

            history_kalori = input_data_makanan(daftar_nama, daftar_kalori)
            analisis_kalori(history_kalori, kebutuhan)



        # 3. HISTORY
        elif pilih == 3:
            print("============== HISTORY =============")

            print("\n[1] History Tidur (7 hari)")
            if len(history_tidur) == 0:
                print("Belum ada data tidur.")
            else:
                i = 0
                while i < len(history_tidur):
                    print("Hari", i + 1, ":", format_jam_titik_menit(history_tidur[i]), "jam")
                    i = i + 1

            print("\n[2] History Kalori (1 hari)")
            if history_kalori is None:
                print("Belum ada data kalori.")
            else:
                total_history = int(round(history_kalori))
                print("Total kalori:", total_history, "kkal")

            print("====================================\n")

        # 4. EXIT
        elif pilih == 4:
            print("Terima kasih sudah menggunakan program Sleep-cal!\n")
            break

        else:
            print("Pilihan tidak valid!\n")

main()
