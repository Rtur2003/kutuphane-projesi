harcamalar = []

while True:
    print("\n--- Harcama Takip Uygulaması ---")
    print("1 - Harcama Ekle")
    print("2 - Harcamaları Listele")
    print("3 - Kategoriye Göre Toplam Göster")
    print("4 - Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        kategori = input("Kategori: ")
        tutar = float(input("Tutar: "))
        tarih = input("Tarih (gün/ay/yıl): ")

        harcama = {
            "kategori": kategori,
            "tutar": tutar,
            "tarih": tarih
        }

        harcamalar.append(harcama)
        print("Harcama eklendi!")

    elif secim == "2":
        print("\n--- Harcama Listesi ---")
        for h in harcamalar:
            print(f"{h['tarih']} | {h['kategori']} | {h['tutar']} TL")

    elif secim == "3":
        kategori_ara = input("Kategori: ")
        toplam = 0

        for h in harcamalar:
            if h["kategori"] == kategori_ara:
                toplam += h["tutar"]

        print(f"{kategori_ara} kategorisinde toplam harcama: {toplam} TL")

    elif secim == "4":
        print("Programdan çıkılıyor...")
        break

    else:
        print("Geçersiz seçim.")

