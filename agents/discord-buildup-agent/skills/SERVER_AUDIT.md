# Skill: SERVER_AUDIT

## Purpose
Mevcut Discord sunucusunu tarayıcı üzerinden gezip kategori / kanal / rol / izin envanteri çıkarmak. Her iş öncesi çalışır; çift oluşturmayı ve yanlış hedefi önler.

## Serves Goals
- Doğruluk (yanlış hedef = 0)
- Bozmama (çift oluşturma = 0)

## Inputs
- Canlı sunucu: discord.com/app (Playwright MCP, sabit oturum)
- `MEMORY.md` — bilinen sunucu envanteri, UI quirk'leri

## Process
1. `browser_navigate` → hedef kanal URL'i (`discord.com/channels/<serverId>/<channelId>`). discord.com/app bazen ERR_TIMED_OUT verir → direkt kanal URL veya `/channels/@me` kullan. Ardından `browser_snapshot(filename:"audit.md")` — **full sunucu snapshot 50KB+, context taşırır; dosyaya kaydet + `grep` ile ref bul** (inline snapshot değil).
2. Sol kanal listesini gez: her **kategori** adını ve altındaki **kanalları** (isim + tür text/voice + sıra) kaydet.
3. Sunucu Ayarları → Roles: her **rol** adı, rengi, sırası. (Değiştirme; yalnız oku.)
4. Örnek/ilgili kanallarda kanal-bazlı **izin** (permission overwrite) var mı bak — özellikle istekle ilgili kanallarda.
5. Envanteri yapısal tabloya dök: Kategoriler → Kanallar (tür, sıra) / Roller (renk, sıra) / İzin notları.
6. Bu envanteri REQUEST_PARSE ve APPLY skill'lerinin "zaten var mı?" kontrolü için hazır tut.

## Outputs
- `outputs/YYYY-MM-DD_discord-buildup-agent_audit.md` — tam envanter (kategori/kanal/rol/izin)

## Quality Bar
- Her kategori ve altındaki her kanal listelenmiş (tür + sıra dahil).
- Her rol adı + rengi kayıtlı.
- Envanter, "bu öğe zaten var mı?" sorusuna kesin yanıt verebilecek netlikte.
- Salt-okunur: audit sırasında HİÇBİR değişiklik yapılmaz.

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click` (yalnız gezinme için), `browser_wait_for`

## Integration
- REQUEST_PARSE'a besler: parse, madde hedeflerini bu envanterle eşler.
- STRUCTURE_APPLY / ROLE_PERMISSION_APPLY duplikasyon kontrolünü bu envanterden yapar.
