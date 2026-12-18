# iocayikla

**Tek cümle:** Serbest metinden IOC'leri (IP, alan adı, URL, e-posta, hash, CVE) çıkarır; defang'li yazımları çözer.

## Nasıl çalışır
- `hxxp`, `[.]`, `(dot)`, `(at)` gibi **defang** yazımlarını düzeltip bulur, çıktıda tekrar defang eder.
- Varsayılan olarak yalnızca **genel (global) IP'leri** alır; özel/yerel IP'ler `--ozel-ip` ile dahil edilir. Belge amaçlı IP aralıkları bu yüzden varsayılanda çıkmaz (vaka-001'de görüldü).
- Çıktı: metin, JSON, CSV.

## İyi tasarım noktaları
- **ReDoS düzeltmesi:** alan adı/e-posta regex'i önce felaket geri izleme yapıyordu (kötü girdide 20 sn+); doğrusal hale getirildi (yaklaşık 0,02 sn) ve testle korundu.
- **CSV enjeksiyonu:** `=`, `+`, `-`, `@` ile başlayan değerler etkisizleştirilir (Excel formülü çalışmasın).

## Sınırları
Regex tabanlıdır; geçerli olmayan TLD'leri (`.example`) atlar, her IOC'yi yakalamaz. Hiçbir şeyi sorgulamaz (itibar sorgusu yok).

## Mülakat soruları
- IOC nedir, IOA'dan farkı? (Gösterge vs. davranış.)
- Defang neden yapılır?
- ReDoS nedir, nasıl buldun, nasıl çözdün?
- IOC'ler neden çabuk eskir? (Altyapı değişir; davranış tespiti daha kalıcıdır.)
