# Skill — REMOTION_BUILD

## Amaç

Her animasyonu bağımsız, sürüm-kilitli, parametreli ve yeniden render edilebilir bir Remotion projesi olarak üretmek.

## Prosedür

1. Paket `scripts/scaffold_project.py` ile `_source/<slug>/` oluştur; var olan klasörün üzerine yazma.
2. `package.json` ve lockfile sürümlerini koru. `node_modules` teslim etme.
3. Assetleri projenin `public/assets/` alanına kopyala, hash manifesti oluştur ve mutlak kaynak yoluna runtime bağımlılığı bırakma.
4. İçeriği tek dev bileşene yığma:
   - `src/components/`: yeniden kullanılabilir görsel parçalar;
   - `src/compositions/`: sahne bağlama;
   - `src/lib/`: tip, motion token ve matematik;
   - `jobs/`: props/spec.
5. Root arka planı alfa işinde şeffaf bırak. Preview için checkerboard ayrı kompozisyondur; mastera preview fonu sızmaz.
6. Tüm değişkenleri typed props/defaultProps üzerinden yönet. Windows'ta uzun inline JSON yerine props dosyası kullan.
7. Sıra: typecheck → compositions listesi → kilit stiller → kısa test renderı → final render.

## Kabul kapısı

- `npm run typecheck` sıfır hata.
- Kompozisyon ölçü/FPS/kare sayısı job spec ile aynı.
- Aynı commit/config iki renderda aynı kareleri verir.
- Kaynak proje, asset manifesti ve job props final renderla birlikte teslimdir.

