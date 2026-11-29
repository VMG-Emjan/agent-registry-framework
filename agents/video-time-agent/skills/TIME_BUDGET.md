# Skill: TIME_BUDGET

## Purpose
Sahne haritasını, toplamı hedefe birebir eşit olan bir **çıktı kare bütçesine** çevirmek ve bunu insan onayına sunmak.

## Serves Goals
- Toplam süre hedefe otursun (≤1 kare sapma)
- Geçişler bozulmasın (1× bölgeleri bütçede ayrılır)

## Inputs
- `SCENE_MAP` çıktısı: blok kare aralıkları + geçiş pencereleri + hedef sahne eşlemesi
- Hedef toplam süre
- fps

## Process

### 1. Hedef kare sayısı
`hedef_kare = round(hedef_süre × fps)`

Çoğu hedef süre kareye tam bölünmez (31.64 s @30fps = 949.2). En yakın tam sayıyı seç, **sapmayı not et ve raporla** — sessizce yuvarlama.

### 2. Sahne başına hedef kare
Her hedef sahnenin süresini kareye çevir, yuvarla. Toplam `hedef_kare`'ye eşit değilse farkı **en uzun sahneye** ekle/çıkar (oransal etkisi en küçük olan yerdir).

### 3. Sabit bölgeleri ayır
Bu bölgeler retime edilmez, kare sayıları kaynakla aynı kalır:
- **Geçiş pencereleri** (dissolve/flash/kesme) → 1×, mutlak
- **Her sahnenin son 0.2 s'i** (6 kare @30fps) → 1×, çıkış geçişini korur

Sahnenin gövde bütçesi = sahne hedefi − sabit bölgeler.

### 4. Gövde faktörü
`faktör = gövde_çıktı_kare / gövde_kaynak_kare`

| faktör | anlam | karar |
|---|---|---|
| < 1 | hızlandırma | Kare atmak yerine hızlandır — seam bırakmaz. %15'e kadar gözle fark edilmez. |
| 1.0 – 2.0 | yavaşlatma | Düz `setpts` yeter |
| > 2.0 | ağır yavaşlatma | **Düz yavaşlatma kullanma.** Yavaşlat + dondur uygula. |

### 5. Yavaşlat + dondur (faktör > 2)
Sahneyi üçe böl:
1. **Gövde**: kaynak animasyon ~1.5× yavaş
2. **Hold**: gövdenin son karesi, kalan süre kadar dondurulur
3. **Kuyruk**: son 0.2 s, 1×

`hold_kare = sahne_hedefi − gövde_çıktı − kuyruk − geçiş`

Dondurulacak kare, kuyruğun **bir öncesidir** (kuyruk onu tekrar oynatmasın).

### 6. Toplamı doğrula
Tüm parça çıktı karelerinin toplamı `hedef_kare`'ye **birebir** eşit olmalı. Eşit değilse tabloyu düzelt; `RETIME_BUILD`'e geçme.

### 7. Onaya sun
Kullanıcıya iki tablo:

**Kare bütçesi**
| sahne | kaynak (s) | çıktı (s) | çıktı kare | işlem |
|---|---|---|---|---|

**Riskler** — bunlar yazılmadan onay istenmez:
- Uzatmanın yüzde kaçı tek sahneye biniyor
- O sahnede yeterli hareket var mı, yoksa uzun statik bölge mi oluşacak
- Faktörü 1.5×'i aşan veya 0.85×'in altına inen sahneler

Ardından **dur ve açık onay bekle.** Sessizlik onay değildir.

## Outputs
- Kare bütçesi tablosu (`RETIME_BUILD` için `PIECES` listesinin kaynağı)
- Risk notu
- Onay kaydı (kim, ne zaman, hangi tabloyu onayladı)

## Quality Bar
- Parça kare toplamı = hedef kare, birebir
- Her geçiş penceresi bütçede 1× işaretli
- Her sahnenin son 0.2 s'i bütçede 1× işaretli
- Faktör > 2 olan hiçbir sahne düz yavaşlatmaya bırakılmamış
- Risk notu yazılı ve sayısal

## Tools
Hesap; harici araç yok. Aritmetiği yazılı göster — kullanıcı denetleyebilmeli.

## Integration
`SCENE_MAP`'ten girdi alır, onaydan sonra `RETIME_BUILD`'i besler. Onay yoksa akış burada durur.
