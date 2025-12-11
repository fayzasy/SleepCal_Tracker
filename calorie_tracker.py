import random


#kalori ideal based on BMR 2 gender
def hitung_kalori_ideal(gender, berat, tinggi, usia):
    g = gender.strip().upper()

    if g == "L":
        # laki-laki
        bmr = 66.5 + (13.7 * berat) + (5 * tinggi) - (6.8 * usia)
    elif g == "P":
        # perempuan
        bmr = 655 + (9.6 * berat) + (1.8 * tinggi) - (4.7 * usia)
    else:
        print("Gender tidak valid! Masukkan hanya L atau P.")
        return 0

    kebutuhan_harian = bmr * 1.55
    return kebutuhan_harian

# Menginput makanan (sarapan, siang, malam) dan menghitung total kalori harian
def input_data_makanan(daftar_nama, daftar_kalori):
    daftar_waktu = ["sarapan", "siang", "malam"]
    total = 0

    w = 0
    while w < 3:
        teks = input("Masukkan makanan " + daftar_waktu[w] + " (pisah koma): ")
        daftar = teks.split(",")

        j = 0
        while j < len(daftar):
            nama_makanan = daftar[j].strip().lower()
            if nama_makanan != "":
                kal = cari_kalori(nama_makanan, daftar_nama, daftar_kalori)
                if kal == -1:
                    print("Makanan tidak ada di database:", nama_makanan)
                    kal = float(input("Masukkan kalorinya (kkal): "))
                total = total + kal
            j = j + 1

        w = w + 1

    return total

#database sekitar 40 jenis makanan
def database_makanan():
    nama = [
        "nasi putih",
        "nasi uduk",
        "mie goreng",
        "nasi goreng",
        "lontong",
        "bubur",
        "roti tawar",
        "kentang rebus",
        "nasi merah",
        "telur rebus",
        "telur dadar",
        "tempe goreng",
        "tahu goreng",
        "ayam bakar",
        "rendang",
        "sate ayam",
        "ayam goreng",
        "sayur asem",
        "sayur lodeh",
        "gado-gado",
        "ketoprak",
        "soto ayam",
        "tongseng",
        "burger",
        "udang goreng",
        "gulai cumi",
        "mie instan",
        "bihun goreng",
        "bubur ayam",
        "bubur sumsum",
        "kentang goreng",
        "telur asin",
        "bebek goreng",
        "ikan kembung",
        "lele goreng",
        "udang goreng tepung",
        "bakso sapi",
        "chicken nugget",
        "tumis kangkung",
        "perkedel kentang"
    ]

    kalori = [
        175,     # nasi putih (100 g)
        506,     # nasi uduk (200 g)
        321,     # mie goreng (200 g)
        267,     # nasi goreng (100 g)
        38,      # lontong (200 g)
        165,     # bubur (200 g)
        128,     # roti tawar (50 g)
        166,     # kentang rebus (200 g)
        110,     # nasi merah (100 g)
        97,      # telur rebus (60 g)
        188,     # telur dadar (75 g)
        118,     # tempe goreng (50 g)
        111,     # tahu goreng (100 g)
        129.4,   # ayam bakar (100 g)
        285.5,   # rendang (75 g)
        466,     # sate ayam (100 g)
        358.8,   # ayam goreng (75 g)
        88,      # sayur asem (100 g)
        61,      # sayur lodeh (100 g)
        295,     # gado-gado (150 g)
        153,     # ketoprak (150 g)
        101,     # soto ayam (100 g)
        331,     # tongseng (120 g)
        257,     # burger (125 g)
        68.25,   # udang goreng (80 g)
        183,     # gulai cumi (100 g)
        168,     # mie instan (50 g)
        296,     # bihun goreng (150 g)
        165,     # bubur ayam (200 g)
        178,     # bubur sumsum (100 g)
        221.1,   # kentang goreng (150 g)
        138,     # telur asin (75 g)
        286,     # bebek goreng (100 g)
        167,     # ikan kembung (100 g)
        105,     # lele goreng (100 g)
        150,     # udang goreng tepung (100 g)
        202,     # bakso sapi (100 g)
        297,     # chicken nugget (100 g)
        155,     # tumis kangkung (85 g)
        117      # perkedel kentang (75 g)
    ]

    return nama, kalori

#cari kalori berdasar dari input user
def cari_kalori(makanan, daftar_nama, daftar_kalori):
    makanan = makanan.strip().lower()
    i = 0
    while i < len(daftar_nama):
        if makanan == daftar_nama[i]:
            return daftar_kalori[i]
        i = i + 1
    return -1

