# olay-zaman-cizelgesi (+ olay-raporu)

**Tek cümle:** Farklı log dosyalarını tek bir UTC zaman çizelgesinde birleştirir; "önce ne, sonra ne oldu" sorusunu yanıtlar.

## Nasıl çalışır
- Biçimler: ISO-8601, syslog (`--year` gerekir), Apache/Nginx, epoch.
- Tüm zamanlar **UTC**'ye çevrilir; zaman dilimi yoksa UTC varsayılır (`--tz-saat` ile düzeltilir).
- Zamanı okunamayan satır atlanır ve sayısı bildirilir (sessizce kaybolmaz).
- Çıktı: metin, CSV, HTML. HTML'de değerler escape edilir (log içindeki `<script>` çalışmaz).

## olay-raporu
JSON'dan Markdown olay raporu üretir: künye, özet, etkilenenler, çizelge, IOC (defang), aksiyonlar, öneriler. Markdown/HTML özel karakterleri etkisizleştirilir.

## Sınırları
Çok satırlı kayıtlar (stack trace) atlanır. Saat dilimi tahmini yapılmaz.

## Mülakat soruları
- Olay incelemesinde neden tek bir zaman çizelgesi?
- Saat dilimi hatası ne bozar? (Sıra yanlış olur, neden-sonuç ters görünür.)
- İyi bir olay raporunda neler olmalı?
- Log içindeki kötü amaçlı içerik rapora nasıl bulaşabilir? (HTML/CSV enjeksiyonu.)
