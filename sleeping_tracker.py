import random

#database seluruh kesimpulan
def database_pesan_tidur():
    pesan_tidur_kurang = [
        "Apakah Anda tahu? Kurang tidur menyebabkan fungsi otak menurun! Jagalah jadwal tidur Anda!",
        "Selalu mental breakdown 24/7? Mungkin karena Anda kurang tidur! Seimbangkan jadwal tidur dan akademik Anda!",
        "Pengen diet tapi begadang mulu? Pantes gagal diet terus! Kurang tidur bisa bikin berat badan naik drastis, lho! Tipsnya, jangan konsumsi makanan berat sebelum tidur!",
        "Jalanan Jatinangor sudah cukup berbahaya! Jangan asal-asalan berkendara karena kurang tidur! Tips dari kami: Jaga rutinitas tidurmu biar tetap fokus!",
        "Mudah lupa? Kurang tidur membuat fungsi otak tidak optimal, biasakan olahraga rutin agar tidur lebih nyenyak!"
    ]

    pesan_tidur_lebih = [
        "Mahasiswa ITB memang kurang tidur, tapi kelebihan tidur juga gak baik! Coba mulai buat jadwal tidur agar jam tidur ideal!",
        "Sakit punggung setelah bangun? Tidur berlebihan bisa menyebabkan otot kurang aktif, cobalah rutin olahraga untuk menstabilkan pola tidurmu! ",
        "Berat badan makin naik, padahal udah kurang-kurangin makan. Tidur berlebihan bisa menyebabkan obesitas! Makannya hindari konsumsi kafein agar pola tidur lebih teratur!",
        "Mood gak teratur dan rasanya mager terus? Itu bisa terjadi karena tidur terlalu lama berhubungan dengan kesehatan mental. Atur kembali durasi tidur agar tetap seimbang dan sehat!",
        "Pulang-pulang kuliah langsung tidur itu boleh, tapi jangan sampai kalian kebablasan dan tidur berlebihan! Batasi jam tidur siang agar kamu tidak begadang malamnya! "
    ]

    pesan_tidur_ideal = [
        "Salut! Jam tidurmu sudah ideal, tandanya kamu benar-benar menghargai dirimu sendiri!",
        "Pola tidurmu sudah seimbang, lanjutkan terus ya.",
        "Durasi tidurmu pas, badanmu pasti lebih segar.",
        "Tidurmu sudah cukup, tinggal dijaga konsistensinya.",
        "Jam tidur kamu ideal, kesehatanmu bakal kebantu banget."
    ]

    solusi_tidur_kurang = [
        "Menjaga rutinitas tidur yang konsisten (jam tidur dan bangun tetap setiap hari).",
        "Mengatur jadwal tidur yang cukup agar tubuh punya waktu pemulihan yang optimal.",
        "Meminimalkan paparan cahaya terang dan perangkat elektronik (HP/laptop) sebelum tidur.",
        "Menghindari konsumsi makanan berat sebelum tidur supaya tubuh lebih rileks dan tidak begah.",
        "Melakukan aktivitas fisik secara teratur untuk membantu kualitas tidur jadi lebih baik."
    ]

    solusi_tidur_lebih = [
        "Membuat jadwal tidur yang teratur agar tubuh tidak oversleep dan ritme tidur stabil.",
        "Olahraga secara rutin untuk meningkatkan energi, terutama di pagi hari.",
        "Menghindari kafein dan alkohol di sore–malam hari; minuman berkafein (kopi/teh/energi drink) bisa mengganggu pola tidur dan membuat tidur jadi tidak teratur sehingga malah kebablasan di pagi hari.",
        "Membatasi jam tidur siang supaya tidak mengganggu tidur malam dan tidak kebablasan.",
        "Menciptakan suasana tidur yang nyaman (rapi, tenang, suhu pas) agar tidur tetap berkualitas tanpa berlebihan."
    ]

    return (
        pesan_tidur_kurang,
        pesan_tidur_lebih,
        pesan_tidur_ideal,
        solusi_tidur_kurang,
        solusi_tidur_lebih
    )

