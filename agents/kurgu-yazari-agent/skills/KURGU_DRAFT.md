# Skill: Kurgu Draft

> **DURUM: İSKELET** — Process ve Quality Bar, insan şeması geldikten sonra doldurulacak.

## Purpose
Verilen konu/ham fikirden, video-kurgu-agent'ın işleyebileceği şemaya uyan sahne sahne kurgu dökümanı yaz.

## Serves Goals
- İlk taslak isabeti
- Downstream uyumluluk (SCRIPT_INGEST soru sormadan işleyebilmeli)

## Inputs
- Konu / ham fikir (insan veya `orchestrator/PRIORITIES.md`)
- Kurgu şeması `[ŞEMA BEKLENİYOR]`
- Varlık envanteri: `agents/video-kurgu-agent/materials/` (salt okunur)
- Stil referansı: `knowledge/` notları + Unshaped devlog stili (`Comp 1_2.mp4`)
- `MEMORY.md` — onaylanmış kurgu kalıpları

## Process
`[ŞEMA BEKLENİYOR]` — taslak akış, şema ile revize edilecek:
1. Konuyu ve stil referansını oku; hedef süre/tempo belirle.
2. Varlık envanterini tara — bu kurguda kullanılabilecek sprite/ikon/geçiş/SFX listesini çıkar.
3. Sahne dökümünü şemaya göre yaz (sahne no, amaç, kullanılan varlıklar, süre tahmini, geçiş).
4. Depoda olmayan ama gereken varlıkları `missing` bölümünde listele.
5. Şema doğrulaması yap: zorunlu alanlar eksiksiz mi?
6. Çıktıyı `outputs/` altına yaz, journal'a logla, insan onayına sun.

## Outputs
- `outputs/YYYY-MM-DD_kurgu-yazari-agent_<slug>.md` — şemaya uyan kurgu dökümanı
- Journal entry — teslim + missing varlık listesi

## Quality Bar
`[ŞEMA BEKLENİYOR]` — asgari taslak:
- Şemanın tüm zorunlu alanları dolu
- Referans verilen her varlık depoda mevcut veya `missing` işaretli
- Metin overlay talimatı YOK (video-kurgu-agent metin render etmez — insan ekler)

## Tools
- Dosya okuma/yazma (markdown); harici araç yok

## Integration
- Çıktı → (insan onayı) → video-kurgu-agent `SCRIPT_INGEST`
- Missing listesi → journal → asset-uretici-agent `REQUEST_INTAKE`
