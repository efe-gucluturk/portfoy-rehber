# Vaka-001: SSH kaba kuvvet, ele geçirme ve beacon şüphesi (sentetik)

> **Bu vaka tamamen kurgudur.** Loglar `uret.py` ile üretildi (sabit tohum, her çalıştırmada aynı dosyalar). Tüm IP'ler belge amaçlı aralıklardandır (RFC 5737). Gerçek bir kurum, kişi ya da sistem yoktur.

## Senaryo

`web01` adlı bir web sunucusu var. Elimizde dört kaynak var: SSH logu, web erişim logu, ağ bağlantı kayıtları ve bir analist notu. Soru: **Ne oldu, ne zaman oldu, sunucu ele geçirildi mi?**

## Yöntem: araçlar sırayla

| Adım | Soru | Araç | Bulgu |
|---|---|---|---|
| 1 | SSH'ta saldırı var mı? | `authwatch` | `198.51.100.7`: **COMPROMISE** (başarısız denemeler sonrası `deploy` ile giriş), **BRUTE-FORCE** ve **SPRAY** |
| 2 | Web tarafında ne var? | `web-saldiri` | `203.0.113.9`: SQLi, XSS, dizin gezme, `.env`/`.git` arama, `sqlmap`, yol tarama. **2xx yanıt var**, yani bazıları başarılı olmuş olabilir |
| 3 | Giriş sonrası sunucu ne yaptı? | `beaconing-bak` | `192.0.2.10 -> 203.0.113.50`: 14 olay, ortalama aralık 60,2 sn, sapma katsayısı **0,011** (çok düzenli, C2 beacon şüphesi) |
| 4 | Hepsi hangi sırayla oldu? | `olay-zaman-cizelgesi` | İki log tek çizelgede: önce web taraması, sonra SSH, sonra çıkış trafiği |
| 5 | Göstergeleri çıkar | `iocayikla` | URL, e-posta, SHA-256 (ve `--ozel-ip` ile IP'ler) |
| 6 | Raporla | `olay-raporu` | [olay-raporu.md](olay-raporu.md) |

Ham çıktılar: [arac-ciktilari.txt](arac-ciktilari.txt). Birleşik çizelge: [zaman-cizelgesi.csv](zaman-cizelgesi.csv).

## Yorum (analist gözüyle)

1. **Zincir:** Web taraması `02:55`, SSH saldırısı `03:10`, başarılı giriş `03:11`, düzenli giden bağlantı `03:17`. Giriş ile beacon arasındaki ~6 dakika, tek tek bakıldığında kaçırılabilecek bir bağlantıdır; çizelge bunu görünür kılar.
2. **En kritik bulgu COMPROMISE:** Brute-force tek başına gürültüdür, internete açık her SSH'ta olur. Asıl alarm "başarısız denemelerden sonra başarılı giriş"tir.
3. **Beacon güçlü ama kesin değil:** Sapma katsayısının 0,011 olması otomasyonu düşündürür. NTP ya da sağlık kontrolü de bu kadar düzenli olabilir; hedefin ne olduğuna bakmak gerekir.
4. **Web ve SSH aynı saldırgan olmayabilir:** İki farklı IP. Bağlantı kurmak için ek kanıt gerekir (aynı ASN, zaman örtüşmesi); elimizde yok, o yüzden raporda ayrı tutuldu.

## Araçların kaçırdıkları ve sınırlar

- **`iocayikla` varsayılan modda belge amaçlı IP'leri çıkarmaz** (genel IP saymaz). Bu vakada IP'ler yalnızca `--ozel-ip` ile geldi. Gerçek (genel) IP'lerde sorun olmaz.
- **`yonetim-panel[.]example` alan adı çıkmadı:** `.example` geçerli bir TLD değil, araç bunu atlıyor.
- **`authwatch` meşru kullanıcıyı işaretlemedi:** `192.0.2.77` bir yazım hatası yaptı, uyarı çıkmadı. Bu istenen davranış (eşik 5).
- **Kök neden bilinmiyor:** Araçlar "ne oldu"yu gösterir, `deploy` parolasının nasıl zayıfladığını göstermez. Bu bir sonraki adımdır.

## Yeniden üretme

```
python uret.py veri
cd ../../authwatch && python authwatch.py ../portfoy-rehber/vaka-001/veri/auth.log --year 2026
```
