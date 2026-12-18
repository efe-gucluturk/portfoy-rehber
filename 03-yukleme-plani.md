# Yükleme planı

Bu plan uygulandı: 10 araç, bu rehber ve koleksiyon dizini GitHub'a yüklendi. Kalan araçlar yalnızca yerelde tutuluyor.

## Önerilen yapı

1. **10 seçili araç: ayrı depolar.** Her biri kendi README, test ve örnek dosyasıyla zaten hazır. Depo açıklaması tek cümle.
2. **`portfoy-rehber`: bu klasör.** Seçim gerekçesi, çalışma notları ve vaka-001. Profilde sabitlenecek depo bu olmalı.
3. **`arac-seti-rehber`: koleksiyon.** Kalan araçların dizini (`TUM-ARACLAR.md`). Araçlar ayrı ayrı yüklenmez; istenirse sonra tek tek eklenir.

## Yüklemeden önce kontrol listesi

- [ ] `sir-tara` ile klasörü tara. Bilinen bulgular yalnızca sahte örneklerdir.
- [ ] Commit yazarı gizlilik adresi (`...@users.noreply.github.com`), gerçek e-posta değil.
- [ ] README'de gerçek kişi, kurum ya da hesap adı yok.
- [ ] Testler geçiyor (`python -m unittest discover -s tests`).
- [x] Depolar önce özel başlatıldı; kontrolden sonra herkese açıldı.
- [ ] Profilde "yapay zekâ destekli geliştirildi" bilgisini saklama; mülakatta "ne öğrendim, neyi değiştirdim" anlatabilmen yeterli.

## Mülakata hazırlık

Her araç için `calisma-notlari/` içindeki soruları kendi kelimelerinle cevapla. Cevaplayamadığın aracı portföyden çıkar.
