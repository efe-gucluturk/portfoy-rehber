# web-saldiri

**Tek cümle:** Apache/Nginx erişim loglarında SQLi, XSS, dizin gezme, hassas dosya arama ve tarama izlerini imza ile bulur.

## Nasıl çalışır
1. "Combined" log satırını ayrıştırır.
2. URL'yi **tek ve çift kodlama** çözerek imzalara bakar (saldırganlar `%27` ve `%2527` ile gizler).
3. İmza grupları: SQLi, XSS, dizin gezme, komut enjeksiyonu, Log4Shell, hassas dosya (`.env`, `.git`), saldırı araçları (kullanıcı-aracı), login'e çok POST, çok 404.
4. **2xx yanıt** alan saldırı isteğini "başarılı olmuş olabilir" diye öne çıkarır: inceleme önceliği.

## Neden bu yaklaşım
Yalnızca "saldırı denendi" bilmek yetmez; **yanıt kodu** bunun işe yarayıp yaramadığına dair ilk ipucudur.

## Sınırları
- İmza tabanlı: gizlenmiş/yeni saldırıyı kaçırır, meşru isteği yanlış işaretleyebilir.
- POST gövdesi loglarda yok: gövdedeki saldırı görünmez.
- Sadece combined biçim.
- 200 yanıtı kesin başarı değildir (hata sayfası da 200 dönebilir).

## Mülakat soruları
- SQLi'nin loglardaki tipik izi? (`' OR 1=1`, `UNION SELECT`, kodlanmış hali.)
- Neden çift kodlamayı çözüyorsun?
- 200 ve 404 yanıtı saldırı açısından ne söyler?
- WAF ile farkı? (Bu analiz sonradan; WAF anlık engelleme.)
