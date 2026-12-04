# Kütüphane Yönetim Aracı

## Projenin Amacı 8 haftalık eğitimi değerlendrime.

Uygulama, kütüphane üyelerini, kitapları ve ödünç kayıtlarını
CSV dosyalarından okuyarak gecikme ve ceza hesaplamaları yapar.
Kullanıcı, menü veya komut satırı üzerinden işlem yapabilir.

## Projenin Özellikleri

- Üye bilgilerini listeleme
- Kitap bilgilerini listeleme
- Ödünç kayıtlarını görüntüleme
- Geciken kitapları belirleme
- Üye bazında ceza hesaplama
- Hatalı CSV kayıtlarını tespit etme ve atlama
- Metin ve JSON formatında raporlama
- Kitap adına göre arama
- Otomatik testler

## Kullanılan Teknolojiler

- Python 3.10 veya üzeri
- CSV
- JSON
- Decimal
- Datetime
- Argparse
- Pathlib
- Pytest
- Git ve GitHub

## Proje Dosya Yapısı

    kutuphane-araci/
    ├── kutuphane/
    │   ├── __init__.py
    │   ├── __main__.py
    │   ├── model.py
    │   ├── cekirdek.py
    │   ├── veri.py
    │   ├── rapor.py
    │   └── menu.py
    ├── veriler/
    │   ├── uyeler.csv
    │   ├── kitaplar.csv
    │   └── odunc.csv
    ├── tests/
    │   ├── test_cekirdek.py
    │   └── test_menu.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Katmanların Görevleri

| Dosya | Görevi |
|---|---|
| __init__.py | Python paketini tanımlar. |
| __main__.py | Uygulamayı başlatır ve CLI komutlarını yönetir. |
| model.py | Uye, Kitap ve Odunc sınıflarını içerir. |
| cekirdek.py | Gecikme ve ceza hesaplamalarını yapar. |
| veri.py | CSV dosyalarını okur ve hatalı satırları atlar. |
| rapor.py | Metin ve JSON raporları oluşturur. |
| menu.py | Kullanıcı menüsünü ve kitap arama işlemini yönetir. |
| test_cekirdek.py | Gecikme ve ceza hesaplamalarını test eder. |
| test_menu.py | Kitap arama özelliğini test eder. |

## Gecikme ve Ceza Kuralları

- Ödünç alma süresi 14 gündür.
- Günlük gecikme cezası 2,50 TL'dir.
- Gecikme günü negatif olamaz.
- Para hesaplamalarında Decimal kullanılır.

Gecikme günü = max(0, toplam gün - 14)

Ceza tutarı = gecikme günü × 2,50 TL

Örneğin 20 gün boyunca teslim edilmeyen bir kitap için
6 günlük gecikme ve 15,00 TL ceza hesaplanır.

## Kurulum

Proje klasöründe aşağıdaki komut çalıştırılır:

```bash
python -m pip install -r requirements.txt
```

## Uygulamayı Çalıştırma

Menülü kullanım:

```bash
python -m kutuphane
```

Geciken kitapları listeleme:

```bash
python -m kutuphane --gecikenler
```

Üyenin toplam cezasını hesaplama:

```bash
python -m kutuphane --ceza U01
```

JSON raporu oluşturma:

```bash
python -m kutuphane --json rapor.json
```

## Testler

Projede toplam 16 test senaryosu bulunmaktadır.

Testlerde aşağıdaki durumlar kontrol edilir:

- Süresi geçmemiş kitaplar
- Tam 14 günlük ödünç süresi
- Geciken kitaplar
- Ceza tutarları
- Negatif gecikme değerleri
- Gelecekteki alış tarihleri
- Negatif gün limiti
- Kitap adına göre arama
- Büyük ve küçük harflerle arama
- Boş arama ifadeleri

Testleri çalıştırmak için:

```bash
python -m pytest -q
```

## Ek Özellik

Kitap adına göre arama özelliği eklenmiştir.
Kullanıcı, kitabın adının tamamını veya bir kısmını
yazarak ilgili kitapları bulabilir.

## Tasarım Kararları

- Kodlar görevlerine göre farklı modüllere ayrılmıştır.
- Hesaplama işlemleri saf fonksiyonlarda gerçekleştirilmiştir.
- Para hesaplamalarında float yerine Decimal kullanılmıştır.
- Hatalı CSV satırlarının programı durdurması engellenmiştir.
- JSON dosyasında para değerleri hassasiyeti korumak için
  metin olarak saklanmıştır.
- Örnek verilerde veri temizleme işlemini göstermek amacıyla
  bilinçli olarak hatalı kayıtlar bulunmaktadır.

##Yapay Zekâ Kullanımı

Bu projeyi geliştirirken yapay zekâdan yardımcı bir kaynak olarak yararlandım. Özellikle Python fonksiyonlarının kullanımı, modüllerin oluşturulması, hata yönetimi ve testlerin hazırlanması konusunda ChatGPT'den destek aldım.

Yapay zekânın başlangıçta önerdiği birden fazla dosyayı aynı anda oluşturma yöntemini değiştirdim. Projenin geliştirme aşamalarını daha iyi takip edebilmek ve her değişikliği ayrı ayrı GitHub'a kaydedebilmek için aşamalı bir çalışma yöntemi tercih ettim.

Projenin ders içeriğine uygun, sade, anlaşılır ve açıklanabilir bir yapıda olmasına dikkat ettim.
## Proje Hakkında

Bu proje Python dersi kapsamında bireysel laboratuvar
projesi olarak hazırlanmıştır.
## İlişkisel Veri Modeli

```mermaid
erDiagram
    UYELER ||--o{ ODUNC : "odunc alir"
    KITAPLAR ||--o{ ODUNC : "odunc verilir"

    UYELER {
        string uye_id PK
        string ad_soyad
    }

    KITAPLAR {
        string kitap_id PK
        string ad
        string yazar
    }

    ODUNC {
        string uye_id FK
        string kitap_id FK
        date alis_tarihi
    }
```
