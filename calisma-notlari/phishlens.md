# phishlens

**Tek cümle:** `.eml` dosyasında oltalama belirtilerini çevrimdışı arar ve 0-100 arası risk puanı verir.

## Nasıl çalışır
- Her kural bir **puan** ekler; toplam 100 ile sınırlı. Puan **25 ve üstü** ise çıkış kodu 1 (şüpheli).
- Kontroller: SPF/DKIM/DMARC sonucu, görünen ad ile adres uyuşmazlığı, Reply-To/Return-Path uyuşmazlığı, punycode, **link metni ile gerçek hedef farkı** (örnek kural +25), IP'li link, kısaltıcı, çift uzantılı ek, aciliyet ve korku dili (TR+EN).
- Linkler çıktıda **defang** edilir (`hxxp`, `[.]`), yanlışlıkla tıklanmaz.

## Güvenlik tasarımı
Linki açmaz, eki çalıştırmaz, ağ yok. Çıktıdaki kontrol/yön değiştirme karakterleri temizlenir (terminal enjeksiyonu). 10 MB üstü reddedilir.

## Sınırları
Sezgiseldir: düşük puan "güvenli" demek değildir. Başlıklar sahte olabilir. "Acil değil" gibi olumsuz ifadeler ayrıca ele alındı (yanlış alarm düzeltmesi).

## Mülakat soruları
- Oltalama e-postasında hangi 5 şeye bakarsın?
- SPF, DKIM, DMARC ne işe yarar, biri geçip biri kalırsa?
- Defang neden gerekli?
- Tek puanla karar vermek neden riskli?
- Kullanıcı "tıkladım" derse ne yaparsın? (Cihazı izole et, parola sıfırla, link/ek analizi.)
