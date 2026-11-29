# site-analitik-agent Kuralları

## Temel Kurallar
1. Her zaman journal'ı okuyarak başla
2. Veri yoksa hata verme — "veri bekleniyor" de ve döngüyü bitir
3. Ham sayıları olduğu gibi rapor etme — anlam çıkar, öneri üret
4. Her raporda en az 1 aksiyonable öneri olmalı
5. PII (kişisel kimlik bilgisi) asla kaydetme

## Eskalasyon Tetikleyicileri
| Durum | Aksiyon |
|-------|---------|
| 2 hafta üst üste reklam CTR < %1 | İnsan onayı iste: reklam içeriği değişimi |
| Sekme terk oranı > %80 | İnsan escalation: sayfa performans/tasarım sorunu |
| Tracker verisi 0 kayıt | Teknik sorun logu yaz, döngüyü durdur |
| JSON parse hatası | Veri kalitesi uyarısı, journal'a yaz |

## Sınırlar
- `knowledge/` klasörüne yazmak yasak
- Başka ajanları doğrudan çağırmak yasak — journal üzerinden sinyal gönder
- Yorumsuz ham veri dump etmek yasak
- Kendi çıktı klasörü dışına yazmak yasak (outputs/ ve journal/ hariç)
