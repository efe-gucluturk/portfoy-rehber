# windows-olay

**Tek cümle:** Windows Güvenlik günlüğü XML dışa aktarımında saldırı davranışına işaret eden olay kimliklerini bulur.

## Bakılan olaylar
| Kimlik | Anlam |
|---|---|
| 4625 | Başarısız giriş; aynı kaynaktan yığın = kaba kuvvet (4+ farklı hesap = püskürtme) |
| 4624 (tip 3/10) | Ağ ya da RDP ile uzaktan başarılı giriş |
| 4720 | Yeni kullanıcı hesabı |
| 4728 / 4732 / 4756 | Ayrıcalıklı gruba ekleme |
| 1102 / 104 | Günlük silindi (iz örtme) |
| 4688 | Süreç oluşturma: bilinen kötü amaçlı araç adları |
| 4697 / 7045 | Yeni servis kuruldu (kalıcılık) |

## Güvenlik tasarımı
`DOCTYPE`/`ENTITY` içeren XML reddedilir (XXE ve "billion laughs"). Çıktıdan kontrol karakterleri temizlenir.

## Sınırları
- `.evtx` doğrudan okunmaz; önce `wevtutil` ile XML'e aktarılır.
- 4688 için komut satırı denetimi açık olmalı.
- Yalnızca listedeki kimlikler.

## Mülakat soruları
- 4624 tip 2, 3, 10 farkı? (Etkileşimli, ağ, RDP.)
- Günlük silinmesi neden yüksek önem? (Saldırgan iz siliyor.)
- 4720 + 4732 birlikte ne anlatır? (Hesap oluşturup yönetici yapma = kalıcılık.)
- XML ayrıştırırken neden DOCTYPE'ı reddettin?
