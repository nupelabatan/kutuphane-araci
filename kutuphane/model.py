"""Kütüphane sisteminin temel sınıfları."""

from datetime import date


class Uye:

    def __init__(self, uye_id: str, ad_soyad: str) -> None:
        """Üye bilgilerini oluşturur."""
        self.uye_id = uye_id
        self.ad_soyad = ad_soyad

    def bilgi_goster(self) -> str:
        return f"{self.uye_id} - {self.ad_soyad}"


class Kitap:

    def __init__(self, kitap_id: str, ad: str, yazar: str) -> None:
        """Kitap bilgilerini oluşturur."""
        self.kitap_id = kitap_id
        self.ad = ad
        self.yazar = yazar

    def bilgi_goster(self) -> str:
        """Kitap bilgilerini döndürür."""
        return f"{self.kitap_id} - {self.ad} - {self.yazar}"


class Odunc:

    def __init__(self, uye_id: str, kitap_id: str,
                 alis_tarihi: date) -> None:
        """Ödünç alma bilgilerini oluşturur."""
        self.uye_id = uye_id
        self.kitap_id = kitap_id
        self.alis_tarihi = alis_tarihi

    def bilgi_goster(self) -> str:
        """Ödünç kayıt bilgilerini döndürür."""
        return f"{self.uye_id} - {self.kitap_id} - {self.alis_tarihi}"
