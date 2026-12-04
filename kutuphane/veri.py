"""CSV dosyalarını okur ve hatalı kayıtları temizler."""

import csv
from datetime import date
from pathlib import Path
from typing import Callable, TypeVar

from .model import Uye, Kitap, Odunc


VERI_KLASORU = Path(__file__).resolve().parent.parent / "veriler"

T = TypeVar("T")


def csv_oku(
    dosya: Path,
    basliklar: list[str],
    donustur: Callable[[dict[str, str]], T]
) -> list[T]:
    """CSV kayıtlarını okur ve geçersiz satırları atlar."""

    kayitlar = []
    hatali_sayisi = 0

    try:
        with dosya.open("r", encoding="utf-8-sig", newline="") as f:
            okuyucu = csv.DictReader(f)

            if okuyucu.fieldnames != basliklar:
                raise ValueError("CSV başlıkları hatalı.")

            for satir in okuyucu:
                try:
                    if None in satir or any(
                        deger is None or not deger.strip()
                        for deger in satir.values()
                    ):
                        raise ValueError("Eksik veya boş alan.")

                    temiz_satir = {
                        anahtar: deger.strip()
                        for anahtar, deger in satir.items()
                    }

                    kayitlar.append(donustur(temiz_satir))

                except (ValueError, TypeError, KeyError):
                    hatali_sayisi += 1

    except (OSError, ValueError, csv.Error) as hata:
        print(f"Dosya okuma hatası: {dosya.name} - {hata}")

    print(f"{dosya.name}: {len(kayitlar)} kayıt okundu.")
    print(f"Atlanan hatalı satır: {hatali_sayisi}")

    return kayitlar


def uyeleri_oku() -> list[Uye]:
    """Üye kayıtlarını CSV dosyasından okur."""

    return csv_oku(
        VERI_KLASORU / "uyeler.csv",
        ["uye_id", "ad_soyad"],
        lambda s: Uye(s["uye_id"], s["ad_soyad"])
    )


def kitaplari_oku() -> list[Kitap]:
    """Kitap kayıtlarını CSV dosyasından okur."""

    return csv_oku(
        VERI_KLASORU / "kitaplar.csv",
        ["kitap_id", "ad", "yazar"],
        lambda s: Kitap(s["kitap_id"], s["ad"], s["yazar"])
    )


def odunc_kayitlarini_oku() -> list[Odunc]:
    """Ödünç kayıtlarını CSV dosyasından okur."""

    return csv_oku(
        VERI_KLASORU / "odunc.csv",
        ["uye_id", "kitap_id", "alis_tarihi"],
        lambda s: Odunc(
            s["uye_id"],
            s["kitap_id"],
            date.fromisoformat(s["alis_tarihi"])
        )
    )
