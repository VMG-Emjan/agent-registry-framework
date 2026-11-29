# Skill: EXPORT_QC

## Purpose
Tamamlanmış timeline'ı OpenCut'tan export etmek, çıktıyı ffprobe ile teknik olarak doğrulamak ve onay kapısına eksiksiz raporla sunmak.

## Serves Goals
- Kusursuz export (teknik kusur 0)
- Onaysız dış eylem 0 (teslim = insan onayına sunma, asla yayınlama)

## Inputs
- EDIT_EXECUTION'ın doğrulanmış timeline'ı + rapor taslağı
- Brief'in hedef format değerleri (çözünürlük, fps, süre, kapsayıcı format)

## Process
1. **Export ayarlarını doğrula.** Export panelini aç, snapshot al: çözünürlük/fps/format brief hedefiyle eşleşiyor mu? Eşleşmiyorsa düzelt, tekrar snapshot.
2. **Export'u başlat ve bekle.** İlerlemeyi izle; tarayıcı sekmesini kapatma. Export başarısız olursa bir kez tekrar dene; ikinci başarısızlıkta konsol mesajlarıyla eskale et. (Not: rewrite'ın render yolu aktif geliştirmede — kırılganlık beklenir, hata mesajını aynen kaydet.)
3. **Dosyayı yerine koy.** İnen dosyayı `outputs/renders/YYYY-MM-DD_opencut-editor-agent_<iş-adı>.<uzantı>` olarak taşı (indirme klasöründe bırakma).
4. **ffprobe doğrulaması — teslimin kalbi:**
   - Süre: brief hedefi ±1 sn içinde mi?
   - Çözünürlük + fps: brief'le birebir mi?
   - Ses akışı: mevcut mu, süresi görüntüyle uyumlu mu (kayma işareti)?
   - Dosya açılıyor mu: `ffprobe` hatasız okuyor mu, boyut makul mü (0 bayt / anormal küçük = kusur)?
   - Herhangi biri kalırsa: kusur raporuyla EDIT_EXECUTION'a veya insana dön — kusurlu dosya asla "tamam" diye sunulmaz.
5. **Görsel yoklama.** Videonun başından, ortasından, sonundan ffmpeg ile birer kare çıkar; kareleri raporda göster (siyah kare / eksik yazı / bozuk render yakalar).
6. **Raporu kapat + onay kapısı.** Rapora "Export QC" bölümünü ekle: ffprobe çıktısı, kontrol tablosu (her madde ✓/✗), üç kare, dosya yolu. Journal'a "insan onayı bekliyor" düş. **Buradan sonrası insanın: agent hiçbir platforma yüklemez.**

## Outputs
- `outputs/renders/YYYY-MM-DD_opencut-editor-agent_<iş-adı>.<uzantı>` — doğrulanmış render
- Tamamlanmış rapor: `outputs/YYYY-MM-DD_opencut-editor-agent_<iş-adı>_rapor.md`
- Journal entry: teslim + onay bekliyor

## Quality Bar
- ffprobe tablosunda ✗ varken teslim yok — istisnasız.
- Rapor, videoyu hiç izlememiş birinin ne teslim edildiğini tam anlamasına yeter: istendi→yapıldı + QC tablosu + kareler.
- "Export tamam" cümlesi yalnız 4. ve 5. adım kanıtlarıyla kurulur.

## Tools
- Playwright MCP: browser_snapshot, browser_click, browser_wait_for, browser_console_messages
- ffprobe/ffmpeg: teknik doğrulama + kare çıkarma (kurgu için DEĞİL)

## Integration
- EDIT_EXECUTION'dan timeline alır; kusur bulursa oraya geri besler.
- Teslim journal'ı `video-kalite-agent`'ın denetimine sinyal olur (o agent isterse skorlar).