#konversi jam ke desimal
def konversi_jam(jam_str):
    if "." in jam_str:
        bagian = jam_str.split(".")
        if len(bagian) != 2:
            return None

        jam = int(bagian[0])
        menit = int(bagian[1])

        if jam == 24 and menit == 0:
            return 0.0

        if jam < 0 or jam > 23 or menit < 0 or menit > 59:
            return None

        return jam + (menit / 60)

    jam = int(jam_str)
    if jam == 24:
        return 0.0
    if jam < 0 or jam > 23:
        return None

    return float(jam)

#menghitung lama tidur
def hitung_lama_tidur(jam_tidur, jam_bangun):
    if jam_bangun < jam_tidur:
        return (24 - jam_tidur) + jam_bangun
    return jam_bangun - jam_tidur

#Mengonversi jam desimal menjadi string format "HH.MM" (jam dan menit)
def format_jam_titik_menit(jam_desimal):
    jam = int(jam_desimal)
    menit = int(round((jam_desimal - jam) * 60))

    if menit == 60:
        jam += 1
        menit = 0

    return str(jam) + "." + str(menit).zfill(2) #zfill buat kasi 0 didepan angka

# Menginput jam tidur dan bangun selama 7 hari
def input_data_tidur(jumlah_hari):
    print("========= INPUT JAM TIDUR ==========")
    print("Format: 23.30 = 23 jam 30 menit")
    print("Valid : 0.00–23.59 (24.00 dianggap 0.00)\n")

    data_tidur = [0.0] * jumlah_hari

    i = 0
    while i < jumlah_hari:
        print("Hari ke-", i + 1)

        while True:
            jam_tidur_str = input("  Jam tidur  : ")
            jam_tidur = konversi_jam(jam_tidur_str)
            if jam_tidur is None:
                print("  Jam tidak valid, ulangi ya.")
            else:
                break

        while True:
            jam_bangun_str = input("  Jam bangun : ")
            jam_bangun = konversi_jam(jam_bangun_str)
            if jam_bangun is None:
                print("  Jam tidak valid, ulangi ya.")
            else:
                break

        durasi = hitung_lama_tidur(jam_tidur, jam_bangun)
        data_tidur[i] = durasi

        print()  
        i = i + 1

    return data_tidur #mengembalikan daftar durasi tidur

#Menganalisis data tidur dan menampilkan pesan + solusi random
def analisis_tidur(data_tidur, jumlah_hari):
    (pesan_tidur_kurang,
     pesan_tidur_lebih,
     pesan_tidur_ideal,
     solusi_tidur_kurang,
     solusi_tidur_lebih) = database_pesan_tidur()

    total = 0
    i = 0
    while i < jumlah_hari:
        total = total + data_tidur[i]
        i = i + 1

    rata = total / jumlah_hari

    tampil = [format_jam_titik_menit(x) for x in data_tidur]
    print("====== ANALISIS TIDUR", jumlah_hari, "HARI ======")
    print("Data tidur per hari :", "[" + ", ".join(tampil) + "]")
    print("Rata-rata tidur     :", format_jam_titik_menit(rata), "jam")

   #menampilkan pesan + solusi random

    if rata < 7:
        print("\nKategori   : Kurang tidur")
        print("Pesan      :", random.choice(pesan_tidur_kurang))
        print("Solusi     :", random.choice(solusi_tidur_kurang))

    elif rata > 9:
        print("\nKategori   : Kelebihan tidur")
        print("Pesan      :", random.choice(pesan_tidur_lebih))
        print("Solusi     :", random.choice(solusi_tidur_lebih))

    else:
        print("\nKategori   : Ideal")
        print("Pesan      :", random.choice(pesan_tidur_ideal))

    print("====================================\n")
    
