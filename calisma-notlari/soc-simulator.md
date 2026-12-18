# soc-simulator

**Tek cümle:** Terminalde SOC L1 alarm triyajı alıştırması: her alarmda **yükselt (E)** ya da **yanlış alarm (F)** kararı verirsin.

## Nasıl çalışır
- 24 senaryo (13 yükselt, 11 yanlış alarm), `scenarios.json` içinde.
- Doğru karar 2 puan, ipucu kullanırsan 1 puan; ardından **gerekçe** gösterilir.
- Kendi senaryonu ekleyebilirsin (`id`, `baslik`, `alarm`, `ipucu`, `karar`, `aciklama`).

## Neden değerli
Triyaj, junior SOC'un asıl işidir. Araç bunu tekrarlı pratiğe çevirir; gerekçeleri okumak karar mantığını öğretir.

## Sınırları
Gerçek SOC'ta karar **bağlama** bağlıdır (varlık kritikliği, kullanıcı, saat). Buradaki cevaplar öğretici varsayımlardır.

## Kendi katkın (asıl değer)
Senaryo sayısını artır: kendi gördüğün ya da okuduğun vakalardan yeni senaryo yaz. Bu, aracı "benim projem" yapar.

## Mülakat soruları
- Bir alarmı yükseltme kararında neye bakarsın? (Varlık, kullanıcı, tekrar, bağlam, kanıt.)
- Yanlış alarm ile yanlış negatifin maliyeti?
- Alarm yorgunluğu nedir, nasıl azaltılır?
