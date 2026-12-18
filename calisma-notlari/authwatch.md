# authwatch

**Tek cümle:** SSH `auth.log` içinde kaba kuvvet, parola püskürtme ve "başarısızlardan sonra başarılı giriş" arar.

## Nasıl çalışır
1. Satırları ayrıştırır (yalnızca OpenSSH `sshd` mesajları; syslog'da yıl yok, bu yüzden `--year` verilir).
2. IP başına başarısız denemeleri bir **zaman penceresinde** (varsayılan 10 dk) sayar.
3. Eşik (varsayılan **5**) aşılırsa BRUTE-FORCE.
4. Aynı IP çok sayıda **farklı kullanıcıyı** denerse (varsayılan 4) SPRAY.
5. Aynı IP eşik kadar başarısız denedikten sonra **başarılı** girerse COMPROMISE (en önemlisi).

## Neden bu eşik
Tek bir yazım hatası meşru kullanıcıda olur; 1-2 başarısızlık alarm üretmemeli. Eşik düşük tutulursa gürültü artar. Parametre olarak değiştirilebilir (`--esik`, `--pencere`).

## Sınırları
- Yavaş ve dağıtık saldırı (çok IP, düşük hız) eşiğe takılmaz.
- Sadece OpenSSH biçimi.
- Karar vermez, ipucu verir.

## Mülakat soruları
- Kaba kuvvet ile parola püskürtme farkı? (Bir hesaba çok parola, çok hesaba az parola.)
- Neden "başarılı giriş" brute-force'tan daha kritik?
- Dağıtık saldırıyı nasıl yakalardın? (Hesap bazlı sayım, kullanıcı başına başarısızlık, coğrafya/ASN.)
- Yanlış alarmı nasıl azaltırsın? (Eşik, allowlist, yazım hatası toleransı.)
- Sonraki adım ne? (Hesabı kilitle, oturumları öldür, ele geçirme sonrası kalıcılık kontrolü.)
