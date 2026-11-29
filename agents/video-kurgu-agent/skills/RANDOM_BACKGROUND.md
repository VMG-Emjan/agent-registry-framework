# RANDOM_BACKGROUND — Rasgele Arka Plan

## Amaç

Belirli zaman kesitlerinde boş, düz veya nötr arka plan yerine tek bir ortak kaynak videodan rasgele bir kesit kullan.

## Kaynak

`%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Rasgele Arkaplan.mp4`

Kaynak özellikleri (ölçüldü): 640×360, 24 FPS, 119,5 saniye, sesli.

Bu dosya arka plan havuzudur. Kullanıcı başka bir arka plan videosu vermedikçe rasgele arka plan bu dosyadan alınır.

## Referans

Bu kuralın nasıl göründüğünün örnekleri:

- `%USERPROFILE%\Desktop\AE TEXT KOYMA\SOSYAL MEDYA\1.mp4`
- `%USERPROFILE%\Desktop\AE TEXT KOYMA\SOSYAL MEDYA\2.mp4`

Referanslarda gözlenen davranış:

- Arka plan bulanık ve dikey kadraja kırpılmış oyun dünyası görüntüsüdür.
- Ön plan öğeleri (karakter, panel, bar, mockup kutusu) arka planın üstünde okunur kalır.
- Farklı sahneler kaynağın farklı kesitlerini kullanır; aynı görüntü art arda tekrar etmez.
- Logo açılışı ve outro arka plan almaz; siyah kalır.

## Ne zaman kullanılır

- Sahnenin arkası boş, düz renk veya nötr kalacaksa.
- Ön planda karakter, panel veya UI öğesi var ve arkası doldurulacaksa.
- Kullanıcı bir aralık için açıkça rasgele arka plan istediğinde.

## Ne zaman kullanılmaz

- Sahnenin arka planı zaten kullanıcının verdiği bir materyalse. Rasgele arka plan gerçek materyalin yerine geçmez.
- Logo açılışında ve outro aralığında.
- Kullanıcı o aralık için siyah, düz renk veya belirli bir arka plan istediyse.
- Eksik materyalin yerini doldurmak için. Eksik materyal `ASSET_RESOLVE.md` kuralıyla bildirilir ve aralık atlanır; sessizce arka planla kapatılmaz.

## Kesit seçimi

1. Her arka plan kullanan aralık için kaynaktan bağımsız bir başlangıç ofseti seç.
2. Ofset `0` ile `119,5 − aralık süresi` arasında olmalıdır; kaynak sonunu taşırma.
3. Aynı ofseti aynı videoda tekrar kullanma; kesitler çakışmasın.
4. Ofset seçimi rasgeledir ama kayıtlıdır: hangi aralığın hangi ofseti aldığını teslim notunda yaz. Böylece kullanıcı bir kesiti beğenmezse yalnız o ofset değiştirilir.
5. Aralık süresi kaynaktan uzunsa kaynağı döngüye alma; kesiti yavaşlatma yerine aralığı iki farklı ofsete böl.

## İşleme

- Ses: kaynağın sesi daima kapalıdır. Arka plan videosunun sesi asla final videoya girmez.
- Kadraj: hedef çözünürlüğe `cover` mantığıyla kırp; ölçek bozma, siyah bant bırakma.
- Bulanıklık zorunludur. 640×360 kaynak 1080×1920 kadrajda yaklaşık 5× büyütülür; bulanıklık stil tercihi değil, büyütme yumuşatmasıdır. Referanstaki gibi arka plan detayı okunmaz olmalı, ön plan öğesiyle yarışmamalıdır.
- Ön planın okunurluğu için arka plan hafif karartılabilir veya doygunluğu düşürülebilir.
- Arka plan hareketi kaynağın kendi hareketidir. Ek zoom veya kayma isteniyorsa `ANIMATION_QUALITY.md` yumuşaklık rejimi uygulanır.
- Ön plan öğesi ile arka plan arasında sert kenar bırakma.

## Doğrulama

Teslimden önce:

- Arka plan sesinin final videoya karışmadığını doğrula.
- Hiçbir arka plan kesitinin kaynak süresini taşmadığını doğrula.
- Aynı kesitin iki farklı aralıkta tekrar etmediğini doğrula.
- Logo ve outro aralıklarında arka plan olmadığını doğrula.

## Teslim notu biçimi

```text
t4-t9:   rasgele arka plan — kaynak ofset 41,0 sn
t12-t16: rasgele arka plan — kaynak ofset 88,5 sn
t20-t24: arka plan yok — kullanıcı materyali kullanıldı
```