# Database pesan dan solusi terkait
def database_pesan_kalori():
    pesan_makan_kurang = [
        "Kebutuhan kalori kamu kurang! Efeknya kamu bakal gampang lemas. Inget masih ada kuis, praktikum, proyek, dan ujian yang harus dihadapi.",
        "Gimana mau belajar kalau pusing dan susah konsentrasi gara-gara kurang kalori. Gimana mau masuk jurusan impian coba?!",
        "Mungkin hari ini belum terasa, tapi kekuatan fisik kamu akan menurun setiap kali asupan kalori kamu kurang dari kebutuhan harian.",
        "Makan yang teratur dong! Kalau anak rantau kaya kamu sakit siapa yang rawat? Faktanya kekurangan asupan kalori membuat imunitas menurun.",
        "Kalau mood kamu lagi jelek, bukan salah siapa pun. Mungkin kamu lagi kekurangan asupan kalori. Jangan lupa makan ya sayang"
    ]

    pesan_makan_ideal = [
        "Kebutuhan kalori kamu sudah terpenuhi nih, pertahankan ya!",
        "Asupan kamu sudah seimbang, pertahankan ya!",
        "Kalorimu sudah sesuai kebutuhan harian.",
        "Pola makanmu hari ini oke banget, lanjutkan!",
        "Nutrisi kamu pas, tubuhmu pasti lebih bertenaga!"
    ]

    pesan_makan_lebih = [
        "Wahh asupan kalori kamu berlebihan nih! Besok olahraga ya! Ntar kalau obesitas crush fineshyt lu ilfeel",
        "Hari ini asupan kalori kamu berlebih, kasian deh jantung kamu jadi harus kerja ekstra. Hal ini bisa meningkatkan risiko penyakit jantung loh, dijaga ya makannya!",
        "Cukup kamu aja yang terlalu manis darahmu jangan! Kalori yang berlebih ini bisa memicu diabetes, jadi atur lagi pola makan kamu ya!",
        "Gimana nggak jadi remaja jompo kalau asupan kalori kamu kelebihan tiap hari. Kelebihan kalori terus-menerus bisa bikin masalah pada persendian seperti osteoartritis dan nyeri kronis.",
        "Meski kamu over-fueled kalori, berat badan berlebih justru bikin kamu gampang lelah dan susah tidur. Seimbangkan asupan kalorimu dengan aktivitas yah."
    ]

    solusi_makan_kurang = [
        "Mengatur pola makan terencana: sarapan, makan siang, makan malam, dan camilan sesuai jadwal.",
        "Atur pilihan menu sesuai kebutuhan kalori harian agar asupan tidak kurang dari target.",
        "Tambahkan camilan tinggi serat dan bernutrisi seperti smoothie, buah + yogurt, kacang-kacangan, atau alpukat.",
        "Tambahkan porsi makan secara bertahap supaya tubuh tidak kaget dan pencernaan tetap nyaman.",
        "Perbanyak makanan bernutrisi (sayuran hijau, buah-buahan, protein nabati) agar kalori tercukupi dengan kualitas gizi yang baik."
    ]

    solusi_makan_lebih = [
        "Hitung total kalori dari semua makanan yang dikonsumsi agar tahu sumber kelebihan kalori.",
        "Kurangi frekuensi makanan tinggi kalori seperti makanan olahan, gorengan, dan dessert manis.",
        "Selalu cek label gizi makanan kemasan, terutama kandungan gula dan kalori per saji.",
        "Tingkatkan metabolisme dengan makan lebih kerap dalam porsi kecil, tidur cukup 7–8 jam per hari, dan kelola stres.",
        "Tingkatkan aktivitas dengan olahraga (jalan/lari/berenang/bersepeda/angkat beban/push-up) dan tambah aktivitas harian (pakai tangga, lebih banyak jalan, bersih-bersih rumah)."
    ]

    return (
        pesan_makan_kurang,
        pesan_makan_lebih,
        pesan_makan_ideal,
        solusi_makan_kurang,
        solusi_makan_lebih
    )

# Menganalisis kalori total vs kebutuhan ideal dan menampilkan kategori + pesan random
def analisis_kalori(total, kebutuhan_ideal):
    (
        pesan_makan_kurang,
        pesan_makan_lebih,
        pesan_makan_ideal,
        solusi_makan_kurang,
        solusi_makan_lebih
    ) = database_pesan_kalori()

    
    total_int = int(round(total))
    kebutuhan = int(round(kebutuhan_ideal))

    selisih = total_int - kebutuhan
    selisih_abs = abs(selisih)

    print("\n========= ANALISIS KALORI ==========")
    print("Total kalori hari ini :", total_int, "kkal")
    print("Kebutuhan ideal       :", kebutuhan, "kkal")

    toleransi = 50

    if selisih > toleransi:
        print("Kategori              : Kelebihan ", selisih_abs, "kkal")
        print("Pesan                 :", random.choice(pesan_makan_lebih))
        print("Solusi                :", random.choice(solusi_makan_lebih))

    elif selisih < -toleransi:
        print("Kategori              : Kekurangan ", selisih_abs, "kkal")
        print("Pesan                 :", random.choice(pesan_makan_kurang))
        print("Solusi                :", random.choice(solusi_makan_kurang))

    else:
        print("Kategori              : Ideal (hanya selisih", selisih, "kkal)")
        print("Pesan                 :", random.choice(pesan_makan_ideal))

    print("====================================\n")
