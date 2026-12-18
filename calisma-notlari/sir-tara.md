# sir-tara

**Tek cümle:** Bir klasörde sızmış sır (anahtar, token, özel anahtar, parola) arar; bulduğu değeri **asla** açık yazdırmaz.

## Nasıl çalışır
- Desen tabanlı: özel anahtar bloğu, bulut/Git platformu anahtar biçimleri, URL içinde parola (YÜKSEK); JWT, `password=` gibi atamalar (ORTA).
- **Yanlış alarm azaltma:** `changeme`, `<YOUR_KEY>`, `${VAR}`, `xxxx` gibi yer tutucular ve **düşük entropili** değerler (< 2,5 bit/karakter) atlanır. Entropi rastgelelik ölçüsüdür; gerçek anahtarlar yüksek, "password123" düşüktür.
- **Maskeleme:** çıktıda yalnızca ilk 2 karakter ve uzunluk görünür; rapor ikinci bir sızıntı olmaz.
- `sirtara:ignore` ile bilinçli satır atlanır.

## Güvenlik tasarımı
Salt okunur, ağ yok. `.git`, `node_modules`, ikili ve büyük dosyalar, sembolik bağlantılar atlanır; 20 bin dosya sınırı.

## Sınırları
**Git geçmişini taramaz.** Daha önce commit edilmiş sır silinse bile geçmişte durur: **sırrı iptal et**, silmek yetmez. Bilinmeyen biçimli sırlar kaçabilir.

## Mülakat soruları
- Sızan anahtara ilk ne yaparsın? (İptal/rotate, sonra temizle, kullanımı denetle.)
- Entropi neden kullandın?
- Neden değeri yazdırmıyorsun?
- Bunu CI'a nasıl bağlarsın? (Çıkış kodu 1 ise iş başarısız.)
- Gitleaks/TruffleHog'dan farkı? (Onlar geçmişi de tarar; bu sade ve öğreticidir.)
