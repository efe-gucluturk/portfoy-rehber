"""Vaka-001 için SAHTE (sentetik) log verisi üretir. Tüm IP'ler belge amaçlı aralıklardandır.
Rastgelelik sabit tohumludur: her çalıştırmada aynı dosyalar çıkar."""
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

rnd = random.Random(1337)
out = Path(sys.argv[1] if len(sys.argv) > 1 else "veri")
out.mkdir(exist_ok=True)
SALDIRGAN = "198.51.100.7"      # SSH kaba kuvvet + sonra giriş
TARAYICI = "203.0.113.9"        # web tarama / SQLi
C2 = "203.0.113.50"             # beacon hedefi (sentetik)
SUNUCU = "192.0.2.10"           # kurban sunucu
T0 = datetime(2026, 12, 18, 2, 50, 0)


def syslog(t, msg):
    return f"{t.strftime('%b %d %H:%M:%S')} web01 sshd[2211]: {msg}"


def clf(t, ip, req, code, ua="Mozilla/5.0"):
    return f'{ip} - - [{t.strftime("%d/%b/%Y:%H:%M:%S")} +0000] "{req}" {code} 512 "-" "{ua}"'


# ---- SSH ----
ssh = []
t = datetime(2026, 12, 18, 3, 10, 0)
for i in range(9):  # root'a kaba kuvvet
    ssh.append(syslog(t, f"Failed password for root from {SALDIRGAN} port {40000 + i} ssh2"))
    t += timedelta(seconds=rnd.randint(2, 4))
for u in ("admin", "test", "oracle", "ubuntu", "postgres", "ftpuser"):  # püskürtme
    ssh.append(syslog(t, f"Failed password for invalid user {u} from {SALDIRGAN} port {41000} ssh2"))
    t += timedelta(seconds=3)
for i in range(6):  # deploy hesabına deneme
    ssh.append(syslog(t, f"Failed password for deploy from {SALDIRGAN} port {42000 + i} ssh2"))
    t += timedelta(seconds=3)
t += timedelta(seconds=20)
ssh.append(syslog(t, f"Accepted password for deploy from {SALDIRGAN} port 42010 ssh2"))
GIRIS = t
# meşru kullanıcı gürültüsü
ssh.append(syslog(datetime(2026, 12, 18, 3, 1, 0), "Accepted publickey for efe from 192.0.2.77 port 50122 ssh2"))
ssh.append(syslog(datetime(2026, 12, 18, 3, 2, 10), "Failed password for efe from 192.0.2.77 port 50130 ssh2"))
ssh.sort(key=lambda s: datetime.strptime("2026 " + s[:15], "%Y %b %d %H:%M:%S"))
(out / "auth.log").write_text("\n".join(ssh) + "\n", encoding="utf-8")

# ---- Web ----
web = []
t = T0
for yol in ("/", "/hakkimizda", "/urunler", "/iletisim", "/", "/urunler?sayfa=2"):
    web.append(clf(t, f"192.0.2.{rnd.randint(100, 120)}", f"GET {yol} HTTP/1.1", 200))
    t += timedelta(seconds=rnd.randint(5, 40))
t = datetime(2026, 12, 18, 2, 55, 0)
saldiri = [
    ("GET /urun?id=1%27%20OR%20%271%27%3D%271 HTTP/1.1", 200),
    ("GET /urun?id=1%20UNION%20SELECT%20username,password%20FROM%20users-- HTTP/1.1", 200),
    ("GET /ara?q=%3Cscript%3Ealert(1)%3C/script%3E HTTP/1.1", 200),
    ("GET /../../../../etc/passwd HTTP/1.1", 400),
    ("GET /.env HTTP/1.1", 404),
    ("GET /.git/config HTTP/1.1", 404),
    ("GET /wp-config.php.bak HTTP/1.1", 404),
]
for req, code in saldiri:
    web.append(clf(t, TARAYICI, req, code, "sqlmap/1.7"))
    t += timedelta(seconds=2)
for i in range(30):  # çok 404 = yol tarama
    web.append(clf(t, TARAYICI, f"GET /yonetim{i}.php HTTP/1.1", 404, "sqlmap/1.7"))
    t += timedelta(seconds=1)
web.sort(key=lambda s: datetime.strptime(s.split("[")[1].split(" ")[0], "%d/%b/%Y:%H:%M:%S"))
(out / "access.log").write_text("\n".join(web) + "\n", encoding="utf-8")

# ---- Bağlantı kayıtları: beacon + gürültü ----
rows = ["zaman,kaynak,hedef"]
t = GIRIS + timedelta(minutes=6)
for i in range(14):
    rows.append(f"{t.strftime('%Y-%m-%dT%H:%M:%SZ')},{SUNUCU},{C2}")
    t += timedelta(seconds=60 + rnd.choice((-1, 0, 0, 1)))
t = datetime(2026, 12, 18, 3, 0, 0)
for i in range(25):  # meşru, düzensiz trafik
    t += timedelta(seconds=rnd.randint(20, 400))
    rows.append(f"{t.strftime('%Y-%m-%dT%H:%M:%SZ')},192.0.2.20,203.0.113.80")
rows[1:] = sorted(rows[1:])
(out / "baglanti.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")

# ---- Analist notu (defang'li IOC'ler) ----
(out / "analist-notu.txt").write_text(
    "03:25 civarı web01 sunucusundan hxxp://203[.]0[.]113[.]50/gate.php adresine düzenli çıkış bağlantısı görüldü.\n"
    "SSH girişi 198[.]51[.]100[.]7 adresinden yapıldı; web taraması 203[.]0[.]113[.]9 adresinden geldi.\n"
    "İlgili alan adı: yonetim-panel[.]example, bildirim: soc(at)example[.]com\n"
    "Şüpheli dosya özeti (SHA256, sentetik): " + "ab" * 32 + "\n",
    encoding="utf-8",
)
print("Üretildi:", ", ".join(sorted(p.name for p in out.iterdir())))
