"""Kütüphane için metin ve JSON raporları oluşturur."""

import json
from datetime import date
from decimal import Decimal

from .model import Odunc
from .cekirdek import gecikme_hesapla, ceza_hesapla


def gecikenleri_bul(
    kayitlar: list[Odunc],
    bugun: date
) -> list[Odunc]:
    """Geciken ödünç kayıtlarını döndürür."""

    gecikenler = []

    for kayit in kayitlar:
        if kayit.alis_tarihi > bugun:
            continue

        gecikme = gecikme_hesapla(kayit.alis_tarihi, bugun)

        if gecikme > 0:
            gecikenler.append(kayit)

    return gecikenler


def uye_cezasi(
    kayitlar: list[Odunc],
    uye_id: str,
    bugun: date
) -> Decimal:
    """Bir üyenin toplam gecikme cezasını hesaplar."""

    toplam = Decimal("0.00")

    for kayit in gecikenleri_bul(kayitlar, bugun):
        if kayit.uye_id == uye_id:
            gecikme = gecikme_hesapla(
                kayit.alis_tarihi, bugun
            )
            toplam += ceza_hesapla(gecikme)

    return toplam


def metin_raporu(
    kayitlar: list[Odunc],
    bugun: date
) -> str:
    """Geciken kitapların metin raporunu hazırlar."""

    satirlar = [
        "KÜTÜPHANE GECİKME RAPORU",
        f"Rapor tarihi: {bugun}",
        "-" * 40
    ]

    gecikenler = gecikenleri_bul(kayitlar, bugun)
    toplam_ceza = Decimal("0.00")

    for kayit in gecikenler:
        gecikme = gecikme_hesapla(
            kayit.alis_tarihi, bugun
        )
        ceza = ceza_hesapla(gecikme)
        toplam_ceza += ceza

        satirlar.append(
            f"Üye: {kayit.uye_id} | "
            f"Kitap: {kayit.kitap_id} | "
            f"Gecikme: {gecikme} gün | "
            f"Ceza: {ceza} TL"
        )

    satirlar.append("-" * 40)
    satirlar.append(f"Geciken kitap sayısı: {len(gecikenler)}")
    satirlar.append(f"Toplam ceza: {toplam_ceza} TL")

    return "\n".join(satirlar)


def json_raporu(
    kayitlar: list[Odunc],
    bugun: date,
    dosya_adi: str
) -> bool:
    """Gecikme raporunu JSON dosyasına kaydeder."""

    veriler = []
    toplam_ceza = Decimal("0.00")

    for kayit in gecikenleri_bul(kayitlar, bugun):
        gecikme = gecikme_hesapla(
            kayit.alis_tarihi, bugun
        )
        ceza = ceza_hesapla(gecikme)
        toplam_ceza += ceza

        veriler.append({
            "uye_id": kayit.uye_id,
            "kitap_id": kayit.kitap_id,
            "alis_tarihi": kayit.alis_tarihi.isoformat(),
            "gecikme_gunu": gecikme,
            "ceza_tl": str(ceza)
        })

    rapor = {
        "rapor_tarihi": bugun.isoformat(),
        "geciken_kitap_sayisi": len(veriler),
        "toplam_ceza_tl": str(toplam_ceza),
        "geciken_kayitlar": veriler
    }

    try:
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump(
                rapor,
                dosya,
                ensure_ascii=False,
                indent=4
            )

        print(f"JSON raporu oluşturuldu: {dosya_adi}")
        return True

    except OSError as hata:
        print(f"Rapor oluşturulamadı: {hata}")
        return False
