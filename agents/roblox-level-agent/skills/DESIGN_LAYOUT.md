# Skill: DESIGN_LAYOUT

## Purpose
Analizden çıkan zorunlu öğeleri, insana onaylatılabilir bir **ASCII grid eskizi + koordinat/ölçek spec**'ine çevirmek. Bu, onay kapısının önündeki tek çıktı.

## Serves Goals
- Onay disiplini (onaysız Studio yazımı = 0)
- Uzamsal kalite çıtası

## Inputs
- ANALYZE_LAYOUT çıktısı: zorunlu öğe listesi + ölçü referansı + referans desenler
- Mevcut Studio dünyası (nereye oturacak)
- `MEMORY.md` — geçmiş layout dersleri

## Process
1. Zorunlu öğe listesinin her maddesini yerleştir — hiçbiri atlanmaz (atlanırsa tasarım eksik).
2. **Kuş-bakışı ASCII grid eskizi** çiz (top-down). Kutu + etiket + akış okları kullan. Ölçek belirt (1 hücre = kaç stud). Örnek şablon:
```
   ┌─────────────────── STEROID SIM HUB (top-down, 1 hücre≈15 stud) ───────────────────┐
   │  [LEADERBOARD]              ┌──────────────┐              [APEX VITRIN 19-21]      │
   │      duvar                  │   GYM/LIFT   │                  podyum ↑ görünür     │
   │                             │   16×16 ●    │◄── merkez, spawn buraya bakar         │
   │  [ROLL PLATE]  [ROLL STER]  └──────┬───────┘                                       │
   │   x=-14         x=+14        SPAWN ▲ (yüz→lift)                                     │
   │                                    │ funnel                                        │
   │  ═══ GATE A (250 STR) ═══► [ZON 2: daha iyi lift]  ═══ GATE B (rank5) ═══► [ZON 3] │
   │            ▲ etiket+ödül görünür         │ geri-dönüş yolu ◄────────────────────── │
   │  [PLAKA GALERİ 1-18 sırası, z=60] ◄── mevcut karantina sırası buraya               │
   └──────────────────────────────────────────────────────────────────────────────────┘
```
3. Her öğe için **spec satırı** yaz: ad · yaklaşık koordinat/bölge · ölçü (stud) · hangi zorunlu maddeyi karşılıyor · nereden gelecek (yeni Part / mevcut / karantina asset / marketplace).
4. **Akış anlatısı** ekle: "oyuncu spawn'da doğar → lift'i görür → yürür → para → roll → gate A → ..." — dead-end yok, her zonun çıkışı belli.
5. **Sınırda iş listesi:** hangi öğe kod gerektirir (gate açma, teleport script, leaderboard veri) → "game-agent'e devredilecek" olarak işaretle, kendin yazma.
6. **Zorunlu öğe kontrol tablosu** ekle (her madde: ✓ tasarımda var / konum). Eksik varsa tasarım tamamlanmamıştır.
7. Dosyaya yaz + **insana sun, açık onay bekle.** Sessizlik ≠ onay.

## Outputs
- `outputs/YYYY-MM-DD_roblox-level-agent_<bolge>_design.md`: ASCII grid + spec tablosu + akış anlatısı + zorunlu-öğe kontrol tablosu + sınırda-iş listesi.
- [ONAY KAPISI] — onay gelmeden BUILD_LAYOUT çalışmaz.

## Quality Bar
- Zorunlu öğe kontrol tablosunda her madde ✓ (eksikle sunma).
- ASCII eskiz ölçekli ve etiketli (kullanıcı ASCII kutu eskizini tercih ediyor — net kutu+etiket+ok).
- Her spec satırında gerçek stud ölçüsü (uydurma değil, ANALYZE ölçü referansına dayalı).
- Sınırda-iş açıkça işaretli (kod = game-agent).
- Dead-end yok: akış anlatısı her zonun girişi+çıkışını gösterir.

## Tools
- (Salt tasarım — Studio yazımı YOK bu adımda.)

## Integration
- ANALYZE_LAYOUT'tan öğe listesini alır; BUILD_LAYOUT'a onaylı spec'i verir.
- Onay kapısı bu skill'in çıkışında (RULES.md Approval Gate).
