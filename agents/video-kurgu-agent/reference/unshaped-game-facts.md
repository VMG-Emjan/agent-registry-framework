# Unshaped — Oyun Gerçekleri (kurgu referansı)

Kaynak: https://game.example.com/ (çekildi 2026-07-10). Her yeni video/kurguda tona + mesaja uy.

## Kimlik
- **Tür:** 2D top-down ARPG, Unity, PC, Alpha.
- **Sanat:** el-çizimi pixel art.
- **Çekirdek kanca:** "Two characters. One battlefield. Every spell has weight."
- **Tagline:** "A fully interactable elemental war focusing on dual-character management and physics-based projectile clashing."

## İmza mekanikler (videoda öne çıkar)
1. **Çift-karakter yönetimi** — 2 bağımsız karakter arası geçiş VEYA senkron formasyon hareketi. EN ayırt edici özellik: "No other 2D ARPG asks you to think in pairs."
2. **Mermi fiziği / The Clash** — mermilerin gizli güç seviyesi var; eşit güç ikisini de yok eder, güçlü olan içinden geçer. "Projectiles have weight." Ekranda SAYI YOK — oyuncu ağırlığı hisle öğrenir.
3. **30+ skill / 12 slot, sabit sınıf yok** — "No Classes. Only Choices."
4. **3 dash türü** — Souls Dash (i-frame), Normal Dash (kesintisiz), Blink (teleport).
5. **3 duruş** — Attack (varsayılan), Defense (−20% hasar, −80% hız), Focus (+15% ölçekleme).
6. **7 element** — status-zincirleme reaksiyonlar.

## Ton
Stratejik, fizik-odaklı savaş; oyuncu becerisi + keşif; el-tutmayan tooltip yok. Punchy: "No Classes. Only Choices." / "Projectiles have weight."

## CTA
Discord: discord.gg/your-invite

## Web gif/görsel eşleşmesi (mevcut sprite'larla örtüşür)
- image-009 Warrior offense → `w_off_6`
- image-010 Mage offense → `m_cast_6`
- **skillshot-collision (The Clash)** → imza; kurguda `fireball_4` + `iceshot_5` karşı yönden çarpışma olarak kurulabilir (asset var).
- image-022 Souls Dash / normal-dash-clean / image-025 Blink → `w_dash_4` (dash.tsx zaten kurdu)
- image-026 Defense / image-027 Focus → stance.tsx zaten kurdu
- image-035/036/037 mascot poz, image-038 animasyonlu → güven büstleri (public'te)

## Kurgu notu
Mevcut `unshaped-tanitim-short_rev1` montajı saldırı/büyü/dash/final gösteriyor ama **çift-karakter + The Clash İMZA mekaniğini göstermiyor**. "Güzel olan her şeyi koyduk" iddiası için bu ikisi güçlü aday.
