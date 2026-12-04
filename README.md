# KÜTÜPHANE YÖNETİM ARACI

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Veri](https://img.shields.io/badge/Veri-CSV-orange)
![Test](https://img.shields.io/badge/Test-Pytest-green)
![Raporlama](https://img.shields.io/badge/Raporlama-JSON-purple)

## 1. Projenin Amacı

Bu proje, Python dersinin ilk sekiz haftasında öğrenilen
programlama konularının gerçek bir uygulama üzerinde
kullanılması amacıyla geliştirilmiştir.

Kütüphane Yönetim Aracı; üye, kitap ve ödünç kayıtlarının
yönetilmesini, geciken kitapların belirlenmesini, gecikme
cezalarının hesaplanmasını ve raporlanmasını sağlayan
konsol tabanlı bir Python uygulamasıdır.

---

## 2. Projenin Özellikleri

- Üyeleri listeleme
- Kitapları listeleme
- Ödünç kayıtlarını görüntüleme
- Geciken kitapları belirleme
- Üye bazında gecikme cezası hesaplama
- Kitap adına göre arama
- Hatalı veri kayıtlarını tespit etme ve atlama
- Metin ve JSON formatında raporlama
- Komut satırı üzerinden işlem yapma
- Otomatik test senaryoları

---

## 3. İlişkisel Veri Modeli

Proje, üyeler, kitaplar ve ödünç kayıtları olmak üzere
üç temel veri yapısından oluşmaktadır.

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

### Tablolar Arasındaki İlişkiler

| İlişki | Türü | Açıklama |
|---|---|---|
| Üyeler - Ödünç | 1:N | Bir üyenin birden fazla ödünç kaydı olabilir. |
| Kitaplar - Ödünç | 1:N | Bir kitap farklı ödünç kayıtlarında bulunabilir. |

- PK: Birincil anahtar (Primary Key)
- FK: Yabancı anahtar (Foreign Key)

Bu diyagram CSV dosyaları arasındaki mantıksal ilişkileri
göstermektedir. Projede SQL veri tabanı kullanılmamaktadır.
Anahtar kısıtları veri tabanı tarafından uygulanmamaktadır.

### Örnek Üye Tablosu

| uye_id | ad_soyad |
|---|---|
| U01 | Ayşe Yılmaz |
| U02 | Mehmet Kaya |
| U03 | Elif Demir |
| U04 | Ahmet Çelik |
| U05 | Zeynep Aydın |

### Örnek Kitap Tablosu

| kitap_id | ad | yazar |
|---|---|---|
| K01 | Kürk Mantolu Madonna | Sabahattin Ali |
| K02 | Suç ve Ceza | Fyodor Dostoyevski |
| K03 | Küçük Prens | Antoine de Saint-Exupéry |
| K04 | Hayvan Çiftliği | George Orwell |
| K05 | İnce Memed | Yaşar Kemal |
| K06 | Sefiller | Victor Hugo |

### Örnek Ödünç Tablosu

| uye_id | kitap_id | alis_tarihi |
|---|---|---|
| U01 | K01 | 2026-11-01 |
| U02 | K02 | 2026-11-15 |
| U03 | K03 | 2026-12-01 |
| U01 | K04 | 2026-11-10 |
| U04 | K05 | 2026-12-02 |

Veri temizleme işlemini göstermek amacıyla odunc.csv
dosyasına ayrıca iki hatalı kayıt eklenmiştir.

---

## 4. Sistem Mimarisi

```mermaid
flowchart TD
    A[Kullanıcı] --> B[Ana Program]
    B --> C[Kullanıcı Menüsü]
    B --> D[Komut Satırı CLI]
    B --> E[Veri Okuma Katmanı]
    E --> F[CSV Dosyaları]
    E --> G[Nesne Modeli]
    C --> H[Raporlama Katmanı]
    D --> H
    H --> I[Hesaplama Katmanı]
    H --> J[Metin Raporu]
    H --> K[JSON Raporu]
```

Uygulama modüler programlama yaklaşımıyla geliştirilmiştir.
Her modül kendi görevinden sorumludur.

---

## 5. Proje Dosya Yapısı

```text
kutuphane-araci/
│
├── kutuphane/
│   ├── __init__.py
│   ├── __main__.py
│   ├── model.py
│   ├── cekirdek.py
│   ├── veri.py
│   ├── rapor.py
│   └── menu.py
│
├── veriler/
│   ├── uyeler.csv
│   ├── kitaplar.csv
│   └── odunc.csv
│
├── tests/
│   ├── test_cekirdek.py
│   └── test_menu.py
│
├── .gitignore
├── requirements.txt
├── README.md
└── TASARIM_GUNLUGU.md
```

### Dosyaların Görevleri

| Dosya | Görevi |
|---|---|
| __init__.py | Python paketini tanımlar. |
| __main__.py | Uygulamayı başlatır ve CLI işlemlerini yönetir. |
| model.py | Uye, Kitap ve Odunc sınıflarını içerir. |
| cekirdek.py | Gecikme ve ceza hesaplamalarını gerçekleştirir. |
| veri.py | CSV dosyalarını okur ve hatalı verileri temizler. |
| rapor.py | Metin ve JSON raporlarını oluşturur. |
| menu.py | Kullanıcı menüsünü ve kitap aramayı yönetir. |
| test_cekirdek.py | Hesaplama fonksiyonlarını test eder. |
| test_menu.py | Kitap arama özelliğini test eder. |
| requirements.txt | Gerekli harici Python kütüphanelerini belirtir. |
| .gitignore | Gereksiz dosyaların GitHub'a yüklenmesini önler. |
| TASARIM_GUNLUGU.md | Geliştirme sürecini ve tasarım kararlarını açıklar. |

---

## 6. Sekiz Haftalık Ders Kazanımları

| Hafta | Öğrenilen Konu | Kullanıldığı Dosya | Kullanım Amacı |
|---|---|---|---|
| 1 | Koşullar ve kullanıcı girdisi | menu.py | Kullanıcı seçimlerinin kontrol edilmesi |
| 2 | Döngüler | menu.py, veri.py, rapor.py | Menü ve kayıt işlemlerinin gerçekleştirilmesi |
| 3 | Sınıflar ve metotlar | model.py | Üye, kitap ve ödünç nesnelerinin oluşturulması |
| 4 | Modüller ve paketler | kutuphane/ | Kodların görevlerine göre ayrılması |
| 5 | CSV, istisnalar ve argparse | veri.py, __main__.py | Veri okuma, hata yönetimi ve CLI işlemleri |
| 6 | Type hints, docstring ve pytest | Python modülleri, tests/ | Kod kalitesi ve otomatik testler |
| 7 | Git ve GitHub | Proje deposu | Sürüm kontrolü ve geliştirme geçmişi |
| 8 | Veri temizleme, Decimal ve JSON | veri.py, cekirdek.py, rapor.py | Hatalı veri kontrolü, hassas hesaplama ve raporlama |

---

## 7. Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Uygulamanın geliştirilmesi |
| CSV | Verilerin saklanması ve okunması |
| JSON | Raporların dışa aktarılması |
| Decimal | Hassas para hesaplamaları |
| Datetime | Tarih ve gün hesaplamaları |
| Argparse | Komut satırı işlemleri |
| Pathlib | Dosya yollarının yönetilmesi |
| Typing | Tip tanımlamalarının yapılması |
| Pytest | Otomatik testlerin hazırlanması |
| Git | Sürüm kontrolü |
| GitHub | Projenin saklanması ve paylaşılması |

---

## 8. Gecikme ve Ceza Hesaplama

| Kural | Değer |
|---|---|
| Ödünç alma süresi | 14 gün |
| Günlük gecikme cezası | 2,50 TL |
| Minimum gecikme | 0 gün |
| Minimum ceza | 0,00 TL |
| Para hesaplama türü | Decimal |

### Hesaplama Formülü

Gecikme günü = max(0, toplam gün - 14)

Ceza tutarı = gecikme günü × 2,50 TL

### Örnek Hesaplamalar

| Toplam Kullanım Süresi | Gecikme | Ceza |
|---|---|---|
| 5 gün | 0 gün | 0,00 TL |
| 14 gün | 0 gün | 0,00 TL |
| 15 gün | 1 gün | 2,50 TL |
| 20 gün | 6 gün | 15,00 TL |
| 30 gün | 16 gün | 40,00 TL |

---

## 9. Kullanıcı Menüsü

```text
====================================
       KÜTÜPHANE YÖNETİM ARACI
====================================

1 - Üyeleri Listele
2 - Kitapları Listele
3 - Ödünç Kayıtlarını Görüntüle
4 - Geciken Kitapları Listele
5 - Üye Cezası Hesapla
6 - JSON Raporu Oluştur
7 - Kitap Ara
0 - Çıkış

====================================
```

Yukarıdaki gösterim kullanıcı menüsünün temsili görünümüdür.

---

## 10. Kurulum ve Kullanım

### Gereksinimler

- Python 3.10 veya üzeri
- Pytest

Gerekli kütüphanenin kurulması:

```bash
python -m pip install -r requirements.txt
```

### Çalıştırma Komutları

| İşlem | Komut |
|---|---|
| Ana menüyü açma | `python -m kutuphane` |
| Geciken kitapları listeleme | `python -m kutuphane --gecikenler` |
| Üye cezası hesaplama | `python -m kutuphane --ceza U01` |
| JSON raporu oluşturma | `python -m kutuphane --json rapor.json` |
| Testleri çalıştırma | `python -m pytest -q` |

---

## 11. Veri Temizleme ve Hata Yönetimi

CSV dosyalarında karşılaşılabilecek hatalı verilerin
uygulamanın çalışmasını engellememesi amaçlanmıştır.

| Hata Türü | Uygulanan İşlem |
|---|---|
| Eksik alan | Hatalı kayıt atlanır. |
| Boş veri | Hatalı kayıt atlanır. |
| Geçersiz tarih biçimi | Hatalı kayıt atlanır. |
| Geçersiz CSV başlığı | Hata mesajı gösterilir. |
| Dosya bulunamaması | Hata mesajı gösterilir. |
| Negatif gecikme değeri | ValueError oluşturulur. |
| Gelecekteki tarih | Hesaplama fonksiyonu ValueError oluşturur. |

Atlanan hatalı CSV kayıtlarının sayısı kullanıcıya bildirilir.

---

## 12. Test Senaryoları

Proje kapsamında toplam 16 test senaryosu hazırlanmıştır.

| Test Grubu | Senaryo Sayısı |
|---|---:|
| Gecikme hesaplama | 4 |
| Ceza hesaplama | 4 |
| İstisna ve hata kontrolü | 3 |
| Kitap arama | 5 |
| Toplam | 16 |

Testlerde pytest, parametrize, assert ve raises
yapılarından yararlanılmıştır.

Testleri çalıştırmak için:

```bash
python -m pytest -q
```

Test senaryoları hazırlanmıştır ancak çalıştırma sonuçları
henüz doğrulanmamıştır.

---

## 13. Ek Özellik: Kitap Arama

Kullanıcının kitaplara daha kolay ulaşabilmesi için
kitap adına göre arama özelliği eklenmiştir.

Bu özellik sayesinde:

- Kitap adının tamamı veya bir kısmı aranabilir.
- Büyük ve küçük harf farklılıkları dikkate alınmaz.
- Başlangıç ve sondaki gereksiz boşluklar temizlenir.
- Arama sonucunda eşleşen kitaplar listelenir.

Örneğin "prens" kelimesi aratıldığında
"Küçük Prens" kitabı görüntülenebilir.

---

## 14. Tasarım Kararları

- Modüler programlama yaklaşımı kullanılmıştır.
- Nesne yönelimli programlama ile veri modelleri oluşturulmuştur.
- Hesaplama işlemleri kullanıcı arayüzünden ayrılmıştır.
- Para hesaplamalarında float yerine Decimal kullanılmıştır.
- Veriler ayrı CSV dosyalarında saklanmıştır.
- Hatalı kayıtların atlanması için hata yönetimi eklenmiştir.
- JSON raporlarında para değerleri metin olarak saklanmıştır.
- Geliştirme aşamaları ayrı GitHub commitleriyle kaydedilmiştir.

Detaylı geliştirme süreci ve tasarım kararları için
[Tasarım Günlüğü](TASARIM_GUNLUGU.md) incelenebilir.

---

## 15. Yapay Zekâ Kullanımı

Bu projeyi geliştirirken yapay zekâdan yardımcı bir kaynak
olarak yararlandım. Özellikle Python fonksiyonlarının
kullanımı, modüllerin oluşturulması, hata yönetimi ve
testlerin hazırlanması konusunda ChatGPT'den destek aldım.

Yapay zekânın başlangıçta önerdiği birden fazla dosyayı
aynı anda oluşturma yöntemini değiştirdim. Projenin
geliştirme aşamalarını daha iyi takip edebilmek ve her
değişikliği ayrı ayrı GitHub'a kaydedebilmek için
aşamalı bir çalışma yöntemi tercih ettim.

Projenin ders içeriğine uygun, sade, anlaşılır ve
açıklanabilir bir yapıda olmasına dikkat ettim.

---

## 16. Gelecekte Yapılabilecek Geliştirmeler

- Kitap iade işlemlerinin eklenmesi
- Yeni üye kayıtlarının oluşturulması
- Yeni kitap kayıtlarının oluşturulması
- SQL veri tabanı entegrasyonu
- Grafiksel kullanıcı arayüzü
- Kitap stok takibi
- Tekrarlanan kayıtların kontrol edilmesi
- Üye ve kitap kimliklerinin doğrulanması

---

## 17. Proje Bilgileri

| Bilgi | Açıklama |
|---|---|
| Proje Adı | Kütüphane Yönetim Aracı |
| Üniversite | Kayseri Üniversitesi |
| Bölüm | Yazılım Mühendisliği |
| Proje Türü | Bireysel Laboratuvar Projesi |
| Programlama Dili | Python |

---

Bu proje eğitim amacıyla geliştirilmiştir.
