from pathlib import Path
import json
import tempfile

from kutuphane import Kitap, Kutuphane


def yeni_kutuphane(tmp_path: Path) -> Kutuphane:
    return Kutuphane(veri_yolu=tmp_path / "data.json")


def test_ekle_kaydet_ve_yukle():
    with tempfile.TemporaryDirectory() as tmpdir:
        kutuphane_yolu = Path(tmpdir)
        kutuphane = yeni_kutuphane(kutuphane_yolu)

        kitap = Kitap(ad="Savas ve Baris", yazar="Tolstoy", yil=1869)
        kutuphane.ekle(kitap)

        kayit_yolu = kutuphane_yolu / "data.json"
        assert kayit_yolu.exists()

        icerik = json.loads(kayit_yolu.read_text(encoding="utf-8"))
        assert icerik == [{"ad": "Savas ve Baris", "yazar": "Tolstoy", "yil": 1869}]

        yeniden = yeni_kutuphane(kutuphane_yolu)
        assert len(yeniden.kayitlar) == 1
        assert yeniden.kayitlar[0] == kitap


def test_ara_eslestirme_bulunanlari_doner():
    kutuphane = yeni_kutuphane(Path(tempfile.gettempdir()))
    kutuphane.kayitlar = [
        Kitap(ad="Python 101", yazar="A", yil=2020),
        Kitap(ad="Veri Bilimi", yazar="B", yil=2021),
    ]

    bulunan = kutuphane.ara("python")
    assert len(bulunan) == 1
    assert bulunan[0].ad == "Python 101"


def test_sil_kayit_bulundugunda_true_doner_ve_kaydet():
    with tempfile.TemporaryDirectory() as tmpdir:
        kutuphane_yolu = Path(tmpdir)
        kutuphane = yeni_kutuphane(kutuphane_yolu)
        kutuphane.kayitlar = [Kitap(ad="Deneme", yazar="A", yil=2000)]

        sonuc = kutuphane.sil("deneme")
        assert sonuc is True
        assert kutuphane.kayitlar == []

        veri = json.loads((kutuphane_yolu / "data.json").read_text(encoding="utf-8"))
        assert veri == []
