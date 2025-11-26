kutuphane = []

def kitap_ekle():
    isim = input("Kitap adı: ")
    yazar = input("Yazar: ")
    yil = input("Yıl: ")

    kitap = {
        "isim": isim,
        "yazar": yazar,
        "yil": yil
    }

    kutuphane.append(kitap)
    print("Kitap başarıyla eklendi!")

def kitaplari_listele():
    print("\n--- Kütüphane ---")
    if not kutuphane:
        print("Henüz kitap yok.")
        return

    for k in kutuphane:
        print(f"{k['isim']} | {k['yazar']} | {k['yil']}")


def kitap_ara():
    aranan = input("Aranan kitap adı: ").lower()
    bulundu = False

    for k in kutuphane:
        if aranan in k["isim"].lower():
            print(f"Bulundu: {k['isim']} - {k['yazar']} ({k['yil']})")
            bulundu = True

    if not bulundu:
        print("Kitap bulunamadı.")


def kitap_sil():
    silinecek = input("Silmek istediğiniz kitap adı: ").lower()

    for k in kutuphane:
        if silinecek == k["isim"].lower():
            kutuphane.remove(k)
            print("Kitap silindi.")
            return

    print("Kitap bulunamadı.")


def menu():
    print("\n--- Kütüphane Yönetim Sistemi ---")
    print("1 - Kitap Ekle")
    print("2 - Kitapları Listele")
    print("3 - Kitap Ara")
    print("4 - Kitap Sil")
    print("5 - Çıkış")



def main():
    while True:
        menu()
        secim = input("Seçiminiz: ")

        if secim == "1":
            kitap_ekle()
        elif secim == "2":
            kitaplari_listele()
        elif secim == "3":
            kitap_ara()
        elif secim == "4":
            kitap_sil()
        elif secim == "5":
            print("Çıkılıyor...")
            break
        else:
            print("Geçersiz seçim.")


main()

