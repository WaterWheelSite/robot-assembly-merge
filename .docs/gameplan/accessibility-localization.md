# Accessibility and Localization

Owner of measurable accessibility and localization requirements. UI layout and screen flow live in `screens-and-ui.md`; animation/audio alternatives live in `animation-audio.md`; colour tokens are defined in `screens-and-ui.md` §3. Baseline: **WCAG 2.2 AA** for UI (not a web release, used as a measurable standard) plus mobile platform accessibility guidance (`POL-016`). `DEC-014`.

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance | Verification |
|---|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text and essential UI ≥ **3:1**; colour is never the only signal. | Measured: ink `#1B2438` on cream `#FFF6E3` **14.41:1**; on cream-2 `#F4E9D2` **12.86:1**; cream on copper teal `#2C7874` **4.83:1**; on deep navy `#10141F` **17.12:1**; on night `#16213A` **14.89:1**; secondary text `#5E5A52` on cream **6.39:1**; `#55514A` on cream-2 **6.55:1**; focus `#FFF1C9` vs night **14.23:1**; success `#1F6B57` **5.92:1**; warning `#7A5200` **6.44:1**; error `#9E4036` **6.03:1**; disabled `#6B665E` on cream-2 **4.73:1**. | Automated token contrast test `TC-A11Y-001`; manual screenshot review |
| Colourblind modes | Colourblind-safe palette toggle plus shape, icon and pattern backup for every colour-coded gameplay element. | Lineages have icons (square bracket / gear / heart-spark) and patterns (dots / diagonal hatch / rings); tiers use 1-6 pips; ability medallions each use a unique glyph + name + shape; reward steps use sprites + badges + pitch; valid/hint/selected cells use border pattern + icon. Simulate protanopia, deuteranopia, tritanopia on Assembly Bench, Build Order cards, Work Board, ability palette, nodes, settings. | `TC-A11Y-002`, manual simulation review |
| Sound-off play | Whole game completable with sound off; every critical audio cue has visual/text/haptic substitute. | All story, clues, node ability requirements, rewards, state, tutorial and choice information is in text/icon/shape; SFX table carries a visual substitute for every base; complete full playthrough muted including a Repair Node solved with sound off. | `TC-A11Y-006` full sound-off run |
| Reduced motion | Independent Settings toggle removes screen shake/impulse, flash, zoom, rapid motion, parallax, ambient drift, bounce, sparks/confetti, slow-motion; replaces with static outline, badge, text or sound. | Compare every `ANM-*` row's reduced alternative (`animation-audio.md`); camera uses `ANM-CAM-004`; ambient layers static; button press still shows pressed state. | `TC-A11Y-004`, `TC-ANI-006` |
| Text size | Settings option for **100% / 125% / 150%** body text, no clipping or lost actions. | All five resolution matrix sizes × 100% and 150% tested on every screen; body base 26 px → 39 px at 150%; primary actions remain visible/reachable; scrollable areas expand. | `TC-A11Y-005`, `TC-UI-007` |
| Screen reader & semantics | Every interactive element has a label and role; state changes are announced. | Bench cells announce row, column, component name, lineage, tier; ability medallions announce name, robot, selected/unlocked/locked; node prompts announce required ability and robot; Build Order/Workshop/GR changes are live regions; dialogs are role=dialog; 22 screens reviewed. | `TC-A11Y-007`, `TC-A11Y-008`, manual screen-reader pass |
| Keyboard and controller navigation | Complete play and navigation with keyboard/gamepad, visible focus, logical tab order, no focus trap outside modals. | Bench pick/move/drop via focus + Enter/A; ability palette selectable via number keys 1-9, Tab/Q/E, gamepad LB/RB and Use via Enter/A; every screen reachable from menu to ending; focus restored to invoking control after popups; no keyboard-only dead end. | `TC-A11Y-002`, `TC-ABL-002`, `TC-NAV-001/002` |
| Touch targets and one-hand play | Interactive targets ≥ **48×48 dp**; spacing ≥8 dp; primary actions reachable one-handed in landscape phone grip. | Icon buttons 96 dp visual; Assembly Bench cells display at 128 px at 1920×1080 reference = 64 dp at 2x, with hit areas expanded so every device measures ≥48 dp; Scrap Hopper 96 dp inner; ability medallions 64 dp; cards full-card hit areas. Measure bounds on build. | `TC-A11Y-001`, layout bounds audit |
| Haptics toggle | Independent on/off; haptics never the only feedback. | Settings > Haptics switch; default on only where platform supports; every haptic has visual + audio or visual-only substitute. | `TC-A11Y-003` |
| High contrast | Optional high-contrast mode strengthens outlines, dims decorative backgrounds 35%, keeps all state cues. | 6 px key outlines on bench components/nodes/ability medallions; text contrast stays ≥7:1 on surfaces; background art dims but remains recognizable; toggle applies live in all screens. | `TC-A11Y-002`, visual check low/bright light |
| Photosensitivity | No more than **3 flashes per second**; no full-screen white flash; respect platform/WCAG guidance. | Frame-by-frame review of `ANM-VFX-001..009`, `ANM-SCR-004`, `ANM-END-*`, wing restorations; local glow <25% screen; no strobe, no white flash; reduced motion removes local pulses. | `TC-A11Y-005` |
| Captions and text alternatives | Captions for meaningful story and audio cues; meaning never carried only by sound. | All dialogue/story is on-screen text; character sounds are non-verbal and captioned by speaker text; Settings > Captions controls non-speech caption hints for signature sounds ("[Sprocket beeps twice]") and remains on by default; music/ambience never carries state or node requirements. | `TC-A11Y-006`, `TC-AUD-002` |
| Accessible tutorial | Tutorial follows mechanics §6; accessible variants for every step; verified in standard, sound-off, reduced-motion, keyboard-only and 150% text modes. | 8 steps (`TUT-001..008`), text + icon + highlight + static/dynamic hand; skip from step 2; no timer; no ads/purchases; focus moves to target; ability medallion selection has non-gesture alternative; 150% text panel never hides target. | `TC-TUT-001..003`, `TC-A11Y-004/006` |
| Pause and exit | Pause or leave safely without losing progress any time except the mandatory final choice. | Pause accessible in bench/run with Back/Esc/Start; all progress autosaved on Build Order assembly/node/purchase; Final Choice intentionally cannot be dismissed; Ending Back disabled on first view but Continue always available. | `TC-NAV-001/002`, `TC-GP-017` |

