"""Gecikme ve ceza hesaplama işlemleri."""

from datetime import date
from decimal import Decimal


GUN_LIMITI = 14
GUNLUK_CEZA = Decimal("2.50")


def gecikme_hesapla(
    alis_tarihi: date,
    bugun: date,
    gun_limiti: int = GUN_LIMITI
) -> int:


    if gun_limiti < 0:
        raise ValueError("Gün limiti negatif olamaz.")

    if alis_tarihi > bugun:
        raise ValueError("Alış tarihi gelecekte olamaz.")

    toplam_gun = (bugun - alis_tarihi).days

    return max(0, toplam_gun - gun_limiti)


def ceza_hesapla(gecikme_gunu: int) -> Decimal:
    """Gecikme gününe göre ceza tutarını hesaplar."""

    if gecikme_gunu < 0:
        raise ValueError("Gecikme günü negatif olamaz.")

    ceza = Decimal(gecikme_gunu) * GUNLUK_CEZA

    return ceza.quantize(Decimal("0.01"))
