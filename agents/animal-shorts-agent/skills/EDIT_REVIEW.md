# Skill: Edit Review

**Serves:** Edit skorunun okunması → bir sonraki videoda TEK değişkenli iyileştirme.

**Golden rule:** Puanı kullanıcı verir. Agent puan uydurmaz, kendi kendini değerlendirmez, "bence 8" demez.

## When to run
Kullanıcı bir `{row}/edit_score.md` dosyasını doldurduğunu söyledi veya dosyada puan alanları dolu.

## Form (build sonunda otomatik üretilir)

```
## 1. Ritim & sıra          Puan: __   Not: ...
## 2. Overlay & yazı düzeni Puan: __   Not: ...
## 3. Kadraj & geçişler     Puan: __   Not: ...
## 4. Müzik & ses           Puan: __   Not: ...
## Ortalama:
## Bir sonraki videoda düzeltilecek TEK şey:
```

Host yolu: `%USERPROFILE%\Desktop\Veri Analizi\n8n\animal-rescue\{row}\edit_score.md`
Dolu bir form ASLA üzerine yazılmaz.

## Steps

### 1. Oku
Formu ve aynı row'un `build.json`'ını birlikte oku — puan ile o videoda fiilen ne yapıldığı eşleşmeli.

### 2. En düşük ekseni seç
Birden fazla eksen eşit düşükse kullanıcının "düzeltilecek TEK şey" satırı belirleyicidir. O da boşsa kullanıcıya sor.

### 3. Tek değişken belirle
Eksenden aksiyona harita — her satır TEK değişiklik:

| Düşen eksen | Muhtemel kök neden | Tek değişken |
|---|---|---|
| Ritim & sıra | Açılış zayıf / kapanış sönük | Sıra kuralı (hook metriği) veya kullanıcıdan farklı klip kesimi iste |
| Ritim & sıra | Video uzun/kısa hissediyor | Klip sayısı veya kullanıcının kesim süresi — **kod kesmiyor**, kullanıcıya söyle |
| Overlay & yazı | Caption okunmuyor / taşıyor | Punto, satır aralığı veya caption uzunluğu (28 karakter sınırı) |
| Overlay & yazı | Başlık bandı bastırıyor | Band opaklığı / punto |
| Kadraj & geçişler | Bulanık bant çok yer kaplıyor | **Kod değil kaynak sorunu** — dikey klip iste; kırpma önerisi kullanıcı kararı |
| Kadraj & geçişler | Geçişler sert | Geçiş efekti ekleme önerisi (şu an düz kesim) |
| Müzik & ses | Sessiz boşluk duyuluyor | Müzik KAPALI (kural 6b) — bed geri getirme. Tek değişken: klip içi duraklaması olmayan klip seç (`silencedetect` ile ölç) |
| Müzik & ses | Klip sesi gürültülü/susuk | **Motora eleme kapısı EKLEME** (kural 6e, 2026-09-08 — ikincil eleme yasak). Tek değişken = başka klip seç |

### 4. Uygula ve ölç
- Değişikliği yap (server.js veya build parametresi).
- **Aynı klip setiyle** yeni bir row'a build al — böylece fark editen değişiklikten gelir, kliplerden değil.
- Kullanıcıdan yeni formu iste.

### 5. Karar
| Sonuç | Aksiyon |
|---|---|
| Eksen yükseldi | Değişikliği kalıcı yap, `MEMORY.md`'ye "Confirmed Pattern" olarak yaz |
| Eksen aynı/düştü | Değişikliği GERİ AL, `MEMORY.md`'ye "başarısız hipotez" olarak yaz, **DUR ve İNSAN'a sor** |
| Aynı eksen 2 videoda üst üste düşük | DUR, kök nedeni raporla, kendi başına üçüncü denemeye geçme |

### 6. Logla
`journal/entries/`: row, düşen eksen, yapılan tek değişiklik, sonuç. Key yazma.

## Tuzaklar
- Aynı anda iki değişken oynatılırsa hangisinin işe yaradığı ölçülemez — geçmişte bu, düzeltmelerin whack-a-mole'a dönmesine yol açtı.
- Bazı eksenler KOD ile çözülmez (kadraj = kaynak klip yatay, ritim = kullanıcının kesimi). Kök neden kaynaktaysa kod değiştirme, kullanıcıya söyle.
- Kullanıcı sözlü olarak "şu kötüydü" derse forma yaz (kullanıcı adına puan uydurmadan, notu aktararak) ve öyle ilerle.
