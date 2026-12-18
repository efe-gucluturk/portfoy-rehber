# sigma-esle

**Tek cümle:** Basit bir Sigma kuralını JSONL olay dosyasıyla eşleştirir; Sigma'nın `selection` ve `condition` mantığını gösterir.

## Sigma nedir
Tespit kurallarını SIEM'den bağımsız yazmak için ortak YAML biçimi. Kural `logsource` (hangi log), `detection` (ne aranır) ve `condition` (seçimler nasıl birleşir) içerir.

## Nasıl çalışır
- Desteklenen değiştiriciler: eşitlik (joker `*` `?`), `contains`, `startswith`, `endswith`, `all`.
- `condition`: `and`, `or`, `not`, parantez, `1 of ...`, `all of ...`.
- Kural bozuksa (`condition` yok, tanımsız seçim) **YÜKSEK** uyarı; desteklenmeyen özellik (`|re`, agregasyon) **ORTA**.
- Çıkış kodu: eşleşme varsa 1.

## Sınırları
Tek kural, büyük/küçük harf duyarsız, regex ve agregasyon yok. Gerçek iş için `sigmac`/`pySigma` kullanılır; bu araç **mantığı öğretir**.

## Mülakat soruları
- Sigma'nın avantajı? (Taşınabilir kural; SIEM'e çevrilir.)
- `selection` ve `condition` farkı?
- İyi bir tespit kuralı neye benzer? (Düşük yanlış alarm, açık amaç, MITRE eşlemesi, test edilmiş.)
- Kuralın yanlış alarmını nasıl azaltırsın? (Filtre/istisna seçimi, ortam bilgisi.)
