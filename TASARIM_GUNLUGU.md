# Tasarım Günlüğü

## 1. Projenin Planlanması

Projenin başlangıcında sekiz haftalık ders içeriğini kapsayan bir kütüphane yönetim uygulaması oluşturulması hedeflendi. Uygulamanın temel işlevleri belirlendi ve geliştirme süreci aşamalara ayrıldı.

## 2. Modüler Yapının Oluşturulması

Bütün kodları tek bir Python dosyasında toplamak yerine görevlerine göre farklı dosyalara ayıran modüler bir yapı kullanıldı.

Bu yapı sayesinde kodların daha okunabilir olması, hataların daha kolay bulunması ve uygulamanın ileride geliştirilebilmesi amaçlandı.

## 3. Nesne Yönelimli Programlama

Üye, kitap ve ödünç kayıtlarını temsil etmek için Uye, Kitap ve Odunc sınıfları oluşturuldu. Her sınıfa kendi özellikleri ve bilgilerini görüntüleyen metotlar eklendi.

## 4. Veri Saklama Yöntemi

Verilerin saklanması için CSV dosyaları kullanıldı. Üyeler, kitaplar ve ödünç kayıtları ayrı dosyalarda tutuldu.

CSV formatı, kolay okunabilmesi ve ders kapsamında öğrenilen dosya işlemlerine uygun olması nedeniyle tercih edildi.

## 5. Gecikme ve Ceza Hesaplamaları

Ödünç alma süresi 14 gün, günlük gecikme cezası ise 2,50 TL olarak belirlendi.

Hesaplama işlemleri kullanıcı menüsünden bağımsız fonksiyonlar şeklinde oluşturuldu. Para hesaplamalarında hassasiyet kaybını önlemek için float yerine Decimal kullanıldı.

## 6. Hata Yönetimi ve Veri Temizleme

Eksik alanların ve geçersiz tarihlerin uygulamanın çalışmasını durdurmaması için hata kontrol mekanizmaları oluşturuldu.

Veri temizleme özelliğini göstermek amacıyla örnek CSV dosyasına bilinçli olarak hatalı kayıtlar eklendi. Hatalı kayıtların atlanması ve sayılarının kullanıcıya bildirilmesi sağlandı.

## 7. Kullanıcı Arayüzü

Uygulamanın hem menü hem de komut satırı üzerinden kullanılabilmesi amaçlandı.

Menülü kullanım için koşul ifadeleri ve döngüler, komut satırı işlemleri için argparse kütüphanesi kullanıldı.

## 8. Raporlama

Geciken kitapların ve ceza tutarlarının görüntülenebilmesi için metin ve JSON raporlama özellikleri oluşturuldu.

JSON raporlarında para değerlerinin hassasiyetini korumak için tutarlar metin biçiminde saklandı.

## 9. Test Süreci

Gecikme hesaplamaları, ceza tutarları, geçersiz değerler ve kitap arama işlemleri için pytest kullanılarak 16 test senaryosu hazırlandı.

Parametrize ile farklı değerlerin aynı test fonksiyonunda kontrol edilmesi, raises ile beklenen hataların doğrulanması amaçlandı.

## 10. Ek Özellik

Uygulamanın kullanımını kolaylaştırmak için kitap adına göre arama özelliği eklendi.

Kitap adının tamamının yazılmasına gerek kalmadan kısmi arama yapılabilmesi ve büyük-küçük harf farklılıklarının aramayı etkilememesi sağlandı.

## 11. Sürüm Kontrolü

Projenin geliştirme aşamaları GitHub üzerinde ayrı commitlerle kaydedildi. Her dosya ve özellik için yapılan değişikliği açıklayan commit mesajları kullanıldı.

## 12. Yapay Zekâ Desteği

Projenin planlanması, kodların hazırlanması ve test senaryolarının oluşturulması sırasında ChatGPT'den destek alındı.

Birden fazla dosyanın aynı anda oluşturulması yerine geliştirme sürecinin daha kolay takip edilebilmesi için dosyaların aşamalı olarak oluşturulması tercih edildi.

## 13. Gelecekte Yapılabilecek Geliştirmeler

- Kitap iade işlemlerinin eklenmesi
- Yeni üye ve kitap kayıtlarının oluşturulması
- CSV yerine veri tabanı kullanılması
- Grafiksel kullanıcı arayüzü geliştirilmesi
- Tekrarlanan kayıtların kontrol edilmesi
- Üye ve kitap kimliklerinin doğrulanması

## 14. Genel Değerlendirme

Proje kapsamında sekiz haftalık Python ders içeriğinin tek bir uygulamada bir araya getirilmesi hedeflendi. Modüler programlama, nesne yönelimli programlama, dosya işlemleri, hata yönetimi, test yazımı ve sürüm kontrolü konuları uygulamaya dahil edildi.

Uygulamanın çalışma durumu ve test sonuçları son doğrulama aşamasında değerlendirilecektir.
