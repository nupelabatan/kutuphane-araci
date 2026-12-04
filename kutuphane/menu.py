"""Kütüphane uygulamasının kullanıcı menüsü."""

from datetime import date

from .model import Uye, Kitap, Odunc
from .rapor import metin_raporu, uye_cezasi, json_raporu


def kitap_ara(kitaplar: list[Kitap], aranan: str) -> list[Kitap]:
    """Kitap adına göre arama yapar."""

    sonuclar = []
    aranan = aranan.strip().casefold()

    if not aranan:
        return sonuclar

    for kitap in kitaplar:
        if aranan in kitap.ad.casefold():
            sonuclar.append(kitap)

    return sonuclar


def menu_goster() -> None:
    """Kullanıcıya işlem seçeneklerini gösterir."""

    print("\n===== KÜTÜPHANE YÖNETİM ARACI =====")
    print("1. Üyeleri listele")
    print("2. Kitapları listele")
    print("3. Ödünç kayıtlarını listele")
    print("4. Gecikme raporunu göster")
    print("5. Üye cezasını hesapla")
    print("6. JSON raporu oluştur")
    print("7. Kitap adına göre ara")
    print("0. Çıkış")
    print("==================================")


def menu_calistir(
    uyeler: list[Uye],
    kitaplar: list[Kitap],
    kayitlar: list[Odunc],
    bugun: date
) -> None:
    """Kullanıcı seçimlerine göre işlemleri gerçekleştirir."""

    while True:
        menu_goster()
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            print("\nÜYE LİSTESİ")

            for uye in uyeler:
                print(uye.bilgi_goster())

        elif secim == "2":
            print("\nKİTAP LİSTESİ")

            for kitap in kitaplar:
                print(kitap.bilgi_goster())

        elif secim == "3":
            print("\nÖDÜNÇ KAYITLARI")

            for kayit in kayitlar:
                print(kayit.bilgi_goster())

        elif secim == "4":
            print(metin_raporu(kayitlar, bugun))

        elif secim == "5":
            uye_id = input("Üye numarası: ").strip().upper()

            if any(uye.uye_id == uye_id for uye in uyeler):
                ceza = uye_cezasi(kayitlar, uye_id, bugun)
                print(f"Toplam ceza: {ceza} TL")
            else:
                print("Üye bulunamadı.")

        elif secim == "6":
            dosya_adi = input("Rapor dosyasının adı: ").strip()

            if not dosya_adi:
                dosya_adi = "rapor.json"

            if not dosya_adi.endswith(".json"):
                dosya_adi += ".json"

            json_raporu(kayitlar, bugun, dosya_adi)

        elif secim == "7":
            aranan = input("Aranacak kitap adı: ")
            sonuclar = kitap_ara(kitaplar, aranan)

            if sonuclar:
                print("\nARAMA SONUÇLARI")

                for kitap in sonuclar:
                    print(kitap.bilgi_goster())

                print(f"Bulunan kitap sayısı: {len(sonuclar)}")
            else:
                print("Aranan kitap bulunamadı.")

        elif secim == "0":
            print("Program kapatılıyor. İyi günler!")
            break

        else:
            print("Geçersiz seçim. Tekrar deneyiniz.")