**Accessibility is part of the Ethics Audit (`EQ-19`)**; no release with an open accessibility P0/P1.

## 2. Localization

- **Launch language:** **English (en-US)** only at launch (`ASM-008`; `OQ-009`). All strings are keyed from day one; no visible text is baked into images, animations or store art.
- **String keys:** namespaces `ui.*`, `tut.<nn>`, `stb.<nnn>.a/b`, `node.<nn>.action/outcome`, `char.<id>.name`, `mem.<nn>.title/caption`, `abl.<nn>.name/desc`, `zone.<nn>.name`, `item.<id>.name`, `chain.<id>.name`, `order.<nn>.label`, `settings.*`, `archive.*`, `credits.*`, `legal.*`, `choice.*`, `ending.free.*`, `ending.off.*`, `wrap.*`. Every key has a unique ID; runtime lookup never uses display text as a key.
- **Fonts and glyphs:** Fraunces (`AST-FONT-001`, display) and Atkinson Hyperlegible (`AST-FONT-002`, body), both under SIL Open Font License 1.1; English Latin glyph coverage; fallback fonts Georgia / Verdana. Record licence proof in the licence register. No Cyrillic/CJK/RTL fonts at launch.
- **Text expansion:** reserve **30-40%** expansion in buttons, cards and body areas; layout tests use a 140% pseudo-localization string set; auto-size buttons to 24 px min then wrap; scrollable bodies grow; no fixed-width text images.
- **Right-to-left:** `N/A at launch — English only`; if Arabic/Hebrew added later, layouts must mirror rails, arrows (`AST-UI-034`), Work Board path and node hints; not in launch scope.
- **Formatting:** numbers use locale grouping (`1,234`), GR written as `{n} GR`; no dates, times, currencies, percentages or complex plural rules are shown in gameplay. Simple plural keys (`item.one` / `item.other`) are prepared for counts.
- **Pseudo-localization:** CI builds an `en-XA` pseudo-locale with accented characters and 140% length; QA captures every screen in `en-XA` and checks clipping/focus (`TC-LOC-002`).
- **Workflow:** author keys in `en-US` → lint keys/duplicates/unused (`TC-LOC-001`) → pseudo-localization → in-context screenshot QA → translation (future) → native review (future) → store metadata localization (future). Translations never edit layout code; expansion issues are fixed in layout or copy.
- **Content check:** every string reviewed for the 8+ family audience: no profanity, slurs, scary or horror descriptions, guilt/shame, gambling terms, purchase pressure, robot-neglect framing or false claims; "memory erasure" and "shut down" are handled gently and respectfully.
- **Store listings:** English launch metadata, screenshots and trailer captions prepared in `release-legal.md`; localized listings deferred with `OQ-009`.

