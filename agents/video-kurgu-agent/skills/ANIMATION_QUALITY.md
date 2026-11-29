# ANIMATION_QUALITY — Yumuşak Animasyon Standardı

## Varsayılan rejim

Yeni veya revize edilen animasyonlarda yumuşak ve kontrollü hareket kullan.

| Parametre | Varsayılan |
|---|---|
| Giriş süresi | 0,8–1,0 saniye |
| Spring | `damping: 200`, yeterli `durationInFrames` |
| Hareket | Fade + kısa mesafe |
| Ölçek | Küçük ve kontrollü değişim |
| Stagger | 0,30 saniye |
| Stagger aralığı | 0,25–0,40 saniye |
| Çıkış | Kullanıcı istemedikçe ani kaybolma yok |

## Uygulama

- Ana öğeyi önce, bağlı öğeleri 0,30 saniye arayla getir.
- Ekranı boydan boya geçen sert slide yerine kısa hareket ve fade kullan.
- Zıplama veya bouncy spring kullanma; kullanıcı açıkça eğlenceli/zıplayan hareket isterse istisna uygula.
- Kaynak videodaki mevcut animasyon korunacaksa kullanıcının istediği bölge dışında hareket dilini değiştirme.
- Metin animasyonu üretme; bu agent metin render etmez.

## Remotion örneği

```tsx
const progress = spring({
  frame: frame - startFrame,
  fps,
  config: { damping: 200 },
  durationInFrames: Math.round(0.9 * fps),
});

const opacity = progress;
const translateY = interpolate(progress, [0, 1], [36, 0]);
const scale = interpolate(progress, [0, 1], [0.96, 1]);
```

## Kontrol

- Giriş 0,8 saniyeden kısa mı?
- Öğeler aynı anda mı geliyor?
- Hareket mesafesi gereksiz uzun mu?
- Ani zıplama veya sert duruş var mı?
- Kullanıcının korumak istediği mevcut animasyon bozuldu mu?
