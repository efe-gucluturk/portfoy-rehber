# Seçim: en güçlü 10 araç

Seçim ölçütü: bir SOC analistinin gerçek işine doğrudan dokunması, mülakatta 2 dakikada anlatılabilmesi ve birbirini tamamlaması.

| # | Araç | SOC işi | Neden seçildi |
|---|---|---|---|
| 1 | `authwatch` | SSH log analizi | En çok sorulan konu: kaba kuvvet ve "başarısızdan sonra başarılı giriş" |
| 2 | `web-saldiri` | Web log analizi | SQLi/XSS/traversal izleri, URL kodlama çözme, 2xx ile önceliklendirme |
| 3 | `beaconing-bak` | Tehdit avı | C2 beacon fikri (periyodiklik ölçümü) basit ve etkileyici |
| 4 | `windows-olay` | Windows olay günlüğü | 4625/4624/4688/1102 gibi gerçek olay kimlikleri |
| 5 | `phishlens` | E-posta analizi | Oltalama triyajı: SPF/DKIM, link uyuşmazlığı, defang |
| 6 | `sir-tara` | Sır sızıntısı | Değeri asla yazdırmayan tasarım; ikinci sızıntıyı önler |
| 7 | `sigma-esle` | Tespit mühendisliği | Sigma kuralının mantığını (selection, condition) gösterir |
| 8 | `iocayikla` | CTI | IOC çıkarma, defang, ReDoS'a dayanıklı regex |
| 9 | `olay-zaman-cizelgesi` | Olay müdahalesi | Farklı logları tek zamana birleştirir |
| 10 | `soc-simulator` | Triyaj pratiği | Escalate / yanlış alarm kararı verme alıştırması |

Yardımcı: `olay-raporu` (rapor üretimi) vaka-001'de kullanıldı.

## Seçilmeyenler ve neden

Kalan ~475 araç çoğunlukla yapılandırma denetimi, sözlük ve hesaplayıcı türü. Bunlar öğrenme için faydalı ama tek tek portföyde göstermek "toplu üretilmiş" izlenimi verir. Koleksiyon olarak `arac-seti-rehber` altında tutulur.
