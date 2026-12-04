"""Gecikme ve ceza hesaplama fonksiyonlarının testleri."""

from datetime import date, timedelta
from decimal import Decimal

import pytest

from kutuphane.cekirdek import gecikme_hesapla, ceza_hesapla


@pytest.mark.parametrize(
    "toplam_gun, beklenen",
    [
        (5, 0),
        (14, 0),
        (20, 6),
        (30, 16)
    ]
)
def test_gecikme_hesapla(toplam_gun: int, beklenen: int) -> None:
    """Farklı ödünç sürelerinde gecikmeyi test eder."""

    alis = date(2026, 11, 1)
    bugun = alis + timedelta(days=toplam_gun)

    assert gecikme_hesapla(alis, bugun) == beklenen


@pytest.mark.parametrize(
    "gecikme, beklenen",
    [
        (0, Decimal("0.00")),
        (1, Decimal("2.50")),
        (6, Decimal("15.00")),
        (10, Decimal("25.00"))
    ]
)
def test_ceza_hesapla(gecikme: int, beklenen: Decimal) -> None:
    """Farklı gecikme günlerinde ceza tutarını test eder."""

    assert ceza_hesapla(gecikme) == beklenen


def test_negatif_gecikme() -> None:
    """Negatif gecikme değerinin hata oluşturmasını test eder."""

    with pytest.raises(ValueError):
        ceza_hesapla(-1)


def test_gelecek_tarih() -> None:
    """Gelecekteki alış tarihinin hata oluşturmasını test eder."""

    with pytest.raises(ValueError):
        gecikme_hesapla(
            date(2026, 12, 10),
            date(2026, 12, 4)
        )


def test_negatif_gun_limiti() -> None:
    """Negatif gün limitinin hata oluşturmasını test eder."""

    with pytest.raises(ValueError):
        gecikme_hesapla(
            date(2026, 11, 1),
            date(2026, 12, 4),
            -5
        )
