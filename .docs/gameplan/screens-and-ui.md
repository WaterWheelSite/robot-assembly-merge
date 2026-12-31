# Screens and UI Design System

Owner of screen map, navigation, popups, UI tokens, layout, components, asset inventory references, Unity scene/prefab plan and UI acceptance. 2.5D look rules are owned by `art-assets.md` / `modules/art-and-asset-pipeline.md`; motion/timing by `animation-audio.md`; measurable accessibility by `accessibility-localization.md`.

## 1. Screen map and flow

**22 screens/popups:** `SCR-BOOT-01` Splash & Loading; `SCR-MENU-01` Main Menu; `SCR-WORKSHOP-01` Rivet's Workshop; `SCR-WORKSHOP-02` Station Detail & Restore; `SCR-WORKSHOP-03` Lucky Shelf; `SCR-WORKBOARD-01` Work Board / Chapter Select; `SCR-BENCH-01` Assembly Bench; `SCR-BENCH-02` Bench Pause & Help; `SCR-BENCH-03` Blocked-Bench Message Popup; `SCR-RUN-01` Factory Run; `SCR-RUN-02` Story Beat Dialogue; `SCR-RUN-03` Memory Fragment Viewer; `SCR-RUN-04` Run Pause; `SCR-RUN-05` Final Choice; `SCR-RESULT-01` Shift Report; `SCR-RESULT-02` Ending / Epilogue; `SCR-SYS-01` Settings; `SCR-SYS-02` Archives; `SCR-SYS-03` Credits & Licences; `SCR-SYS-04` Tutorial Overlay; `SCR-SYS-05` Confirm / Message Popup; `SCR-SYS-06` Echo Hint Overlay.

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01 Splash] --> MENU[SCR-MENU-01 Main Menu]
  MENU --> WORK[SCR-WORKSHOP-01 Rivet's Workshop]
  WORK --> STATION[SCR-WORKSHOP-02 Station Detail & Restore]
  WORK --> SHELF[SCR-WORKSHOP-03 Lucky Shelf]
  WORK --> BOARD[SCR-WORKBOARD-01 Work Board / Chapter Select]
  BOARD --> BENCH[SCR-BENCH-01 Assembly Bench]
  BENCH --> BPAUSE[SCR-BENCH-02 Bench Pause & Help]
  BENCH --> BLOCKED[SCR-BENCH-03 Blocked-Bench Message]
  BENCH --> HINT[SCR-SYS-06 Echo Hint Overlay]
  BENCH --> TUT[SCR-SYS-04 Tutorial Overlay]
  BENCH -->|Start Run| RUN[SCR-RUN-01 Factory Run]
  RUN --> DIALOG[SCR-RUN-02 Story Beat Dialogue]
  RUN --> RPAUSE[SCR-RUN-04 Run Pause]
  RUN -->|Final node| FRAG[SCR-RUN-03 Memory Fragment Viewer]
  FRAG --> REPORT[SCR-RESULT-01 Shift Report]
  REPORT --> WORK
  RUN -->|CH-10 core| CHOICE[SCR-RUN-05 Final Choice]
  CHOICE --> ENDING[SCR-RESULT-02 Ending / Epilogue]
  ENDING --> REPORT
  MENU --> SETTINGS[SCR-SYS-01 Settings]
  MENU --> ARCHIVE[SCR-SYS-02 Archives]
  MENU --> CREDITSYS[SCR-SYS-03 Credits & Licences]
  WORK --> SETTINGS
  WORK --> ARCHIVE
  BPAUSE --> SETTINGS
  BPAUSE --> CONFIRM[SCR-SYS-05 Confirm / Message Popup]
  SETTINGS --> CONFIRM
  CHOICE -. mandatory no back .-> CHOICE
```

### 1.1 Navigation rules

- **Back/Esc/B/Android back priority:** close top popup → close overlay → Pause (in bench/run) → parent screen. At Main Menu, Back opens quit confirmation (`SCR-SYS-05`: 'Leave the Workshop? Progress is saved.'). At Final Choice, Back/Pause is disabled; the player must choose. At Ending first view, Back is disabled; Continue proceeds to Shift Report. At Archives replay of an ending, Back returns to Archives.
- **Debounce:** navigation, reward claims, Build Order assembly, station/keepsake restore, ending confirm and choice selection debounce ≥300 ms; assembly/restore/ending commands are idempotent by key.
- **Focus loss / backgrounding:** pause gameplay/bench/run, cancel active drag safely, duck/mute audio over 80 ms, save immediately; restore focus and saved music position on resume. Bench/run pause dialogs remain open.
- **No ads, IAP, consent, ads-personalisation, notifications, rate prompt, parent gate or daily reward exists** (`DEC-008`, `DEC-009`, `ASM-023`); those conditional screens are `N/A — premium offline game with no such systems`. A rate prompt is not planned at launch; if added later it must be opt-in, after a positive chapter wrap, at most once per 90 days, never after a failure or during tutorial.
- **No external links** are opened from inside the game; support contact appears as text only in Credits.

## 2. Visual identity and 2.5D look (summary; full rules in `art-assets.md`)

- **5 reference adjectives:** warm, handcrafted, gently retro-futurist, tender, curious.
- **Mood board in words (6 references):** 1) a tiny copper-and-teal maintenance robot with one big lens eye holding a glowing gear in a warm workshop; 2) a hand-cut pop-up diorama of a huge quiet assembly line with hanging robot arms under safety-yellow lamps; 3) a sleeping glass laboratory with soft lamps and floating dust; 4) a pipe tunnel with slow steam and amber work lights; 5) a tall quiet tower lit in cool cyan and warm gold; 6) a colossal calm lens-face of white and soft red-orange segments, suspended in cable roots with a gentle heartbeat glow.
- **Shape language:** rounded chassis corners, circular lens eyes, horseshoe magnets, rounded gears and rivets; no sharp aggressive spikes or weapons. **Line:** 4 px deep-ink `#1B2438` outline with rounded joins, darker inner contour for depth.
- **Lighting:** fixed top-left 45° warm amber-gold light; lit top-left edge highlight, shaded bottom-right edge; soft drop shadow 6 px right / 8 px down at 28% `#10141F`; 3 visual layers (shadow, body, highlight) plus optional rim light.
- **2.5D look system:** bevels 8 px primary / 6 px secondary & icon; top-face 8-12% perspective cue; 2-3 stop gradients; subtle brushed-metal/enamel grain; recessed insets for bench cells/tray; no flat unshaded final rectangles.
- **Elevation stack:** E0 base/background (shadow 0, bevel 0; recessed surfaces inner shadow 3 px); E1 raised controls/cards (shadow 6/8 px 28%, bevel 8/6 px, 4 px ink border); E2 panels/dialogs/choice cards (shadow 16-24 px, bevel 8 px, 4 px ink border); E3 popups/toasts/tooltips (shadow 24 px, bevel 8 px, 4 px ink border, topmost sorting layer).
- **Wing identity:** each of the 5 factory wings has its own palette, signature instrument, landmark, 4 parallax layers + restored overlay (`art-assets.md` §2); Rivet's Workshop is the palette bridge (deep navy, warm cream, copper teal, warm amber, coral).

## 3. Colour tokens

| Token | Hex | Usage | Required contrast / note |
|---|---|---|---|
| `bg-deep` | `#10141F` | App backdrop, boot, dim base | Cream text 17.12:1; used behind overlays |
| `bg-night` | `#16213A` | Menu/bench/run backdrop, toast fill | Cream text 14.89:1; focus `#FFF1C9` 14.23:1 |
| `bg-navy` | `#1E2C45` | Night/deep-wing backdrop | Cream text 13.02:1 |
| `surface` | `#FFF6E3` | Cards, panels, primary text on dark | Ink text 14.41:1; secondary text `#5E5A52` 6.39:1 |
| `surface-2` | `#F4E9D2` | Warm enamel panels, Assembly Queue | Ink text 12.86:1; secondary `#55514A` 6.55:1 |
| `primary` | `#2C7874` | Primary buttons, selected ribbons, focusable actions | Cream text 4.83:1; >=4.5:1 |
| `primary-deep` | `#215C59` | Pressed teal, borders | Cream text 7.13:1 |
| `accent` | `#F2B45E` | Warm-amber highlights, cost badges, icons | Ink text 8.46:1; amber on night 8.73:1 |
| `secondary` | `#E98878` | Soft coral accents, Golden Bolt stamp, FREE state | On night 6.29:1; never used for body text on cream (2.37:1 — use `#9E4036` for error text) |
| `text-primary` | `#1B2438` | Body/headings on cream surfaces | 14.41:1 on cream; 12.86:1 on cream-2 |
| `text-secondary` | `#5E5A52` (on cream) / `#55514A` (on cream-2) | Helper/caption text | 6.39:1 / 6.55:1 |
| `text-on-dark` | `#FFF6E3` | Text on night/navy | 14.89:1 night; 13.02:1 navy; 4.83:1 teal |
| `success` | `#1F6B57` | Made/completed text and icons | 5.92:1 on cream; paired with check icon |
| `warning` | `#7A5200` | Locked-step helper text, cost shortfall | 6.44:1 on cream; paired with icon |
| `error` | `#9E4036` | Invalid-drop/error text (never harsh red) | 6.03:1 on cream; paired with message/icon |
| `disabled-text` | `#6B665E` | Disabled labels | 4.73:1 on cream-2; disabled still readable |
| `focus-ring` | `#FFF1C9` + `#1B2438` separator | Keyboard/gamepad focus | 14.23:1 vs night; >=3:1 on light surfaces due to ink separator |
| `selected-tint` | `#2C7874` at 14% | Selected card wash | Always with check icon + border |
| `pressed-tint` | `#215C59` at 18% | Pressed wash | Always with 6/8 px travel |
| `disabled-fill` | `#D9CDB5` | Disabled surfaces | Paired with disabled-text >=4.73:1 on cream-2 |
| Lineage domains | Frame `#3D7EA6` / Parts `#B36A2E` / Core `#8A5CC7` | Lineage badge hues | Always paired with domain icon (square bracket / gear / heart-spark) and text; colourblind variant uses shape+pattern |
| Ability medallions | Per-robot accent from wing palettes + unique glyph/shape | Ability palette | Each medallion has a distinct shape/glyph + name label; never colour alone |
| Reward hits | Steps 1-6: `#7CE8D8`, `#F7D774`, `#F5A65B`, `#F27C6A`, `#E86AA8`, `#9B7BFF` | Reward/feedback only | Never resting UI; paired with shape/badge/pitch; see `reward-map.md` |

**Colourblind palette toggle:** swaps lineage badge hues to a shape/pattern-first set (Frame = square-bracket glyph + dot pattern, Parts = gear glyph + diagonal hatch, Core = heart-spark glyph + ring pattern) while keeping the same contrast ratios; ability medallions rely on glyphs + names; reward-step colours keep their sprites/badges and never carry meaning alone. High contrast toggle increases outline contrast, dims decorative backgrounds 35%, and adds 6 px key outlines to bench components/nodes/ability medallions.

## 4. Typography

| Token | Font | Size / line-height at 1920×1080 | Weight | Use | Scaling |
|---|---|---|---|---|---|
| Title | Fraunces | 60 / 68 px | 700 | Menu title, ending title | 100/125/150% |
| Heading | Fraunces | 44 / 52 px | 700 | Screen titles, station names | 100/125/150% |
| Subheading | Fraunces | 32 / 40 px | 600 | Chapter titles, card headers | 100/125/150% |
| Body | Atkinson Hyperlegible | 26 / 36 px (minimum 22 / 30 px) | 400 | Dialogue, descriptions, settings | 100/125/150% |
| Caption | Atkinson Hyperlegible | 22 / 30 px | 400 | Helper text, costs, node hints | 100/125/150% |
| Button | Atkinson Hyperlegible | 28 / 34 px | 700 | Button labels, ability names | 100/125/150%, auto-shrink to 24 min then wrap |
| Number / score | Atkinson Hyperlegible | 36 / 44 px | 700 | GR values, action counts, totals | 100/125/150% |

- **Licences:** Fraunces (`AST-FONT-001`) and Atkinson Hyperlegible (`AST-FONT-002`) are planned under SIL Open Font License 1.1; record proof in the licence register before build. Fallbacks: Georgia (display), Verdana (body).
- **Formatting:** numbers use locale grouping (`en-US` 1,234), no currency symbols; GR is always shown as "{n} GR". No dates/times/plurals beyond simple counts; plural strings keyed (`item.one` / `item.other`) for future localization.
- **Text expansion:** layout reserves 30-40% expansion for body/button text; no text baked into images. English launch only (`ASM-008`); fonts cover Latin glyphs for English.

## 5. Layout, resolution and safe area

- **Reference:** 1920×1080 landscape; Canvas Scaler Scale With Screen Size, match 0.5; safe-area root applies `Screen.safeArea` padding on mobile; all interactive targets ≥48 dp (≥96 px at 2x reference for icon buttons; Assembly Bench cells display at 128 px at 1920×1080 reference = 64 dp at 2x, with invisible hit areas expanded so no target ever measures below 48 dp).
- **Supported aspects:** 16:10 to 21:9 landscape; no portrait mode at launch. Desktop windows resize freely within range; ultrawide centres content at max 1920 px with extended deep-navy backdrop.
- **Spacing tokens:** 8 px base — 8, 16, 24, 32, 48, 64; component padding 16-24 px; card radius tokens 12/18/24 px; bench gap 8 px; screen margin 48 px (desktop) / 24 px (narrow).
- **Layout test matrix:**

| ID | Resolution | Aspect | Device class | Expected layout |
|---|---|---|---|---|
| `RES-01` | 1280×800 | 16:10 | Small tablet / laptop | Bench scales with height (~95 px cell); invisible hit area expanded to >=48 dp; Assembly Queue panel scrolls; all targets >=48 dp |
| `RES-02` | 1280×720 | 16:9 | Low-end phone landscape / minimum | Bench cell ~85 px at 720p; hit area expanded to >=48 dp; Assembly Queue becomes a scrollable drawer over right 38%; Start Run stays fixed; text min body 22 px |
| `RES-03` | 1600×720 | 20:9 | Tall phone with notch | Safe areas on left/right (<=56 px each); bench centred; top HUD respects safe area; no overlap |
| `RES-04` | 1920×1080 | 16:9 | Reference resolution | Full layout exactly as specified |
| `RES-05` | 2520×1080 | 21:9 | Ultrawide desktop | Content capped at 1920 px wide centred, extra side art/letterbox deep-navy background; no stretched UI |

Long translated strings, 150% text, notches and narrow 16:10 windows are tested in every screen's edge cases; no screen clips an action at 150% text (scroll areas adapt; primary actions stay reachable).

## 6. Component tokens and states

Every component below is defined in `data/asset-register.csv` (`AST-UI-*`) and has prompts in `asset-engine.md`. Press feedback begins within 100 ms; all states are distinguishable without colour alone.

| Component (asset ID) | Type | Size / radius | States | Depth / motion |
|---|---|---|---|---|
| `AST-UI-001` Enamel panel | 9-slice container | 512×512, border 96 | default | E1 6/8 px 28% |
| `AST-UI-002` Primary button | Button | 512×220, 64 slice, min 96 px target height | default, pressed, disabled, focused, hover, success | E1 bevel 8 px; press travel 8 px |
| `AST-UI-003` Secondary button | Button | 512×220, 64 slice | default, pressed, disabled, focused, hover, success | E1 bevel 6 px; press travel 6 px |
| `AST-UI-004` Icon button | Button | 192×192 (96 dp at 2x), min 48 dp visual | default, pressed, disabled, focused, hover, success | E1 bevel 6 px; press travel 6 px |
| `AST-UI-005` Tab button | Tab | 384×132 | default, selected, disabled, focused | E0/E1 ribbon |
| `AST-UI-006` Toggle | Toggle | 192×96 | off, on, disabled | E1 6 px bevel |
| `AST-UI-007` Slider | Slider | 512×64 + 96 px hit height | track, filled, focused | E1 thumb |
| `AST-UI-008` Progress bar | Progress | 512×48 | empty, half, full | E0 recessed |
| `AST-UI-009` Build Order card | Card | 384×256 | locked, active, ready, made | E1 |
| `AST-UI-010` Station card | Card | 420×300 | locked, affordable, unaffordable, restored | E1; E2 on selected |
| `AST-UI-011` Component detail card | Card | 512×512, 80 slice | default | E2 |
| `AST-UI-012` Assembly Bench cell | Grid cell | 224×224 sprite, displayed 128 px at 1920×1080 reference (64 dp at 2x); hit area never below 48 dp | default, valid, hint, selected | E0 recessed + outline |
| `AST-UI-013` Scrap Hopper | Icon button | 256×256, 192 px inner hit | default, pressed, disabled, full | E1 |
| `AST-UI-014` Parts Tray slot | Slot | 224×224 | empty, occupied, selected | E0/E1 |
| `AST-UI-015` Gear chip | Chip | 384×112 | default, gain, spend | E1 |
| `AST-UI-016` Chapter node | Card | 320×240 | locked, available, completed, golden_bolt | E1 selected E2 |
| `AST-UI-017` Golden Bolt stamp | Badge | 256×256, displays >=64 px | empty, earned | E0 badge overlay |
| `AST-UI-018` Popup dialog | Dialog | 640×640, 96 slice | default | E2 shadow 24 px |
| `AST-UI-019` Toast | Toast | 512×96 | default | E3 shadow 24 px |
| `AST-UI-020` Tooltip/hint note | Tooltip | 384×160 | default | E3 |
| `AST-UI-021` Focus ring | Focus | 192×192, 64 slice | default | overlay, 4 px cream-gold + 2 px ink |
| `AST-UI-022` Scroll bar | Scroll | 48×256 | track, thumb | E0 |
| `AST-UI-023` Ribbon divider | Decoration | 768×64 | default | E0 |
| `AST-UI-024` Hold-confirm ring | Feedback | 256×256 | empty, full | overlay |
| `AST-UI-025` Dialogue card | Card | 1024×320 | default | E2 |
| `AST-UI-026` Choice card | Card | 640×720, 80 slice | idle, focused, free_choice, off_choice | E2 equal weight |
| `AST-UI-027` Shift Report ribbon | Decoration | 896×160 | default | E1 |
| `AST-UI-028` Workshop emblem | Logo | 512×512 | default | E0 |
| `AST-UI-030..055` Icon set | Icon | 128×128 (display 48-64 px) | default per icon | E0 |

**Shared component rules:** 4 px `#1B2438` ink outline; top-left 45° highlight; soft drop shadow; 8 px primary / 6 px icon bevel travel on press; release spring-back 180 ms with 4% overshoot; focus ring 4 px `#FFF1C9` + 2 px `#1B2438`; disabled desaturates 45% while keeping label readable; hover exists on desktop only; locked taps wiggle 4 px and show unlock reason; rapid taps debounce 300 ms. **No flat unshaded final rectangles** are permitted for buttons, cards, panels or popups.

## 7. Screen specifications

Analytics: **N/A for every screen** — no runtime analytics exist (`ASM-023`, `DEC-008`). Each screen table covers layout, elements, states, actions, animations, sounds, back behaviour, edge cases and accessibility. All text is from localization keys; no screen has ads, IAP, consent, notifications or purchase prompts.

### SCR-BOOT-01 — Splash & Loading

| Field | Content |
|---|---|
| Screen ID | `SCR-BOOT-01` |
| Purpose | Show the Workshop emblem, load local save/content, and enter the Main Menu without delay. |
| Requirement IDs | `REQ-023`, `REQ-028` |
| Preconditions | App launch. |
| Layout | Full-screen deep navy #10141F. Centre: Workshop emblem (AST-UI-028) rising on a gentle spring at 32% height. Bottom 18%: progress bar (AST-UI-008) + loading gear spinner. No buttons except OS-level quit. |
| Elements (asset IDs) | `AST-UI-028` emblem; `AST-UI-008-empty/half/full` loading bar; `AST-UI-023` ribbon; version string from localization key `ui.boot.version`. |
| States | Loading 0-100%; slow-load notice after 4 s ('Still loading — the workshop lamps are warming up'); recoverable error popup if save/content fails. |
| Actions | Automatic: load save/data → `SCR-MENU-01`. If save corrupted → backup load; if backup fails → `SCR-SYS-05` with New Game / Retry. No ads, no consent prompt, no purchase. |
| Animations in/out | `ANM-SCR-001` boot reveal; `ANM-UI-014` progress fill. |
| Sounds | `MUS-001` fade in 800 ms; `SFX-UI-005` on ready. |
| Back behaviour | Android back exits the app at splash; no progress exists and OS handles the exit. |
| Edge cases | Cold start >4 s shows slow-load notice, never freezes; content bundle missing shows `SCR-SYS-05` Retry; app backgrounded during load resumes; no network needed. |
| Accessibility | No flashing; emblem has accessible label 'Robot Assembly Merge — The Robots Nobody Wanted'; progress bar announces 25/50/75/100%; reduced motion shows static emblem; loading never relies on audio alone. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-MENU-01 — Main Menu

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Start/continue the story, open settings, archives or credits; show the next chapter promise. |
| Requirement IDs | `REQ-017`, `REQ-023` |
| Preconditions | Boot complete. |
| Layout | 1920×1080 reference: full-bleed Workshop/factory key art (not store text). Left column 40%: Workshop emblem 128 px, game title 'Robot Assembly Merge' in Fraunces 60 px across 2 lines with 'The Robots Nobody Wanted' subtitle 32 px, Continue/New Game primary button 520×140 px lower-left, secondary row Settings Archives Credits, footer version. Right 60%: warm Workshop and factory-wing art, no popups. |
| Elements (asset IDs) | `AST-UI-028` emblem; `AST-UI-002` primary Continue/New Game; `AST-UI-004` Settings (035), Archives (036), Credits (043); `AST-UI-015` GR chip if save; `AST-UI-016` small Continue chapter node; `AST-UI-023` divider; text keys ui.menu.*. |
| States | New save: primary reads 'New Game', Archives disabled/hidden with tooltip; existing save: 'Continue — CH-xx {title}' and Continue is always the largest action; post-game: 'Continue — Everybody's Workshop' and Archives available. |
| Actions | Continue/New Game → `SCR-WORKSHOP-01` with `SFX-UI-001`; Settings → `SCR-SYS-01`; Archives → `SCR-SYS-02`; Credits → `SCR-SYS-03`. |
| Animations in/out | `ANM-SCR-002` fade in; `ANM-UI-001/004/005` buttons; `ANM-WORKSHOP-004` Memory Alcove glow if STA-01 T1. |
| Sounds | `MUS-001`; `SFX-UI-001`, `SFX-UI-005`. |
| Back behaviour | Android Back / Esc opens quit confirmation (`SCR-SYS-05`): 'Leave the Workshop? Progress is saved.' Primary Stay; secondary Leave. |
| Edge cases | Rapid double tap on New Game/Continue debounced 300 ms; save load failure shows friendly popup; resizing/aspect changes reflow left column; no network calls. |
| Accessibility | Continue is first focus; visible focus ring; all icons have labels; title is real text (not baked); high contrast uses deep navy + cream text; no motion beyond subtle spark motes; 48 dp targets. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-WORKSHOP-01 — Rivet's Workshop

| Field | Content |
|---|---|
| Screen ID | `SCR-WORKSHOP-01` |
| Purpose | The living hub: see stations restore, choose a station, open the Work Board, Archives, Lucky Shelf or settings. |
| Requirement IDs | `REQ-017`, `REQ-021`, `REQ-023` |
| Preconditions | New Game or Continue. |
| Layout | Full-screen 4-layer Workshop cutaway (AST-HUB-001..004). Top bar 96 px: GR chip (left), objective label (centre), Archives, Settings, Back (right). Five station hit zones along the curved corridor at 14/32/50/68/86% width; each shows a station card (AST-UI-010) with name + tier pips. Bottom bar: large Work Board button (primary, 480×120 px) + Lucky Shelf button (secondary, locked until all stations T3) + Robot Card count. |
| Elements (asset IDs) | `AST-HUB-001..004` layers; `AST-HUB-005..024` station stages; `AST-HUB-031..035` keepsakes; `AST-UI-010` station cards; `AST-UI-015` GR chip; `AST-UI-002` Work Board / Lucky Shelf buttons; `AST-UI-004` Archives/Settings/Back; `AST-UI-047` Robot Card icon; text keys ui.workshop.*. |
| States | Fresh (all stations quiet, Work Board CH-01 available); mid-game (mixed stages, next chapter highlighted); post-game (all stations heart stage, Lucky Shelf open, ending dressing visible); locked station card shows 'Available after CH-xx'; Shelf locked shows requirement. |
| Actions | Station card → `SCR-WORKSHOP-02` with `SFX-WORKSHOP-005`; Work Board → `SCR-WORKBOARD-01`; Lucky Shelf (if open) → `SCR-WORKSHOP-03`; Archives → `SCR-SYS-02`; Settings → `SCR-SYS-01`; Back → `SCR-MENU-01` (progress saved, no confirm needed); `ANM-WORKSHOP-004` alcove idle. |
| Animations in/out | `ANM-SCR-003` Workshop entry; `ANM-WORKSHOP-004` alcove glow; `ANM-WORKSHOP-001/002` after a station restore; `ANM-WORKSHOP-006` archive tin. |
| Sounds | `MUS-002` (or `MUS-027` post-game); `SFX-WORKSHOP-002/003/005`. |
| Back behaviour | Returns to `SCR-MENU-01`; progress is already saved. Android back behaves the same. No quit prompt because nothing is lost. |
| Edge cases | Station cards never overlap at 16:10-21:9; long localized station names wrap to 2 lines; rapid Work Board taps debounced; focus loss pauses audio and saves; popups close before back. |
| Accessibility | Keyboard/gamepad focus order: Work Board → stations left-to-right → Lucky Shelf → Archives → Settings → Back; focus ring visible; station cards announce 'name, Tier n of 3, effect'; colour paired with tier pips and lock/check icons; reduced motion disables alcove idle; haptics off respected. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-WORKSHOP-02 — Station Detail & Restore

| Field | Content |
|---|---|
| Screen ID | `SCR-WORKSHOP-02` |
| Purpose | Inspect one Workshop station, understand its three tiers and effects, and spend Gears to restore the next tier. |
| Requirement IDs | `REQ-019`, `REQ-021`, `REQ-023` |
| Preconditions | Station selected in `SCR-WORKSHOP-01`. |
| Layout | Centered sheet 1500×920 px over dimmed Workshop. Left 45%: station art 720×540 px current stage + tier pips 1-3. Right 55%: station name (Heading 44 px), current effect summary, three tier rows (tier name, GR cost, unlock chapter, effect, status), primary 'Restore — {cost} GR' button (520×120 px), secondary Back. Top-right GR chip updates live. |
| Elements (asset IDs) | Station art `AST-HUB-005..024`; `AST-UI-010` state cards; `AST-UI-002` Restore; `AST-UI-003` Back; `AST-UI-015` GR chip; `AST-UI-046` GR icon; `AST-UI-040` lock; `AST-UI-041` check; `AST-UI-008` progress bar; text keys ui.station.*. |
| States | Locked tier (chapter not reached) shows lock + 'Complete CH-xx'; unaffordable shows cost muted and Restore disabled with shortfall text; affordable shows active Restore; restored shows check + next tier row; max tier shows 'Fully restored' seal and no Restore button. |
| Actions | Restore → atomic spend GR, advance tier, apply effect, autosave, play `SFX-WORKSHOP-001` + `ANM-WORKSHOP-002`, show `DM-023`; if final station T3 → also `DM-024` Lucky Shelf opens on return to Workshop. Back → `SCR-WORKSHOP-01`. |
| Animations in/out | `ANM-UI-022/023` popup open/close; `ANM-WORKSHOP-002` station tier up; `ANM-UI-017` GR count; `ANM-UI-024` lock-to-check if applicable. |
| Sounds | `SFX-WORKSHOP-001`, `SFX-UI-011`, `SFX-UI-001/002`. |
| Back behaviour | Back/close returns to `SCR-WORKSHOP-01`; if Restore was confirmed, purchase is already committed and cannot be cancelled by back. |
| Edge cases | Rapid double tap on Restore debounced 300 ms and idempotent; insufficient GR re-checked at commit; save failure shows `SCR-SYS-05` Retry and does not roll back in-memory purchase visibly; long effect text wraps and scrolls. |
| Accessibility | Effect text is real text and announced after restore; cost and shortfall written as text, not colour only; focus starts on Back when locked/unaffordable and on Restore when affordable; no time pressure; reduced motion swaps bloom for static new station art. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-WORKSHOP-03 — Lucky Shelf

| Field | Content |
|---|---|
| Screen ID | `SCR-WORKSHOP-03` |
| Purpose | After all five stations reach Tier 3, buy and view five optional keepsakes with short Workshop vignettes. |
| Requirement IDs | `REQ-019`, `REQ-021` |
| Preconditions | All five stations Tier 3 (otherwise locked from `SCR-WORKSHOP-01` with requirement text). |
| Layout | Centered sheet 1500×920 px over dimmed Workshop. Left 45%: five-slot display shelf with keepsake items (shelf art + `AST-HUB-031..035`). Right 55%: selected keepsake name, vignette text, cost 6 GR, Buy/View button, Back. GR chip top-right. |
| Elements (asset IDs) | Keepsake items `AST-HUB-031..035`; `AST-UI-002` Buy/View; `AST-UI-003` Back; `AST-UI-015` GR chip; `AST-UI-039/050` icons; text keys ui.keepsake.*. |
| States | Shelf locked (if opened via debug/old save) shows requirement + Back only; item unowned shows silhouette + 6 GR; owned shows full art + 'View vignette'; unaffordable shows disabled Buy + shortfall; all owned shows completion ribbon. |
| Actions | Select keepsake → preview; Buy → spend 6 GR once, reveal item, autosave, play vignette (2 short lines, skippable), `DM-025`; View → replay vignette; Back → `SCR-WORKSHOP-01`. |
| Animations in/out | `ANM-WORKSHOP-003` keepsake onto shelf; `ANM-UI-017` GR count; `ANM-UI-022/023` popup open/close. |
| Sounds | `SFX-WORKSHOP-004`, `SFX-UI-011`, `SFX-UI-001/002`. |
| Back behaviour | Returns to Rivet's Workshop; purchase already committed if made. |
| Edge cases | No duplicate purchase: owned item swaps Buy to View; insufficient GR disabled; all keepsakes optional so no error if never opened; save failure handled as in station detail. |
| Accessibility | Each keepsake has text name, cost and vignette; shelf selection has visible focus; colour not sole signal for owned (check seal + label); vignettes captioned and skippable; reduced motion removes sparkle. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-WORKBOARD-01 — Work Board / Chapter Select

| Field | Content |
|---|---|
| Screen ID | `SCR-WORKBOARD-01` |
| Purpose | See the 10-chapter Work Board, choose an unlocked chapter, check completion, Golden Bolt and new robot/ability, and start/continue/replay. |
| Requirement IDs | `REQ-005`, `REQ-017`, `REQ-021` |
| Preconditions | From Rivet's Workshop; new game has CH-01 unlocked. |
| Layout | Full-screen cream-enamel board over dimmed Workshop. Top bar: Back, title 'Work Board', GR chip, Robot Card count, tabs All / In Progress / Completed. Main area: 10 chapter nodes (AST-UI-016) in 5×2 grid on desktop / 2-column scroll on narrow screens. Right detail panel 520 px: chapter card art (AST-SET-00N), title, wing, 3 lineage names (Frame/Parts/Core) with icons, Build Order count and component requirements, Golden Bolt target, best badge, new robot + ability icon/name, non-spoiler question teaser, primary 'Start Chapter' / 'Continue' / 'Replay for Golden Bolt' / 'Free Roam' (if STA-05 T1 and completed), lock reason for future chapters. |
| Elements (asset IDs) | `AST-UI-016` chapter nodes; `AST-SET-001..010` cards; `AST-UI-002` primary; `AST-UI-003` Back; `AST-UI-017` Golden Bolt stamp; `AST-UI-047/048` icons; `AST-UI-015` GR chip; `AST-UI-037/038` icons; text keys ui.workboard.*. |
| States | Locked chapter: muted node, lock, 'Complete CH-xx'; available: full colour + 'New'; in progress: ribbon + Continue; completed: teal check + Golden Bolt badge if earned; completed with Free Roam: Free Roam secondary button; CH-10 after game completion: 'Replay The Core of MOTHER' note about the other ending. |
| Actions | Select node → update detail; primary → `SCR-BENCH-01` (start/continue/replay) or `SCR-RUN-01` (Free Roam if STA-05 T1); Back → `SCR-WORKSHOP-01`. |
| Animations in/out | `ANM-WORKBOARD-001..004` node unlock/path/Rivet token/Golden Bolt; `ANM-UI-012` card hover; `ANM-WORKSHOP-005` card flip; `ANM-SCR-002` transition. |
| Sounds | `MUS-002`; `SFX-WORKSHOP-005`, `SFX-UI-001/002`, `SFX-UI-014`. |
| Back behaviour | Returns to Rivet's Workshop. No timers or expiry shown anywhere. |
| Edge cases | Future chapter previews never spoil reveals; long translated chapter titles wrap to 2 lines; rapid Play taps debounced 300 ms; replaying a completed chapter cannot duplicate GR; selecting locked node only shows requirement, no error buzz. |
| Accessibility | Grid focus order row-major; arrow keys/gamepad move between nodes; detail panel updates and is announced; state conveyed by icon+text+shape (lock/check/bolt seal); 48 dp nodes; reduced motion removes path draw and seal bounce. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-BENCH-01 — Assembly Bench

| Field | Content |
|---|---|
| Screen ID | `SCR-BENCH-01` |
| Purpose | Core merge gameplay: spawn components from Scrap Hoppers, merge lineages, assemble multi-part Build Orders into robot friends, watch the Workshop bloom, and open the Factory Gate. |
| Requirement IDs | `REQ-001..009`, `REQ-023` |
| Preconditions | Chapter selected/unlocked from Work Board or Continue from Main Menu. |
| Layout | 1920×1080 reference. Top HUD 80 px: Back/Pause (left), chapter title + wing tag, GR chip, Echo Hint button, Undo button, Settings gear (right). Left/centre 62%: 5×6 Assembly Bench (each cell 128 px at reference, 8 px gap, 256×256 sprites rendered at 2x; footprint 672×808 px) inside an enamel frame; below bench: 3 Scrap Hopper buttons (AST-UI-013, 96 px display) + 3-6 Parts Tray slots (AST-UI-014, 96 px display); footer: action count and Golden Bolt target. Right 38%: vertically scrollable Assembly Queue panel with 3-6 Build Order cards (AST-UI-009), Workshop preview (AST-SET-00N + progress bar + stage label Quiet Bay / Waking / Buzzing), large Factory Gate button (primary, label 'Start Run', disabled until all Build Orders assembled). No ads, no shop, no energy. |
| Elements (asset IDs) | `AST-UI-012` Assembly Bench cells (30); `AST-UI-013` Scrap Hoppers ×3; `AST-UI-014` Parts Tray slots 3-6; `AST-UI-009` Build Order cards; `AST-UI-002` Start Run; `AST-UI-004` Pause/Echo Hint/Undo/Settings; `AST-UI-015` GR chip; `AST-UI-008` Build Order progress; `AST-UI-016/017` chapter/Golden Bolt badges; `AST-GP-001..183` components and hoppers; `AST-SET-001..010`; `AST-UI-030..035/040..049` icons; text keys ui.bench.*, item.*, chain.*, order.*. |
| States | Empty starting bench; active with spawned components; valid drop target highlighted; full bench (all 30 cells occupied → hopper spawn disabled and gentle message); tray full; Build Order card locked/active/ready/made; Workshop preview Quiet Bay/Waking/Buzzing; Factory Gate locked/enabled; hint highlight active; undo available/empty; paused overlay; read-only completed view when replaying only for Golden Bolt. |
| Actions | Hopper tap → Spawn (`CTRL-01`); drag/drop → Merge/Move/Return/Assemble (`CTRL-02..05`); tray drag (`CTRL-06`); Undo (`CTRL-07`); Echo Hint (`CTRL-08`); Pause → `SCR-BENCH-02`; Start Run → `SCR-RUN-01` when enabled (`CTRL-09`); Settings overlay; card tap selects/highlights where the component is; Back opens Pause. |
| Animations in/out | `ANM-BENCH-001..016`; `ANM-SET-001..010`; `ANM-UI-004/005/007/008/009/012/013/017/025/026/027/030`; `ANM-VFX-001..009`; `ANM-TUT-001..004` when tutorial active; `ANM-SCR-004` on Start Run. |
| Sounds | `MUS-003..012` chapter bench theme; `SFX-BENCH-001..014`; `SFX-UI-001..016` as relevant; haptics `HAP-001..005`. |
| Back behaviour | Back/Pause opens `SCR-BENCH-02`; never discards progress. Android back same. Focus loss pauses, cancels drag and saves. |
| Edge cases | Full bench + full tray: spawn/tray-store refused without penalty; Echo Hint suggests return/assemble; rapid taps queued/debounced; pause during drag cancels drag safely; small screens scroll the right Assembly Queue panel while bench stays fully visible; app background cancels drag and resumes with bench unchanged; double Assemble idempotent; completed chapter → read-only or replay-for-Golden-Bolt state. |
| Accessibility | Bench cells keyboard-focusable with row/column and component name/lineage/tier announced; merge intent via pick/move/drop; valid target announced; lineage identity by icon+pattern+pips; counts (GR, Build Orders, actions) as text; 48 dp targets; text 150% reflows Assembly Queue; reduced motion disables squash/sparks/shake but keeps state changes; sound-off uses badges/text; high contrast outlines cells and components; no flashing above 3/s. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-BENCH-02 — Bench Pause & Help

| Field | Content |
|---|---|
| Screen ID | `SCR-BENCH-02` |
| Purpose | Pause safely, view controls and action count, Bench Tidy the bench/tray, replay tutorial, open settings, or return to the Workshop. |
| Requirement IDs | `REQ-008`, `REQ-009`, `REQ-023` |
| Preconditions | Pause/Back/focus loss in `SCR-BENCH-01`. |
| Layout | Centered dialog 1100×820 px over dimmed bench. Header 'Paused — progress saved'. Left: Resume (primary), Bench Tidy (hold-confirm, 1.2 s), Replay Tutorial, Settings, Exit to Workshop. Right: action count vs Golden Bolt target, Build Orders made n/m, controls quick reference (spawn/merge/assemble/return/Echo Hint/undo), note 'No timer, no lives, no fail'. |
| Elements (asset IDs) | `AST-UI-018` dialog; `AST-UI-002` Resume; `AST-UI-003` other actions; `AST-UI-024` hold-confirm ring; `AST-UI-004` icons (032, 031, 035, 037); text keys ui.pause.*, ui.help.*. |
| States | Normal pause; tutorial active; bench empty (Bench Tidy disabled); Bench Tidy hold in progress; action count over Golden Bolt (shown truthfully, no scolding); completed chapter (Bench Tidy hidden). |
| Actions | Resume → back to bench; Bench Tidy hold 1.2 s + confirm → clears bench/tray only, `DM-030`, bench stays open; Replay Tutorial → restarts `TUT-001` (after confirm if tutorial already complete); Settings → `SCR-SYS-01` overlay; Exit to Workshop → `SCR-WORKSHOP-01` (progress saved). |
| Animations in/out | `ANM-UI-022/023` dialog; `ANM-UI-027` hold ring; `ANM-BENCH-016` + `ANM-UI-030` Bench Tidy; `ANM-SCR-002` exit. |
| Sounds | `SFX-UI-005/006/015`; music ducks 8 dB; `SFX-BENCH-014`. |
| Back behaviour | Resume/Back/Esc closes pause and returns to bench. Android back same. No quit prompt needed because progress is saved. |
| Edge cases | Hold cancelled if finger/pointer leaves ring; Bench Tidy never changes GR, Build Orders, action count or Golden Bolt; focus loss while paused keeps pause; Exit mid-tutorial asks 'Leave tutorial? You can replay it from Help.'; rapid taps debounced. |
| Accessibility | Focus trapped in dialog, starts on Resume; hold-confirm also works with keyboard/gamepad by holding Enter/A 1.2 s (release cancels); action count read as text; reduced motion uses static ring fill; all copy neutral, no shame. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-BENCH-03 — Blocked-Bench Message Popup

| Field | Content |
|---|---|
| Screen ID | `SCR-BENCH-03` |
| Purpose | Explain how to continue when bench and tray have no free cell and no legal merge/Build Order assembly is available; never a fail screen. |
| Requirement IDs | `REQ-008`, `REQ-023` |
| Preconditions | Bench full (30 components) and tray full, no legal merge/Build Order assembly, or hopper tapped with no space. |
| Layout | Centered dialog 900×520 px over dimmed bench. Title 'The Assembly Bench is full'. Body two short lines: 'Return a component to its Scrap Hopper to make room. Nothing is lost.' Primary: 'Show me an Echo Hint'. Secondary: 'Got it'. Small text: 'Bench Tidy can also clear the bench and Parts Tray in Pause — progress is kept.' No purchase prompt, no timer. |
| Elements (asset IDs) | `AST-UI-018` dialog; `AST-UI-002` Show me an Echo Hint; `AST-UI-003` Got it; `AST-UI-031` hint icon; `AST-UI-043` info icon; text keys ui.bench.full.*. |
| States | Bench full only; bench+tray full; appears at most once per full-bench episode until space frees; hidden if a Build Order can be assembled. |
| Actions | Show me an Echo Hint → close popup, trigger `CTRL-08` Echo Hint (highlights a return/assemble step); Got it/Back → close popup and return to bench; both autosave state unchanged. |
| Animations in/out | `ANM-UI-022/023` dialog; no wiggle; no error animation. |
| Sounds | `SFX-UI-005/006`; no error buzzer. |
| Back behaviour | Same as Got it; returns to bench with no state change. |
| Edge cases | Never blocks Return-to-Hopper; never repeats on every tap; if a Build Order becomes assemblable, popup does not show; full screen + large text scrolls body. |
| Accessibility | Focus starts on 'Show me an Echo Hint'; message plain language; no colour-only cue; reduced motion identical static dialog; works keyboard/gamepad; no time pressure. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-RUN-01 — Factory Run

| Field | Content |
|---|---|
| Screen ID | `SCR-RUN-01` |
| Purpose | Enter the factory wing, walk along the lane, select assembled robot abilities and solve ordered Repair Nodes to restore the wing. |
| Requirement IDs | `REQ-005`, `REQ-006`, `REQ-023` |
| Preconditions | Start Run on complete Build Orders, or Free Roam from Work Board (STA-05 T1). |
| Layout | Full-screen 4-layer wing (AST-WORLD-001..020) + restored overlay when applicable. Top bar 80 px: wing name + chapter title (left), node progress dots (centre, e.g. 2/4), Pause + Echo Hint buttons (right), 'Free Roam' ribbon if in Free Roam. Walk lane at y≈72% with Rivet at current x; Repair Nodes at authored positions (24/52/82% etc), each showing its required-ability icon/name when in range. Bottom ability palette bar: up to 4 selected medallions (64 dp, icon + short name) + More radial button + selected-ability name; 'Use {ability}' primary button appears when Rivet is in range of the next node. No oxygen, health, timer, enemies or fail UI. |
| Elements (asset IDs) | `AST-WORLD-001..025` layers/overlays; Rivet sheet (`CHAR-01` idle/walk) via `ANM-CHAR-001..009`; Repair Node markers built from `AST-VFX-012` + required-ability icon (`AST-UI-048/049`-style plus ability glyphs); robot medallions using `AST-UI-004` frame + `SFX-CHAR` voice glyphs and `AST-UI-031` hint; `AST-UI-002` Use ability; `AST-UI-004` Pause/Echo Hint; `AST-UI-008` progress; text keys run.*, abl.*, node.*. |
| States | Entering; idle/exploring; walking; node in range (prompt + Use visible); selected ability correct/wrong; node solved; world change playing; wing restored overlay on; Free Roam (no rewards); pause overlay; all nodes complete → Memory Fragment/Shift Report or final choice. |
| Actions | Tap node/lane → Rivet walks and auto-approaches (`CTRL-10`); tap medallion / keys 1-9 / LB-RB → select ability (`CTRL-12`); Use at node → `CTRL-11` (`CMD-05`); wrong ability → gentle hint, no penalty; Pause → `SCR-RUN-04`; Echo Hint → `SCR-SYS-06`; final node → `SCR-RUN-03` Memory Fragment (normal) or `SCR-RUN-05` (CH-10), then Shift Report/ending. |
| Animations in/out | `ANM-RUN-001..014`; `ANM-CAM-001..004`; `ANM-CHAR-001..108` per character; `ANM-AMB-005..024`; `ANM-VFX-001/002/005` for world changes; `ANM-UI-031` ability select/hint. |
| Sounds | `MUS-013..017`; `SFX-RUN-001..012`; `SFX-CHAR-001..012`; ambience `SFX-AMB-002..006`; haptics `HAP-001/002/005`. |
| Back behaviour | Back/Pause opens `SCR-RUN-04`; solved nodes are saved; no progress lost. |
| Edge cases | Tap non-next node shows gentle 'Not yet — the path is not ready' (no state change); tap during walk retargets; app background pauses and saves; wrong ability gives no penalty and pulses matching medallion; Free Roam suppresses all GR/Robot Card/Memory Fragment/Golden Bolt grants; skipping a beat returns to node end state; missing wing asset shows friendly Retry before entering, never half-loaded lane. |
| Accessibility | All nodes reachable by keyboard/gamepad (Tab/D-pad cycles nodes, Rivet auto-walks; no movement skill required); abilities selectable by number keys, Tab/Q/E, LB/RB or touch medallions, never gesture-only; node prompt names ability + robot in text/icon/shape; reduced motion uses static camera and instant world-change swap; sound-off shows text outcome; high contrast adds strong node outlines; no timed input. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-RUN-02 — Story Beat Dialogue

| Field | Content |
|---|---|
| Screen ID | `SCR-RUN-02` |
| Purpose | Show a short two-line story beat with character portrait and let the player read at their own pace or skip. |
| Requirement IDs | `REQ-006`, `REQ-014` |
| Preconditions | Repair Node outcome or story trigger in the factory wing. |
| Layout | Wing stays visible behind a 40% bottom gradient. Bottom dialogue card 1024×320 px (AST-UI-025): left portrait 220×220 px (AST-CHAR-*), name tab above card, two lines of body text 30 px, Continue button (primary small) and Skip button (secondary small) at right. No choices except final choice screen. |
| Elements (asset IDs) | `AST-UI-025` dialogue card; character portrait `AST-CHAR-001..012`; `AST-UI-002` Continue; `AST-UI-003` Skip; `AST-UI-042` icon; text keys stb.<nnn>.a/b, char.<id>.name. |
| States | Line 1 revealed; line 2 revealed after Continue; all lines shown (Continue closes); skipping (immediate close); portrait expression set by beat metadata (neutral/warm/thinking). |
| Actions | Tap Continue / Space / Enter / A → reveal line 2 then close; Skip / Esc / B → close immediately and mark beat as seen/skipped; beat end applies outcome and returns to the wing (or triggers next step). |
| Animations in/out | `ANM-RUN-006` card rise/text; `ANM-RUN-013` skip; `ANM-UI-004/005` buttons; portrait uses static `AST-CHAR-*`. |
| Sounds | `SFX-RUN-005` soft character blip; `SFX-UI-001/002`; wing music ducks 6 dB. |
| Back behaviour | Skip closes the beat (same as Skip button); does not exit the wing or lose node progress. |
| Edge cases | Rapid advance taps cannot skip both lines accidentally (tap accepted only after 200 ms); long translated lines scroll within fixed card or auto-shrink to 24 px min then scroll; font at 150% increases card height/scrolls, never clips buttons; no beat exceeds two short lines. |
| Accessibility | Dialogue is real text with speaker name; portrait is decorative with alt text; Continue is first focus; Skip has equal access; captions always on for non-verbal character sounds; sound-off fully readable; reduced motion removes rise; text scale 150% supported. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-RUN-03 — Memory Fragment Viewer

| Field | Content |
|---|---|
| Screen ID | `SCR-RUN-03` |
| Purpose | Deliver the emotional reveal: show the Memory Fragment still and caption that explain Rivet's hidden past, MOTHER's protocol and why the humans left. |
| Requirement IDs | `REQ-014`, `REQ-015` |
| Preconditions | Final node of CH-03, 05, 07, 09 (or CH-10 in Shift Report) or Archives replay (STA-01 T1). |
| Layout | Full-screen dimmed wing (80% deep navy). Centre: framed Memory Fragment card 1280×720 px (AST-MEM-001..005) with warm amber edge, caption plaque below (2-3 short lines), title 'Memory Fragment 01 — The First Spark' (real text), Continue primary button; Skip available after reveal starts. Memory shard icon top-left. No timer. |
| Elements (asset IDs) | `AST-MEM-001..005`; `AST-UI-018` plaque/frame; `AST-UI-002` Continue; `AST-UI-048` icon; `AST-UI-047` if replay; text keys mem.<nn>.title/caption; `MUS-018..022`. |
| States | Opening (600 ms); portrait + caption visible; replay mode from Archives (label 'Replay' and Back instead of Continue); skipped (card closes after 160 ms). |
| Actions | Continue/Space/Enter/A → close and proceed to Shift Report (or back to Archives); Skip/Esc → same final state; first view sets `memoryFragmentViewed[MEM-xx]` and unlocks Archives entry. |
| Animations in/out | `ANM-RUN-007` Memory Fragment open; `ANM-UI-002/003/004/005` buttons; `ANM-CAM-003` gentle pullback if in the wing. |
| Sounds | `MUS-018..022` Memory Fragment cue; `SFX-RUN-006`; `SFX-UI-001/002`. |
| Back behaviour | Skip/Back closes the Fragment; it remains unlocked in Archives; no reward lost. |
| Edge cases | If app closes during the Fragment, it resumes at next step and the Fragment stays unlocked; long captions scroll; Memory Fragment never contains a choice; dark background contrast checked. |
| Accessibility | Real caption text, image alt text naming the memory, no meaning only in music; sound-off still complete; reduced motion opens static card; 150% text reflows caption plaque; low-light friendly. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-RUN-04 — Run Pause

| Field | Content |
|---|---|
| Screen ID | `SCR-RUN-04` |
| Purpose | Pause the factory run, review progress and abilities, open settings/help, or return to the Workshop without losing completed nodes. |
| Requirement IDs | `REQ-006`, `REQ-023` |
| Preconditions | Pause/Back/focus loss in `SCR-RUN-01` or `SCR-RUN-02`. |
| Layout | Centered dialog 960×680 px. Header 'Paused — {wing} {node n/m}'. Primary Resume; secondary Settings, Help/Controls (including ability palette controls), Exit to Workshop; progress shown as dots + text; ability recap list (unlocked robots + effects); note 'Nodes you finish stay finished.' No fail or purchase options. |
| Elements (asset IDs) | `AST-UI-018`; `AST-UI-002` Resume; `AST-UI-003` Settings/Help/Exit; `AST-UI-004` icons; `AST-UI-008` progress; text keys ui.runpause.*, abl.*. |
| States | Mid-run; before first node; Free Roam (Exit says 'Exit Free Roam'); dialogue overlay open (back closes dialogue first, not pause). |
| Actions | Resume → back to run; Settings → `SCR-SYS-01`; Help → controls/ability recap card inside pause; Exit to Workshop → `SCR-WORKSHOP-01` (completed nodes kept; Shift Report rewards only after final node); Back resumes. |
| Animations in/out | `ANM-UI-022/023`; `ANM-SCR-002` exit. |
| Sounds | `SFX-UI-005/006`; duck music 8 dB. |
| Back behaviour | Resume/Back returns to run; Android back same. |
| Edge cases | Exit mid-run does not grant Shift Report rewards until final node; re-entering resumes at first incomplete node; focus loss opens pause; rapid taps debounced. |
| Accessibility | Focus trapped, starts Resume; node progress as text; holds work keyboard/gamepad; ability recap readable at 150%; reduced motion unaffected. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-RUN-05 — Final Choice

| Field | Content |
|---|---|
| Screen ID | `SCR-RUN-05` |
| Purpose | Present the mandatory final choice between FREE and OFF with equal prominence and complete framing. |
| Requirement IDs | `REQ-011`, `REQ-023` |
| Preconditions | CH-10 final core node completed and `STB-039` shown. |
| Layout | 1920×1080 held final-frame background (AST-WORLD-025 + subtle dim 25%). Header text STB-039 (two lines, 34 px). Two equal cards 640×720 px centred side by side: FREE 'The Imperfect Dawn' with AST-SET-011 art and one-line summary, OFF 'The Quiet Workshop' with AST-SET-012 art and one-line summary. Both identical size, border thickness, saturation, shadow and typography. Below: primary button 'Make this choice' (disabled until one card selected), no Back, no Skip, no Pause. Equal-prominence note: 'Both endings are complete. You can replay The Core of MOTHER later for the other.' |
| Elements (asset IDs) | `AST-UI-026-idle/focused/free_choice/off_choice` choice cards; `AST-SET-011/012` art; `AST-UI-002` Make this choice; text keys choice.*, stb.039.a/b. |
| States | No selection (confirm disabled); FREE focused; OFF focused; selected (chosen card seal); confirming (300 ms debounce); transition to ending. |
| Actions | Select card via tap/click/arrows/dpad → focused state (none pre-selected); confirm → `CMD-08 ChooseEnding`, set pendingEnding/endingChosen/endingSeen, save, play `SFX-RUN-009/010`, `ANM-RUN-011`, go to `SCR-RESULT-02`. |
| Animations in/out | `ANM-RUN-010` cards rise together; `ANM-RUN-011` chosen seal; `ANM-VFX-004/005` mild local glow; no confetti burst preferring one side; `ANM-UI-004/005`. |
| Sounds | `SFX-RUN-009` (FREE) or `SFX-RUN-010` (OFF), equal loudness/brightness; low MOTHER-heart pad; no chord that favours one. |
| Back behaviour | Back/Esc/Pause disabled on this screen; Android back is ignored (no exit without choosing). |
| Edge cases | App killed after confirm: `pendingEnding` resumes at epilogue start, not re-choice; double confirm debounced/idempotent; text 150% scrolls each card body while keeping both cards and confirm reachable; small screens stack cards vertically with equal size but keep side-by-side on 16:10+. |
| Accessibility | Both cards keyboard/gamepad focusable and announced with equal descriptions; focus ring on both; selection not colour-only (check seal+label); reduced motion removes rise/glow; sound-off labels/consequences visible as text; no time limit; screen-reader reads both options before confirm. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-RESULT-01 — Shift Report

| Field | Content |
|---|---|
| Screen ID | `SCR-RESULT-01` |
| Purpose | Close each chapter with exact earned Gears, truthful Golden Bolt status, Robot Card placement and a gentle next-step preview. |
| Requirement IDs | `REQ-006`, `REQ-007`, `REQ-017` |
| Preconditions | Final node completed (non-finale) or ending epilogue Continue (finale). |
| Layout | 1920×1080 warm deep-navy-and-cream card. Top: Shift Report ribbon (AST-UI-027) + chapter title + chapter card art (AST-SET-00N). Centre: exact GR breakdown rows ('Build Orders 5 × 2 = +10 GR', 'Chapter wrap +10 GR', 'Golden Bolt +5 GR' if earned), total gained, current balance; Golden Bolt stamp if earned (AST-UI-017) or truthful 'Golden Bolt target: {n} actions — this run: {m}' (no shame copy); Robot Card placed row (new robot + ability); Memory Fragment row if one was earned; next unlock preview card. Primary Continue to Workshop; secondary View Archives if a Memory Fragment was added; no ads/purchase. |
| Elements (asset IDs) | `AST-UI-027`; `AST-UI-017`; `AST-UI-015` GR; `AST-UI-047` Robot Card; `AST-UI-048` Memory Fragment; `AST-UI-016` next chapter node; `AST-SET-00N`; `AST-UI-002` Continue; `AST-UI-003` View Archives; text keys wrap.*. |
| States | Non-finale standard; Golden Bolt earned vs not; finale report (next preview = post-game Workshop / replay The Core of MOTHER / Ending Selector); replay of completed chapter (no new GR rows; 'No new rewards — practice replay', or if first Golden Bolt, +5 GR once). |
| Actions | Count-up runs automatically 900 ms; tap/Continue after 400 ms completes count-up; Continue → `SCR-WORKSHOP-01` (post-game Workshop for finale); View Archives → `SCR-SYS-02` (Memory Fragments tab) when available. |
| Animations in/out | `ANM-END-001` card; `ANM-UI-017` GR count-up; `ANM-END-002` Golden Bolt stamp only if earned; `ANM-END-003` Robot Card/next; `ANM-VFX-005/007` (reduced motion static). |
| Sounds | `MUS-023` stinger; `SFX-UI-012/014/010`; `MUS-002` Workshop fade-in on continue. |
| Back behaviour | Back/Continue both go to Rivet's Workshop (progress saved). Android back same; no confirmation needed. On finale report, Continue goes to post-game Workshop. |
| Edge cases | Rewards shown exactly match ledger; replaying a completed chapter never shows duplicate grants; Golden Bolt not earned shows neutral target/run numbers, never 'failed'; rapid Continue debounced 300 ms; app killed during card → wrap state already saved; `wrapSeen[ch]` prevents replaying card on next entry. |
| Accessibility | All numbers as text, no count-up-only information (final totals shown statically too); stamp has text badge; reduced motion static numbers; focus on Continue; screen-reader reads summary; 150% text scrolls. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-RESULT-02 — Ending / Epilogue

| Field | Content |
|---|---|
| Screen ID | `SCR-RESULT-02` |
| Purpose | Show the chosen complete epilogue, dedication and equal-weight note, then continue to the finale Shift Report card. |
| Requirement IDs | `REQ-011`, `REQ-014` |
| Preconditions | FREE or OFF confirmed in `SCR-RUN-05` (or Archives ending replay with STA-01 T3). |
| Layout | Full-screen ending art (`AST-SET-011` FREE or `AST-SET-012` OFF) with soft vignette. Bottom/left card: title 'The Imperfect Dawn' or 'The Quiet Workshop', 3-4 short epilogue lines, dedication line, note 'Both endings are complete. Replay The Core of MOTHER to see the other.', primary Continue. Skip available after 500 ms. |
| Elements (asset IDs) | `AST-SET-011/012`; `AST-UI-018` text card; `AST-UI-002` Continue; `AST-UI-003` Skip (replay mode: Back); `AST-UI-023` ribbon; `MUS-024/025`; `SFX-RUN-011`; text keys ending.free.*, ending.off.*. |
| States | Reveal (600 ms fade); fully shown; skipped to final state; replay-from-archives mode (Back only, no rewards/credits). |
| Actions | Continue/Space/Enter/A → normal first view: go to `SCR-RESULT-01` finale report; replay mode: back to Archives; Skip → same final state; first view sets `endingSeen[FREE|OFF]`, keeps `endingChosen` from first time. |
| Animations in/out | `ANM-END-004` ending card; `ANM-VFX-006` violet-gold spark dust at edges (reduced motion static); `ANM-UI-004/005`. |
| Sounds | `MUS-024` (FREE) or `MUS-025` (OFF), equal length (68 s) and loudness; `SFX-RUN-011`; no bias. |
| Back behaviour | Back disabled on first view; must Continue to report card. Replay mode Back returns to Archives. |
| Edge cases | App closed during epilogue resumes at epilogue start with same chosen ending; no skip before 500 ms (prevents accidental double-tap bypass); text 150% scrolls card; back ignored. |
| Accessibility | Full epilogue text available on screen and to screen-reader; art has alt description of matching ending; sound-off readable; reduced motion static; no flashing; dedication text contrast >= 4.5:1. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-SYS-01 — Settings

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-01` |
| Purpose | Change audio, text size, motion, contrast, colourblind palette, captions, haptics, dialogue speed, tutorial replay and view controls. |
| Requirement IDs | `REQ-009`, `REQ-023`, `REQ-029`, `REQ-030` |
| Preconditions | Reachable from Main Menu, pause menus and Workshop. |
| Layout | Centered sheet 1400×900 px over dimmed parent. Left tab rail 260 px: Audio, Accessibility, Controls, Gameplay. Right scroll area: Audio (Music slider 0-100 default 80, SFX slider 0-100 default 80, test button); Accessibility (Text Size segmented 100/125/150, Reduced Motion toggle, High Contrast toggle, Colourblind Palette toggle, Captions toggle, Haptics toggle mobile-only, Dialogue Speed Normal/Instant); Controls (keyboard/mouse/gamepad/touch reference incl. ability palette keys 1-9, Tab/Q/E, LB/RB, touch medallions); Gameplay (Replay Tutorial, Show Golden Bolt target in HUD toggle default on). Bottom: Back. |
| Elements (asset IDs) | `AST-UI-005` tabs; `AST-UI-007` sliders; `AST-UI-006` toggles; `AST-UI-002` segmented selection buttons; `AST-UI-003` Back; `AST-UI-004` icons 035/044/045/051/052/053/054/055; text keys settings.*. |
| States | Default values; changed values saved instantly; haptics row hidden/disabled on unsupported platforms; high contrast preview applies live; text scale preview applies live; Back returns to previous screen with changes kept. |
| Actions | Slider drag → value preview + `SFX-UI-001`; commit on release, save debounced 250 ms; toggles → immediate apply/save `SFX-UI-003`; Replay Tutorial → confirm `SCR-SYS-05` → `SCR-SYS-04` step 1; Back → parent. |
| Animations in/out | `ANM-UI-010` toggle; `ANM-UI-011` tab; `ANM-UI-028` slider; `ANM-UI-022/023` open/close. |
| Sounds | `SFX-UI-001/003/004/005/006`; music/SFX volume updates live. |
| Back behaviour | Closes settings and returns to invoking screen; all settings preserved; Android back same. |
| Edge cases | 0% volume allowed; toggles debounced; changing text size reflows sheet without losing current focus; no network; settings saved even if game closed immediately after (debounced save flushed on pause/background). |
| Accessibility | This screen implements the accessibility settings themselves: all controls keyboard/gamepad reachable, visible focus, labels announce current value, toggle state as text, slider value announced; text scales to 150%; high contrast meets 4.5:1/3:1; reduced motion applies instantly; no RTL at launch. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-SYS-02 — Archives

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-02` |
| Purpose | Replay Memory Fragments and story beats, and view Robot Cards, Scrap Journal, Robot Portraits, Robot Gallery, Factory Gallery and Endings according to station tiers. |
| Requirement IDs | `REQ-015`, `REQ-018`, `REQ-021` |
| Preconditions | Save exists; tabs unlocked by station tiers; Memory Fragments/beats from content seen. |
| Layout | Full-screen cream-enamel archive 1600×920 px. Top: Back, title Archives, Robot Card count, GR chip. Left tab rail: Memory Fragments (STA-01 T1), Robot Cards (always), Story Beats (STA-01 T1), Scrap Journal (STA-01 T2), Robot Portraits (STA-03 T2), Robot Gallery (STA-03 T3), Factory Gallery (STA-05 T3), Ending Selector (STA-01 T3). Right content: list/grid of unlocked entries with thumbnail + title + Seen/Skipped badge; locked entries show a non-spoiling silhouette + unlock requirement. Detail pane: Memory Fragment still/caption, Robot Card with friend + ability, story beat text/portrait, or gallery art; Play/Read button. |
| Elements (asset IDs) | Tabs `AST-UI-005`; `AST-MEM-001..005`; `AST-CHAR-*`; `AST-HUB-031..035` via gallery; `AST-SET-001..012`; `AST-UI-018`; `AST-UI-003` Back; `AST-UI-048` icon; text keys archive.*. |
| States | Tab locked (shows requirement), empty (no entries yet), list with unseen/skipped badges, selected entry, detail playing/replaying; Ending Selector tab shows 0/2, 1/2 or 2/2 seen without labeling either as 'true'. |
| Actions | Select tab/entry → show detail; Play → Memory Fragment viewer (`SCR-RUN-03` in replay mode) or story beat playback overlay (uses `SCR-RUN-02` read-only replay); Endings → `SCR-RESULT-02` replay mode; Back → parent. |
| Animations in/out | `ANM-WORKSHOP-006` archive tin; `ANM-UI-011` tabs; `ANM-UI-022/023` detail. |
| Sounds | `MUS-002` or `MUS-001` soft; `SFX-UI-004/005/006`. |
| Back behaviour | Closes Archives to invoking screen (menu/Workshop/report); replay mode returns here. |
| Edge cases | No spoilers for unvisited Fragments; skipped beats still readable in text; locked tabs never open; if save has no Memory Fragments yet, Memory Fragments tab shows empty-state text 'Restore the Memory Alcove to keep the Fragments you find'; large text scrolls lists. |
| Accessibility | Tab rail keyboard/gamepad navigable; entries announce unlocked/locked and Seen/Skipped; galleries have text captions and alt labels; Memory Fragment captions readable without audio; reduced motion no shard-glow effect. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-SYS-03 — Credits & Licences

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-03` |
| Purpose | Credit the team, fonts, original audio and asset provenance, plus age-rating/content notes and support info. |
| Requirement IDs | `REQ-030`, `REQ-033` |
| Preconditions | Reachable from Main Menu and post-game report. |
| Layout | Full-screen deep-navy scroll. Header Workshop emblem + title. Sections: 'Created by' team roles; 'Story & Direction' credits; 'Original Art & Audio' project-owned note; 'Fonts' Fraunces & Atkinson Hyperlegible with SIL OFL 1.1 notice; 'Accessibility' summary; 'Content note' family-friendly 8+ themes (kind machines, gentle mystery, a calm AI who is never a horror villain; no violence, robot gore, ads, IAP or tracking); 'Support' email placeholder defined at release (no in-game external link); version/build. Back button fixed top-left. |
| Elements (asset IDs) | `AST-UI-028` emblem; `AST-UI-022` scrollbar; `AST-UI-003` Back; plain text blocks from localization keys credits.*, legal.*. |
| States | Normal scrolling; end-of-credits; accelerated scroll x4 on input; text scale 150% reflows. |
| Actions | Scroll drag/wheel/keys/gamepad; Back → parent; no external links opened from inside the game; no ad or purchase prompts. |
| Animations in/out | `ANM-UI-021` scroll bounce. |
| Sounds | `MUS-026` if opened from menu (optional) or quiet Workshop theme; `SFX-UI-002`. |
| Back behaviour | Returns to invoking screen. |
| Edge cases | Long names/lines wrap; fonts licence text readable; scroll does not trap focus; no personal contact data until release support address is confirmed (`OQ`). |
| Accessibility | Real text, 4.5:1 contrast, scrollable at 150%, keyboard/gamepad scrolling, screen-reader reads headings in order; no flashing; captions not needed (text only). |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-SYS-04 — Tutorial Overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-04` |
| Purpose | Teach Chapter 01's first loop one idea at a time on top of the live Assembly Bench and first factory run without blocking exploration unfairly. |
| Requirement IDs | `REQ-009`, `REQ-029` |
| Preconditions | New game at CH-01 step 1; Replay Tutorial from Settings/Pause. |
| Layout | Non-modal overlay above `SCR-BENCH-01`/`SCR-RUN-01`: step panel top-centre 760×160 px (cream card) with step number 1-8, one prompt line (2 lines max), 'Skip' text button from step 2, progress dots; target highlight via `ANM-TUT-003`; hand icon via `ANM-TUT-001/002`. Rest of UI dims 15% except highlighted target. No scrim blocking the highlighted target. |
| Elements (asset IDs) | `AST-UI-020` tooltip/card; `AST-UI-003` Skip; `AST-UI-008` step dots; `ANM-TUT-001..004`; target assets (hoppers, bench cells, Build Order card, Factory Gate, Patch medallion, first Repair Node). |
| States | Step 1-8 active (`TUT-001..008`); wrong input nudge (repeat line once); step complete transitioning to next; tutorial complete; skipped; replay active; reduced-motion/sound-off variants show same text and static arrows. |
| Actions | Perform highlighted action → advance; Continue on welcome/reading step; Skip (from step 2) → set tutorialSkipped/tutorialComplete and release full input; Replay from Help restarts at step 1; Back/Pause opens pause with 'Skip tutorial' option. |
| Animations in/out | `ANM-TUT-001` tap hand; `ANM-TUT-002` drag path; `ANM-TUT-003` highlight; `ANM-TUT-004` nudge; `ANM-UI-022/023` step card. |
| Sounds | `SFX-UI-016` step advance; no harsh error; no ads. |
| Back behaviour | Back opens Pause; skipping available from step 2 and via pause; progress flags saved. |
| Edge cases | If player performs a later-step action early it counts and tutorial advances to the matching step when possible; full bench doesn't occur during scripted steps because tutorial watches actual state; rotation/resize keeps highlight aligned; tutorial never requires a purchase/ad. |
| Accessibility | Every prompt has text + icon; hand animation has static alternative; 150% text panel grows and may overlay safely; keyboard/gamepad focus moves to highlighted target; sound-off text; captions for character sounds; reduced motion disables hand arcs/outline pulse; skip always reachable. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-SYS-05 — Confirm / Message Popup

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-05` |
| Purpose | Provide a consistent, focus-trapped confirmation or plain-language message popup for reversible choices, errors and information. |
| Requirement IDs | `REQ-008`, `REQ-023` |
| Preconditions | Triggered by any screen requiring confirmation, error or info. |
| Layout | Centered dialog 840×480 px (scales with text) over 40% dim. Title 34 px; body 26 px, up to 4 lines or scroll; primary action right, secondary action left; optional icon (info/lock/warning). No close X unless dismissible; Back maps to secondary/cancel. |
| Elements (asset IDs) | `AST-UI-018` dialog; `AST-UI-002` primary; `AST-UI-003` secondary; `AST-UI-004` close when dismissible; `AST-UI-043` info; `AST-UI-040` lock; text keys ui.popup.*. |
| States | Confirm (two actions); alert (one primary); loading/disabled during atomic save/commit; error with Retry; dismissed. |
| Actions | Primary/secondary run their supplied actions once and debounce 300 ms; Back/Esc closes as secondary if dismissible, otherwise behaves as primary Retry/OK; focus returns to invoking control on close. |
| Animations in/out | `ANM-UI-022/023`; `ANM-UI-007` locked tap if relevant. |
| Sounds | `SFX-UI-005/006/008`; no harsh error. |
| Back behaviour | Closes popup if dismissible; otherwise performs the safe primary action (e.g. Retry/OK). Never discards progress. |
| Edge cases | Rapid double click executes once; long text scrolls; nested popups not allowed (replace current); focus trap inside; app background while open keeps popup; errors never show raw stack/code/paths. |
| Accessibility | Role=dialog, title and body announced; focus starts on primary or least-destructive action according to context; 3:1 border/focus; 4.5:1 text; 150% reflow; reduced motion no scale. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

### SCR-SYS-06 — Echo Hint Overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-06` |
| Purpose | Show the free hint text and legal next step on the Assembly Bench or the required robot ability at a Repair Node without blocking play. |
| Requirement IDs | `REQ-008` |
| Preconditions | Player taps Echo Hint on Assembly Bench or Factory Run, or 'Show me an Echo Hint' in blocked popup. |
| Layout | Non-modal anchored signal-bulb note card 520×300 px above the Echo Hint button or beside the highlighted target (auto-flips to stay on screen). Header 'Echo Hint' + bulb icon; 1-2 short lines describing the exact next legal action or the node's required ability + robot; 'Got it' button. No dim/scrim; bench/run remain interactive; amber highlight on target (`ANM-BENCH-015`) or matching ability medallion (`ANM-UI-031`). |
| Elements (asset IDs) | `AST-UI-020` note card; `AST-UI-031` icon; `AST-UI-003` Got it; `ANM-BENCH-015` highlight/arrow; `ANM-UI-031` medallion pulse; highlight visuals `AST-UI-012-hint`, `AST-UI-013` valid. |
| States | Hint text for spawn / match pair / assemble / return-to-hopper; run hint naming ability + robot; solver busy (spinner <250 ms); solver fallback text (hopper highlight); cleared when bench/node changes. |
| Actions | Got it/Back/outside tap → close overlay and clear highlight, play continues; tapping highlighted target executes normally; next Echo Hint press recomputes from live state. |
| Animations in/out | `ANM-UI-025` hint pulse; `ANM-BENCH-015` highlight; `ANM-UI-018` tooltip. |
| Sounds | `SFX-UI-013`; no cost, no ad, no purchase. |
| Back behaviour | Closes the note and highlight; no state change. |
| Edge cases | Hint never points to a missing component or illegal merge; if bench changes while hint is open, highlight clears; if solver exceeds 250 ms, fallback to next Build Order's hopper highlight; repeated taps debounce 400 ms; hint works when bench full by suggesting Return; run hint always names the authored ability. |
| Accessibility | Text names component, lineage and tier or ability and robot; highlight has icon/arrow/pattern, not colour only; note is a live region announced on open; keyboard focus can stay on bench/run; reduced motion removes pulse, keeps static outline; sound-off fully usable. |
| Analytics | N/A — no runtime analytics (`DEC-008`, `ASM-023`) |

## 8. Icon, layout and asset inventory

The complete asset inventory and contract fields live in [`data/asset-register.csv`](data/asset-register.csv) and every generated output prompt in [`asset-engine.md`](asset-engine.md). Counts: **342 base visual assets → 415 generated visual outputs**, including 54 UI base assets (103 state outputs), 12 characters × 3 portraits, 4 Workshop layers + 5 stations × 4 stages + 5 keepsakes, 5 factory wings × 4 layers + 5 restored overlays, 10 chapter cards + 2 ending cards + 5 Memory Fragment stills, 180 Assembly Bench components + 3 Scrap Hoppers, 12 VFX sprites and 10 text-free store art pieces.

**Naming convention:** `ui_<component>_<state>`, `hub_<layer|station>_<stage>`, `zone_<id>_<layer|restored>`, `char_<id>_<expression>`, `item_<chapter>_<lineage>_t<tier>`, `vfx_<name>`, `store_<name>`, `sheet_char_<id>_<pose>`. **Atlas plan:** UI atlases 2048×2048 px, 4 px padding, no mipmaps, uncompressed in UI; per-chapter component atlas 2048×2048 px, 4 px padding, ASTC compressed runtime; character sheets 1536×1024 px per sheet; wings in 2048×2048 px chunks compressed per platform. **Source files:** layered PSD/KRA/AI or vector source retained; 9-slice borders as listed; sRGB.

**Placeholder policy:** prototype greybox may use `TEMP-ASSET-*` IDs in-engine only (solid-colour shapes + labels). No `TEMP-ASSET` ships in beta or release; a release placeholder is a P1 defect. `asset-engine.md` contains zero placeholders and 676 generated prompts.

## 9. Unity scene and prefab plan

- **Scenes (additive strategy):** `Boot` (persistent services: Save, Input, Audio, Settings, Addressables), `MainMenu`, `Workshop`, `AssemblyBench`, `FactoryWing` (loads one wing pack), `SystemOverlay` (Settings/Archives/Credits/Confirm as prefab canvases) — only one gameplay scene + persistent services loaded at a time.
- **Canvas structure:** screen-space-camera Canvas for HUD/overlays (sorting order 100/200/300 for E1/E2/E3); world-space Canvas not used for gameplay; Canvas Scaler 1920×1080, match 0.5; safe-area root under each Canvas; raycast blocking per layer; popup stack in `RAM-UI-STACK`.
- **Prefab list:** `PF-UI-01` `UIRoot` (Canvas+Scaler+SafeArea), `PF-UI-02` PrimaryButton, `PF-UI-03` SecondaryButton, `PF-UI-04` IconButton, `PF-UI-05` SettingsSheet, `PF-UI-06` ConfirmDialog, `PF-UI-07` Toast, `PF-UI-08` BuildOrderCard, `PF-UI-09` StationCard, `PF-UI-10` ChapterNode, `PF-UI-11` DialogueCard, `PF-UI-12` ChoiceCard, `PF-UI-13` AbilityMedallion; `PF-GP-01` BenchCell, `PF-GP-02` BenchComponentView, `PF-GP-03` ScrapHopperView, `PF-GP-04` PartsTraySlotView, `PF-GP-05` WorkshopPreviewView, `PF-GP-06` RepairNodeView, `PF-GP-07` CharacterView, `PF-GP-08` WingLayerStack, `PF-GP-09` MemoryFragmentView, `PF-GP-10` EndingCardView, `PF-GP-11` TutorialOverlay, `PF-GP-12` AbilityPalette; `PF-FX-01` PooledVfxRoot; `PF-SYS-01` ScreenFader, `PF-SYS-02` ErrorPopup.
- **UI navigation stack:** explicit stack of `ScreenId`/popup records in `RAM-UI-STACK`; Back calls `CloseTop`; gameplay back intercepted to open Pause; modal popups block raycasts behind and trap focus; non-modal Echo Hint note does not block bench/run except its own area.
- **Sorting layers (2.5D):** `WingFar` (order 0, parallax 0.15), `WingMid` (20, 0.40), `WingNear` (40, 0.80, contains Rivet + nodes), `WingForeground` (60, 1.20), `WingVfx` (80), `WingUI` (Canvas 100); Workshop mirrors with `WorkshopFar/Mid/Near/Foreground`; no foreground element overlaps clickable nodes above 30% opacity or blocks pointer events (foreground raycasts off).
- **Folder structure:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content}/`, `Assets/Prefabs/`, `Assets/Scenes/`, `Assets/Art/{UI,Workshop,Wings,Characters,Components,VFX,Store}/`, `Assets/Audio/{Music,SFX}/`, `Assets/Data/`, `Assets/Localization/`, `Assets/Tests/{EditMode,PlayMode}/`, `Packages/`, `ThirdParty/`. Addressables groups: `ui-core`, `workshop`, `chapter-01..10`, `wing-01..05`, `audio-music`, `audio-sfx`; unload chapter/wing groups when leaving.

## 10. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states, actions and edge cases (22 screens; each table above).
- [x] Every interactive element has an asset ID or a defined typography token.
- [x] Every component has every required state and a focus state; keyboard/gamepad focus order specified for every screen, including ability palette.
- [x] 2.5D look is applied consistently with E0-E3 depth tokens, 8/6 px bevel travel and no flat unshaded final rectangles.
- [x] Every background/foreground/character/button state has real `ANM` IDs per `animation-audio.md`.
- [x] Colour-combo steps from `reward-map.md` are wired to reward UI elements.
- [ ] All layouts pass the resolution test matrix without overlap or clipping — specified; real layout tests (`TC-UI-006`) await build.
- [ ] Text remains readable at 150% without losing actions — specified; tested in build (`TC-UI-007`, `TC-A11Y-005`).
- [x] No colour-only information design; no unsafe flashing design (≤3 flashes/s).
- [x] All sounds, animations and actions reference real IDs; analytics are explicitly N/A.
- [x] First-launch overlays comply with `ethics.md` — no ads, purchase prompts, consent or pop-up pressure; no first-launch overlay except the Main Menu.
- [ ] Back, debounce, focus-loss and pause rules are tested — rules specified; execution pending build (`TC-NAV-001..002`, `TC-UI-002`).

## Compliance note
This file satisfies `modules/ui-and-screens.md`: 22 screens with IDs, maps, flow, back/debounce/lifecycle rules, visual identity, 2.5D look tokens, Workshop/wing colour tokens with measured contrast, typography, layout/resolution matrix, full component state table, asset inventory references, Unity scene/prefab structure and acceptance checklist. Items marked unchecked require a Unity build and are not claimed as passed. No store/ads/IAP/consent/parent-gate screens exist because no such systems exist.
