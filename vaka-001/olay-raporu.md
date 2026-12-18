# web01: SSH kaba kuvvet sonrası ele geçirme ve olası C2 beacon \(SENTETİK EĞİTİM VAKASI\)

| Alan | Değer |
|---|---|
| Olay ID | VAKA-001 |
| Seviye | YUKSEK |
| Durum | inceleniyor |
| Tespit zamanı | 2026-12-18 03:11 \(UTC\) |
| Raporlayan | Analist \(eğitim\) |

## Özet

Bu vaka tamamen sentetiktir; veriler uret.py ile üretilmiştir ve IP'ler belge amaçlı aralıklardandır. Kurgu: web01 sunucusuna 198.51.100.7 adresinden SSH kaba kuvvet ve parola püskürtme yapıldı, ardından 'deploy' hesabıyla giriş yapıldı. Girişten yaklaşık 6 dakika sonra sunucudan 203.0.113.50 adresine dakikada bir düzenli bağlantı başladı \(beacon şüphesi\). Ayrıca 25 dakika önce 203.0.113.9 adresinden sqlmap ile web taraması ve SQL injection denemesi görüldü; bu isteklerin bir kısmı 200 yanıtı almıştır.

## Etkilenen varlıklar

- web01 \(192.0.2.10\)
- deploy hesabı

## Zaman çizelgesi

- **2026-12-18 02:55**: 203.0.113.9: sqlmap ile SQLi, XSS, dizin gezme ve hassas dosya \(.env, .git\) denemeleri; 30 adet 404 \(yol tarama\)
- **2026-12-18 03:10**: 198.51.100.7: root hesabına 9 başarısız SSH denemesi, sonra 6 farklı kullanıcıya püskürtme
- **2026-12-18 03:10-03:11**: 198.51.100.7: deploy hesabına 6 başarısız deneme
- **2026-12-18 03:11**: 198.51.100.7: deploy hesabıyla BAŞARILI giriş \(olası ele geçirme\)
- **2026-12-18 03:17**: web01 -\> 203.0.113.50: dakikada bir düzenli bağlantı başladı \(14 olay, sapma katsayısı 0.011\)

## Göstergeler (IOC, defang edilmiş)

- `198[.]51[.]100[.]7`
- `203[.]0[.]113[.]9`
- `203[.]0[.]113[.]50`
- `hxxp://203[.]0[.]113[.]50/gate[.]php`

## Alınan aksiyonlar

1. \(Kurgu\) deploy hesabı kilitlenmeli ve oturumları sonlandırılmalı
2. \(Kurgu\) 203.0.113.50 çıkış trafiği güvenlik duvarında engellenmeli

## Öneriler

1. SSH için parola girişini kapat, yalnızca anahtar kullan
2. deploy hesabının parolasını ve anahtarlarını yenile, hesabın başka yerde kullanımını incele
3. Başarılı SQLi yanıtları \(200\) için uygulama ve veritabanı kaydını incele
4. fail2ban benzeri bir engelleme ve SSH için kaynak IP kısıtı ekle
5. web01 üzerinde kalıcılık \(cron, ssh anahtarı, yeni hesap\) kontrolü yap
