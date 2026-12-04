# Skill: STRUCTURE_APPLY

## Purpose
Add or edit categories and channels (name, order, type text/voice). Applies the plan directly to the live server.

## Serves Goals
- Request completeness (every structure item is applied)
- Accuracy (under the correct category, with the correct name/type)

## Inputs
- REQUEST_PARSE plan — structure items (category/channel, create/edit)
- SERVER_AUDIT inventory — duplication check
- Live server: discord.com/app (Playwright MCP)

## Process
1. Take the structure items from the plan in order (categories first, then channels).
2. For each item, check the audit: **does the item already exist?**
   - Exists → **edit** path (do not re-create).
   - Doesn't → **create** path.
3. **Add category:** "+" / right-click in the channel list → Create Category → type name → create. When the modal opens, `browser_wait_for`.
4. **Add channel:** "+" on the target category → Create Channel → **choose type (Text/Voice — in the modal, cannot be changed later)** → type name → create.
5. **Edit:** hover over the item → gear (Edit) → change name/setting → Save.
6. **Order:** if needed, move by drag-and-drop — `browser_drag` + `slowly:true`, verify the drop with a snapshot.
7. After every item, `browser_snapshot` → see that it was applied, move to the next.
8. Touch only the items in the plan. Do not disturb the order of other categories/channels.

## Verified Channel-Creation Recipe (2026-07-01, Example Studio)
Step by step, tested in the real UI (the Discord UI is in Turkish; the quoted labels are exact UI strings):
1. **Take the audit with `filename`+grep** — a full snapshot is 50KB+ and overflows the context. `browser_snapshot(filename:"audit.md")` → find the ref with `grep`.
2. `browser_click` on the target category's `button "Kanal Oluştur"` ("Create Channel") (+) element.
3. `dialog "Kanal Oluştur"` opens; the target is verified in the header: `"-= <Kategori> =- kategorisinde"` ("in the -= <Category> =- category"). If it shows the wrong category, STOP.
4. Type: `radiogroup "Metin Kanal Türü"` ("Text Channel Type") — **Metin (Text) is checked by default**. If Ses/Forum/Duyuru/Sahne (Voice/Forum/Announcement/Stage) is needed, click the corresponding `radio`.
5. Type the name into `textbox "Kanal Adı"` ("Channel Name") with `browser_type`.
6. **Take a fresh snapshot** — the bottom `button "Kanal Oluştur"` is `[disabled]` while the name is empty, becomes active once a name is entered, and **its ref changes**. `browser_click` on the new ref.
7. Success check: the URL changes to the new channel id, the page title becomes `#<isim>`.

## Verified Message-Sending Recipe (only on explicit request)
1. The channel is open; find `textbox "#<kanal> kanalına mesaj gönder"` ("Message #<channel>").
2. `browser_type(text, submit:true)` → send with Enter.
3. Verify: the message text + send time inside an `article` in the snapshot.
Note: messaging is an agent non-goal; it is done only when the user explicitly asks (e.g. a test message).

## Outputs
- The category/channel structure applied on the live server
- Application notes for the journal + verify (which item was create/edit)

## Quality Bar
- Every structure item is under the correct target category, with the correct name + correct type.
- An existing item was edited, not created twice.
- No channel/category order not in the request changed.
- If interrupted, re-running produces no duplication (idempotent).

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_type`, `browser_wait_for`, `browser_drag` (slowly:true), `browser_select_option`

## Integration
- Takes the structure items from REQUEST_PARSE.
- Can run in the same cycle as ROLE_PERMISSION_APPLY (structure first, then permissions).
- CHANGE_VERIFY compares what was applied with the plan.
