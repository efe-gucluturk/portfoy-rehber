# beaconing-bak

**Tek cümle:** Kaynak-hedef çiftlerinin bağlantı aralıklarının ne kadar düzenli olduğunu ölçerek C2 beacon adaylarını bulur.

## Nasıl çalışır
1. Her kaynak-hedef çifti için zaman damgalarını sıralar, ardışık **aralıkları** hesaplar.
2. **Sapma katsayısı** = aralıkların standart sapması / ortalaması (`pstdev / mean`). Küçük değer = çok düzenli.
3. En az 6 olay ve katsayı **< 0,10** ise YÜKSEK; **< 0,25** ise ORTA (jitter'lı beacon olasılığı).

## Neden bu yaklaşım
İnsan trafiği düzensizdir; otomatik implant ise saatli çalışır. Saldırganlar jitter ekler, o yüzden ikinci (gevşek) eşik var. Vaka-001'de katsayı 0,011 çıktı.

## Sınırları
- NTP, sağlık kontrolü, güncelleme denetimi de periyodik: **yanlış alarm**. Allowlist gerekir.
- Çok yüksek jitter'ı kaçırır; yalnızca zaman bakar, veri boyutuna bakmaz.
- En fazla 20000 satır.

## Mülakat soruları
- Beacon nedir, jitter ne işe yarar?
- Sapma katsayısı neden standart sapmadan iyi? (Ölçekten bağımsız: 5 sn ve 1 saat aralık karşılaştırılabilir.)
- Meşru periyodik trafiği nasıl ayırırsın? (Hedef itibarı, allowlist, süreç bilgisi.)
- Başka hangi sinyallerle birleştirirsin? (Sabit paket boyutu, nadir hedef, DNS anormalliği.)
