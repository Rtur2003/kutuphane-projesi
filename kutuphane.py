from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import List


DATA_FILE = Path(__file__).with_name("kutuphane.json")


@dataclass
class Kitap:
    ad: str
    yazar: str
    yil: int


class Kutuphane:
    def __init__(self, veri_yolu: Path = DATA_FILE) -> None:
        self.veri_yolu = Path(veri_yolu)
        self.kayitlar: List[Kitap] = []
        self._yukle()

    def _yukle(self) -> None:
        if not self.veri_yolu.exists():
            return

        try:
            ham = json.loads(self.veri_yolu.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return

        kitaplar: List[Kitap] = []
        if isinstance(ham, list):
            for kayit in ham:
                kitap = self._kaydi_coz(kayit)
                if kitap:
                    kitaplar.append(kitap)

        self.kayitlar = kitaplar

    def _kaydet(self) -> None:
        self.veri_yolu.parent.mkdir(parents=True, exist_ok=True)
        veri = [asdict(k) for k in self.kayitlar]
        dump = json.dumps(veri, ensure_ascii=False, indent=2)
        self.veri_yolu.write_text(dump, encoding="utf-8")

    @staticmethod
    def _kaydi_coz(kayit: object) -> Kitap | None:
        if not isinstance(kayit, dict):
            return None

        try:
            return Kitap(
                ad=str(kayit["ad"]),
                yazar=str(kayit["yazar"]),
                yil=int(kayit["yil"]),
            )
        except (KeyError, TypeError, ValueError):
            return None

    def ekle(self, kitap: Kitap) -> Kitap:
        self.kayitlar.append(kitap)
        self._kaydet()
        return kitap

    def ara(self, ifade: str) -> List[Kitap]:
        ifade = ifade.lower()
        return [k for k in self.kayitlar if ifade in k.ad.lower()]

    def sil(self, kitap_adi: str) -> bool:
        hedef = kitap_adi.lower()
        for index, kitap in enumerate(self.kayitlar):
            if kitap.ad.lower() == hedef:
                self.kayitlar.pop(index)
                self._kaydet()
                return True
        return False


def _metin_iste(etiket: str) -> str:
    while True:
        deger = input(etiket).strip()
        if deger:
            return deger
        print("Bu alan bos birakilamaz.")


def _yil_iste() -> int:
    while True:
        deger = input("Yil: ").strip()
        try:
            yil = int(deger)
        except ValueError:
            print("Lutfen gecerli bir sayi girin.")
            continue

        if yil < 0:
            print("Negatif yil kabul edilemez.")
            continue

        return yil


def _menu_goster() -> None:
    print("\n--- Kutuphane Yonetim Sistemi ---")
    print("1 - Kitap Ekle")
    print("2 - Kitaplari Listele")
    print("3 - Kitap Ara")
    print("4 - Kitap Sil")
    print("5 - Cikis")


def _kitaplari_yazdir(kutuphane: Kutuphane) -> None:
    if not kutuphane.kayitlar:
        print("Henuz kitap yok.")
        return

    print("\n--- Kutuphane ---")
    for kitap in kutuphane.kayitlar:
        print(f"{kitap.ad} | {kitap.yazar} | {kitap.yil}")


def main() -> None:
    kutuphane = Kutuphane()

    while True:
        _menu_goster()
        secim = input("Seciminiz: ").strip()

        if secim == "1":
            kitap = Kitap(
                ad=_metin_iste("Kitap adi: "),
                yazar=_metin_iste("Yazar: "),
                yil=_yil_iste(),
            )
            kutuphane.ekle(kitap)
            print(f"Kitap eklendi: {kitap.ad} - {kitap.yazar} ({kitap.yil})")
        elif secim == "2":
            _kitaplari_yazdir(kutuphane)
        elif secim == "3":
            aranan = _metin_iste("Aranan kitap adi: ")
            bulunanlar = kutuphane.ara(aranan)
            if not bulunanlar:
                print("Kitap bulunamadi.")
                continue

            for kitap in bulunanlar:
                print(f"Bulundu: {kitap.ad} - {kitap.yazar} ({kitap.yil})")
        elif secim == "4":
            silinecek = _metin_iste("Silmek istediginiz kitap adi: ")
            if kutuphane.sil(silinecek):
                print("Kitap silindi.")
            else:
                print("Kitap bulunamadi.")
        elif secim == "5":
            print("Cikiliyor...")
            break
        else:
            print("Gecersiz secim.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCikiliyor...")
