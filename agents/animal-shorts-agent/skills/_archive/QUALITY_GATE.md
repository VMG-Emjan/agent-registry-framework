# Skill: Quality Gate

## Purpose
Final videoyu Gemini Vision (Flash-Lite) ile 10 kritere göre puanla; PASS (≥7.0) / REVISE kararı + düzeltme emirleri üret.

## Serves Goals
- Stabil kalite (son 3 video ort. ≥7.0, hiçbiri <6.5)

## Inputs
- `/data/animal-rescue/{row}/output.mp4`
- Gemini key (`_secrets/gemini.key`)

## Process
1. `/score {row}` çağır → ffmpeg 10 frame çıkarır → Gemini JSON rapor.
2. Kriterler (her biri 0-10): reference_similarity, hook_strength, visual_quality, animal_consistency, scene_selection, cute_funny_core_feel, caption_overlay_match, editing_rhythm, bad_or_irrelevant_scenes, watchability.
3. `overall_score` = 10 kriter ort. `decision` = PASS (≥7.0) / REVISE.
4. REVISE ise `top_issues` + `next_test_focus`'a göre TEK değişken düzelt → VIDEO_ASSEMBLY tekrar.

## Rubric (kullanıcı kararı)
- İnsan-baykuş etkileşimi POZİTİF/NÖTR (referans stilin parçası), otomatik ceza DEĞİL.
- Ceza sadece: insan ana konu / baykuş görünürlüğü düşük / rescue-shelter-drama / vlog-stock-reklam / tür tutarsızlığı.

## Outputs
- Gemini JSON rapor (overall_score, scores, top_issues, commands, next_test_focus)
- Journal: skor + karar + sıradaki odak
- Her 3 değerlendirmede Pipeline State Snapshot (key'siz)

## Quality Bar
- Maliyet ~3.5k token/skor (2.5k görsel). Gereksiz re-skor yapma.
- Aynı hata 2+ tekrar → DUR, İNSAN'a rapor (kullanıcı kuralı).
- Döngü maks 10 (kullanıcı kuralı).

## Tools
- `/score` endpoint, Gemini Flash-Lite (retry+backoff 429/500/503)

## Integration
- VIDEO_ASSEMBLY çıktısını puanlar; REVISE → Assembly'e geri besler.
- PASS videolar İNSAN final-upload onayına sunulur (agent yayın yapmaz).