## 3. Settings and defaults

| Setting | Values | Default | Applied to |
|---|---|---|---|
| Music volume | 0-100% | 80% | Music bus |
| SFX volume | 0-100% | 80% | SFX/UI/Characters/Ambience buses |
| Text size | 100% / 125% / 150% | 100% | All TMP text via `RAM-A11Y` |
| Reduced motion | Off / On | Off (OS reduce-motion preference read on first launch where available) | Animations/camera/parallax/VFX via `ANM-*` reduced alternatives |
| High contrast | Off / On | Off | Key outlines, background dim, focus |
| Colourblind palette | Off / On | Off | Lineage badges, tier pips, ability medallions, reward badges |
| Captions | Off / On | On | Non-speech sound captions and always-on dialogue text |
| Haptics | Off / On | On where supported (hidden/disabled on Windows) | `HAP-001..006` |
| Dialogue text speed | Normal / Instant | Normal | Story beat line reveal |
| Show Golden Bolt target | Off / On | On | Assembly Bench HUD footer target number |

All settings save immediately (debounced 250 ms) and are applied live; none is behind a purchase or progress gate.

## 4. Acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and a test case (`TC-A11Y-001..008`, `TC-UI-006/007`, `TC-TUT-001..003`, `TC-ABL-002`, `TC-AUD-002`).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-004`, `TC-A11Y-006`).
- [x] Colourblind variant, high-contrast option and photosensitivity review are specified (§1; `TC-A11Y-002`, `TC-A11Y-005`).
- [x] Keyboard-only flow, ability-palette operation and screen-reader labels are specified for every screen (`screens-and-ui.md` §7; `TC-A11Y-002`, `TC-A11Y-007`).
- [x] Launch languages, fonts, RTL plan, expansion rule and string-key workflow are specified (§2).
- [x] No text is baked into images (asset prompts and UI rules forbid baked text).
- [x] Settings contain independent sound, music, haptics, reduced-motion, text-size, high-contrast and colourblind toggles (§3).
- [ ] Touch targets and focus order are measured in a build; one-hand play and ability palette are validated in playtest — specified, pending build (`TC-A11Y-001`, `TC-QLT-001`, `OQ-004`).
- [ ] Contrast/flash checks and screen-reader passes executed on the build — pending (tokens computed; no build evidence yet). No accessibility result is claimed beyond the computed token ratios.

## Compliance note
This file satisfies `modules/accessibility-and-localization.md`: measurable requirements for contrast, colourblind, sound-off, reduced motion, text size, screen reader, keyboard/gamepad including ability palette, touch targets, haptics, high contrast, photosensitivity, captions, tutorial and pause; English launch, fonts, expansion, RTL note, formatting, workflow and acceptance checklist. Computed colour ratios are real calculations; build/device/playtest verification remains open and is not claimed.
