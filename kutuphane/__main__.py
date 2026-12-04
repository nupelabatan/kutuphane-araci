"""Kütüphane uygulamasının başlangıç ve CLI modülü."""

import argparse
from datetime import date

from .veri import (
    uyeleri_oku,
    kitaplari_oku,
    odunc_kayitlarini_oku
)
from .menu import menu_calistir
from .rapor import metin_raporu, uye_cezasi, json_raporu


def main() -> None:
    """Komut satırı seçeneklerini ve uygulamayı yönetir."""

    parser = argparse.ArgumentParser(
        description="Kütüphane Yönetim Aracı"
    )

    grup = parser.add_mutually_exclusive_group()

    grup.add_argument(
        "--gecikenler",
        action="store_true",
        help="Geciken kitapları listeler."
    )

    grup.add_argument(
        "--ceza",
        metavar="UYE_ID",
        help="Üyenin toplam cezasını hesaplar."
    )

    grup.add_argument(
        "--json",
        metavar="DOSYA",
        help="JSON raporu oluşturur."
    )

    args = parser.parse_args()

    uyeler = uyeleri_oku()
    kitaplar = kitaplari_oku()
    kayitlar = odunc_kayitlarini_oku()

    bugun = date.today()

    if args.gecikenler:
        print(metin_raporu(kayitlar, bugun))

    elif args.ceza:
        uye_id = args.ceza.strip().upper()

        if any(uye.uye_id == uye_id for uye in uyeler):
            ceza = uye_cezasi(kayitlar, uye_id, bugun)
            print(f"{uye_id} toplam cezası: {ceza} TL")
        else:
            print("Üye bulunamadı.")

    elif args.json:
        json_raporu(kayitlar, bugun, args.json)

    else:
        menu_calistir(uyeler, kitaplar, kayitlar, bugun)


if __name__ == "__main__":
    main()
