"""Kitap arama özelliğinin testleri."""

import pytest

from kutuphane.model import Kitap
from kutuphane.menu import kitap_ara


@pytest.mark.parametrize(
    "aranan, beklenen",
    [
        ("prens", 1),
        ("PRENS", 1),
        ("  prens  ", 1),
        ("roman", 0),
        ("", 0)
    ]
)
def test_kitap_ara(aranan: str, beklenen: int) -> None:
    """Farklı arama ifadelerini test eder."""

    kitaplar = [
        Kitap("K01", "Küçük Prens", "Antoine de Saint-Exupéry"),
        Kitap("K02", "Suç ve Ceza", "Fyodor Dostoyevski")
    ]

    sonuclar = kitap_ara(kitaplar, aranan)

    assert len(sonuclar) == beklenen
