# Art Direction, 2.5D Look and Asset Pipeline

Owner of art direction, the 2.5D look system, asset contract, production workflow, inventory summary, budgets and placeholder policy. Machine-readable contract: [`data/asset-register.csv`](data/asset-register.csv). Full prompts for every generated output: [`asset-engine.md`](asset-engine.md). Animation/audio register: `animation-audio.md`. Screen-level layout: `screens-and-ui.md`.

## 1. Art direction

**Positioning.** A warm retro-futurist workshop fable: a hand-made toybox diorama of kind little machines, copper and enamel, brushed gears and rivets, warm lamps and enormous quiet factory halls. Everything looks touchable and cared for — even the sleeping factory is calm and waiting, never haunted or broken. The Workshop feels like a tiny home you could hold; the five factory wings feel vast but friendly.

- **Five reference adjectives:** **warm, handcrafted, gently retro-futurist, tender, curious**.
- **Mood board in words (six references):**
  1. A tiny copper-and-teal maintenance robot with one big lens eye holding a glowing gear in a warm workshop, horseshoe magnet on its chest.
  2. A hand-cut pop-up diorama of a huge quiet assembly line with hanging robot arms under safety-yellow lamps and half-built friendly robot frames.
  3. A sleeping glass laboratory with soft cyan and violet lamps, curved beakers and floating dust motes.
  4. A pipe tunnel with slow steam curls, rust-orange valves and warm amber work lights.
  5. A tall quiet tower lit in cool cyan and warm gold, soft cable arcs between pylons, a calm red-orange lens glowing far above.
  6. A colossal calm geometric lens-face of white and soft red-orange segments suspended in cable roots, with a gentle heartbeat glow and warm gold sparks.
- **Palette mood:** deep navy and slate anchors, warm cream and enamel surfaces, copper teal, warm amber and soft coral accents. Base gameplay stays calm; high-saturation teal/gold/copper/coral/rose/violet light is reserved for reward hits (`reward-map.md`).
- **Shape language:** rounded chassis corners, circular lens eyes, horseshoe magnets, rounded gear teeth, soft rivets and cable curves; 12-24 px corner radii at reference. No aggressive spikes, weapons, blades or threatening silhouettes.
- **Material language:** brushed copper, enamel paint, brass, warm glass, felt, wood, soft rubber cable, pearl white lens. Merge tiers share a brightness/growth progression: tiny hand-forged part → sturdier paired part → lively small assembly → confident sub-assembly → hero component with inner glow → iconic master component with amber halo.
- **Lighting:** fixed top-left 45° warm amber-gold key light; lit top-left edge and shaded bottom-right edge on every object; soft contact shadows; local practical lights (workshop lamps, conveyor lamps, lab glass, tunnel lamps, tower lights, MOTHER's heartbeat) carry warmth; no flat ambient-only render.
- **Scale and readability:** wing art built so Rivet at ~110 px tall reads against 4-layer 3840×2160 backgrounds; bench components at 256 px sprites must read at 48 px; UI icons at 128 px read at 32 px; silhouettes have one recognizable gesture at 25% size.
- **Camera relationship:** orthographic side view for the Workshop and factory wings; fixed 3/4 bench view; no first-person; camera impulses ≤4 px and disabled under reduced motion.
- **What age-appropriateness avoids:** no robot gore, broken or dying robots, screaming or begging faces, skulls, blood, horror lighting, torture, weapons, gambling/casino/slot imagery, cash registers, brand logos, existing characters or romantic/sexualized content. The sleeping factory is illustrated as quiet halls with dormant friendly silhouettes and dim lamps, not a dead wasteland. MOTHER is calm, geometric and gently glowing, never a monster or horror AI. No robot is shown in pain, trapped in a tiny barren cell, injured, decaying or distressed; "memory erasure" and "shutdown" are handled gently as story ideas, never as on-screen suffering or destruction.
- **Restoration visibility:** every factory wing has a base 4-layer diorama plus a restored overlay; every Workshop station has 4 art stages (quiet, waking, working, heart); every assembled Build Order visibly adds its robot friend/part to the chapter preview and adds its companion ability to the palette.

## 2. Dimensions, zones and the 2.5D look system

**Dimension:** 2.5D = 2D layered side-view factory dioramas with 3D-looking rendered sprites and faux depth. **No real-time 3D meshes** are used for gameplay. The 2.5D look applies to every gameplay object, background, character, UI panel, button, card, popup and icon.

| Rule | Exact specification |
|---|---|
| Faux lighting | One fixed light direction: **top-left 45°** warm amber-gold. Every object has a lit top-left edge highlight and shaded bottom-right edge shadow. Dynamic glows only for lamps, sparks, MOTHER's heartbeat and reward steps. |
| Bevels and extrusion | Primary buttons and large plaques: **8 px** bevel; secondary buttons/icons: **6 px**; panels: **6-8 px** raised lip or 3 px recessed inset. Top highlight `#FFF6E3` at 55-75% opacity, bottom lip `#10141F` at 30-45% opacity. |
| Layered depth | 3 visual layers per asset (shadow, body, highlight) plus optional rim light layer for hero pieces/characters (4 max). Background layers count separately. |
| Soft drop shadows | Offset **+6 px x / +8 px y**, blur 10-16 px, `#10141F` at **28%** for E1; E2 **16-24 px** blur; E3 **24 px** blur. No flat harsh black outline as the only depth cue. |
| Gradients and gloss | 2-3 stop gradients on every surface; soft specular highlight on enamel/brass; inner glow on interactive/hero pieces. Flat solid fills only for tiny particles and 2 px icon details. |
| Ink and outline | **4 px** `#1B2438` ink outline with rounded joins at reference scale; darker inner contour (1-2 px) on large objects for depth. Text is never heavily outlined. |
| Perspective cues | Cards/popups 3/4 top-face cue **8-12%** taller; pressable buttons may tilt up to 3° in illustrations (never the live hit target); bench components use a slight top-down 3/4 toy view. |
| Texture and material | Subtle brushed-metal/enamel grain 6-10% on backgrounds and large surfaces; material-specific highlights (copper = warm narrow specular, enamel = soft matte sheen, brass = satin yellow glint, glass = cool rim, lens = round pearl highlight). |
| Parallax and atmosphere | Every wing and the Workshop has **4 layers**: far, mid, near, foreground. Parallax factors `ASM`: **far 0.15, mid 0.40, near 0.80, foreground 1.20**. Foreground alpha ≤70%, never blocks pointer input. |
| Pressed / raised feel | Raised by bevel height; pressed moves face down **8 px (primary/secondary) or 6 px (icon)** with shadow reduced 60%, highlight dimmed; release springs back 180 ms with 4% overshoot (`ANM-UI-004/005`). |
| UI depth stack | **E0** base/recessed (shadow 0, inner 3 px); **E1** raised cards/controls (shadow 6/8 px 28%, bevel 6-8 px, 4 px ink border); **E2** panels/dialogs/choice cards (shadow 16-24 px, bevel 8 px, 4 px border); **E3** popups/toasts/tooltips (shadow 24 px, bevel 8 px, 4 px border, topmost). |
| Consistency guard | Every visual prompt repeats the five adjectives, 45° top-left light, 4 px `#1B2438` outline, 3-layer 2.5D depth, soft shadow and the palette + "2D game art, not a 3D render". |
| Accessibility guard | Depth effects respect contrast/colourblind/reduced-motion/photosensitivity rules in `accessibility-localization.md`; reduced motion swaps motion/parallax/particles for static outline/badges/text; high contrast adds 6 px key outlines to bench components/nodes/ability medallions. |

**9-slice / composite note:** Enamel panel (AST-UI-001): layered body → cream top highlight → copper-teal inner rim → enamel grain → soft shadow; 96 px border; raised lip 6 px. Buttons: body → 8/6 px bevel lip → top-left highlight → ink border → soft shadow; pressed state translates the face layer down by bevel height while shadow layer compresses. Assembly Bench cell: recessed cream centre with 3 px inner shadow + raised enamel frame + tiny rivet corner dots. The Unity developer builds these as separate sprite layers or pre-rendered state sprites; no runtime flat tint-only state changes.

### 2.1 Zone identities

| Zone ID / name | Palette | Signature instrument | Layer concept (far / mid / near / foreground) | Restored change |
|---|---|---|---|---|
| `WLD-00` Rivet's Workshop (hub) | copper #C97B4A, teal #2F7F86, warm cream #FFF3DC, safety yellow #F2C66D, deep navy #1B2A3A | plucked kalimba, toy piano, soft servo whirs | vast dark factory floor with dormant robot silhouettes / cozy cutaway with five stations / curved workbench lane with station doors at 14-86% / hanging wrenches, coiled wires, dust motes and warm sparks | every station lit amber and teal, tiny robot residents waving, warm HOME lamp above the workshop |
| `WLD-01` The Quiet Assembly Line | steel blue #3C5A78, safety yellow #F2C66D, conveyor orange #E58A4B, off-white #EDF3F5, dark slate #1F2D3D | rhythmic hand percussion, marimba, upright bass, servo clicks | vast assembly hall with tall arms and conveyor silhouettes / huge conveyor belts, half-built frames and hanging arms / metal catwalk lane with broken conveyor gap 24%, hopper console 52%, line restart switch 82% / conveyor rollers, hanging cables, dust curls, sparks | all conveyors moving in a gentle loop under warm work lamps, little assembled robots waving from catwalks |
| `WLD-02` The Abandoned Laboratories | pale teal #D8EEF0, lab white #F7FBFB, violet #7A6BC7, neon lime #B8E986, deep teal #1D4E57 | glass pads, celesta, tremolo strings, soft bubbling beakers | curving lab gallery with glass tanks, holo-charts and distant experiment dome / lab benches, specimen jars, large resonance lens, observation window / polished lab-floor lane with dark lab door 24%, resonance lens 52%, memory terminal 82% / glass reflections, floating dust motes, harmless bubbles | lab lights cyan and violet, holo-charts alive with turning gears, glass tanks sparkling, tiny robots examining beakers |
| `WLD-03` The Maintenance Tunnels | rust orange #C96B45, pipe green #4E7D6B, steam grey #AFC0BF, amber #F2B45A, dark teal #1C3F45 | low strings, bass clarinet, brushed metal percussion, soft steam hiss | maze of enormous pipes and vents with small amber emergency lamps / rusty catwalks, valve wheels, jammed scrap cart, sealed rubble pile / metal grate lane with stuck cart 24%, valve wheel 52%, collapsed tunnel mouth 82% / dripping pipes, steam curls, hanging chains | steam flowing cleanly through shining pipes, amber lamps warm, carts rolling, cleared tunnel glowing ahead |
| `WLD-04` MOTHER's Tower | slate #2A3A52, data cyan #55D6E8, signal crimson #E05A5A, pearl white #F4F8FB, gold #F2C66D | synthetic choir pad, felt piano, pulsing bass, crystalline ticks | impossibly tall server spires with cyan data columns and a huge calm red-orange lens at the top / tower walkways, security gates, soft spark arcs, great shutter door / clean metal lane with spark-field strip 24%, shutter control 52%, high-lift gate 82% / floating data motes, cable arcs, faint red-orange rim light | tower lights softening from red to warm gold, data streams flowing like music, shutters open, little robots waving |
| `WLD-05` The Core Chamber | midnight #0E1A2B, core white #EAF6FF, mother crimson #D9534F, warm gold #F2C66D, copper #C97B4A | solo piano, warm strings, low choir pad, gentle mechanical heartbeat | immense circular chamber with MOTHER's geometric core face suspended in soft light, cable roots / ring of old memory servers, central spark moat, raised core platform / polished ring lane with spark-moat bridge 24%, core platform 52%, heart console 82% / slow golden motes, soft cable arcs, calm heartbeat glow | Core Chamber glowing warm gold and cyan, MOTHER's lens open and gentle, every little robot linked by threads of light |

Every factory wing has exactly 4 base layers plus 1 restored overlay asset (`AST-WORLD-001..025`); Rivet's Workshop has 4 layers (`AST-HUB-001..004`), 5 stations × 4 stages (`AST-HUB-005..024`) and 5 keepsakes (`AST-HUB-031..035`).

## 3. Asset contract

Every asset uses the contract schema (`schemas/asset-contract.schema.json`) with column fields in `data/asset-register.csv`: `asset_id, name, category, purpose, dimension, representation, format, size, pivot, import_settings, variants, licence, source, generation_prompt, acceptance_check, mesh, rig, lod, collision, materials_or_textures, slicing_or_atlas, sorting_or_occlusion, status`.

- **Asset IDs:** `AST-<AREA>-<NNN>` with state/variant suffix, e.g. `AST-UI-002-pressed`, `AST-GP-090-default`, `AST-CHAR-004-warm`, `AST-HUB-012-default`. Each output has exactly one prompt row in `asset-engine.md`.
- **2D asset requirements:** transparent background where applicable; pivot/anchor and import settings recorded; 9-slice border for UI frames/buttons; atlas grouping and padding; sorting order and depth layer; sheet layout for character/particle strips.
- **3D fields:** `N/A — 2D/2.5D project; no mesh, rig, LOD or physics collider assets.` (The register still carries the columns with `N/A — 2D sprite`.)
- **Content examples:**
  - `AST-UI-002` Primary button, 512×220 px, 9-slice 64 px, variants default/pressed/disabled/focused/hover/success; accepts when pressed travels 8 px, focus ring visible, label area safe and cream text contrast ≥4.5:1.
  - `AST-WORLD-001` The Quiet Assembly Line far layer, 3840×2160 px, left-centre pivot, far 0.15; accepts when aligned with the other three layers and no characters/UI.
  - `AST-GP-001` Loose Bolt (Patch Frame Line T1), 256×256 px, bottom-centre, per-chapter atlas; accepts when readable at 48 px and has 1 tier pip.
  - `AST-CHAR-004` Patch portrait, 768×768 px, expressions neutral/warm/thinking; accepts when identity/colours identical across 3 expressions.
  - `AST-SET-011/012` ending art, 1920×1080 px, equal prominence/warmth, every robot alive and free in both, no baked text, neither depicts death or destruction.

## 4. Asset inventory and budgets

| Family | Base assets | Generated outputs | Notes |
|---|---|---|---|
| UI (`AST-UI-001..028`, `030..055`) | 54 | 103 | 28 frames/buttons/cards + 26 icons; multi-state components expand to 103 state rows |
| Character portraits (`AST-CHAR-001..012`) | 12 | 36 | 12 characters × 3 expressions |
| Workshop (`AST-HUB-*`) | 29 | 29 | 4 layers + 5 stations × 4 stages + 5 keepsakes |
| Factory wings (`AST-WORLD-001..025`) | 25 | 25 | 5 wings × 4 layers + 5 restored overlays |
| Chapter cards & endings (`AST-SET-001..012`) | 12 | 12 | 10 chapter cards + 2 ending cards |
| Memory Fragments (`AST-MEM-001..005`) | 5 | 5 | 5 recovered-memory cards |
| Assembly Bench components & hoppers (`AST-GP-001..183`) | 183 | 183 | 180 components (30 chains × 6 tiers) + 3 Scrap Hoppers |
| VFX (`AST-VFX-001..012`) | 12 | 12 | 6 combo steps + celebration/impulse/particles/glow |
| Store art (`AST-STORE-001..010`) | 10 | 10 | Text-free; wordmark composited later |
| **Total** | **342** | **415** | Zero missing prompts; 108 character sheets + 126 SFX variants + 27 music + 415 visual = **676 generated prompt outputs** |

**Production budgets (`ASM-017`):**
- Active texture memory: low-end Android **≤100 MB**, mid Android **≤140 MB**, high/desktop **≤220 MB**.
- Install/download: Android **≤500 MB**, iOS **≤600 MB**, Windows **≤1.2 GB**.
- Atlases: UI atlas max 2048×2048 px, 4 px padding, no mipmaps, uncompressed; per-chapter component atlas 2048×2048 px, 4 px padding, ASTC compressed runtime; wing layers split into ≤2048 px tiles, ASTC/Crunch compressed.
- Source resolution: wing layers 3840×2160 px (foreground 4096×2160 px), UI source files at 2× reference, character sheets 1536×1024 px, components 256×256 px, portraits 768×768 px.
- Compression targets: ASTC 6×6 (wings/components) and ASTC 4×4 (UI if needed); sRGB; preserve source layered files (PSD/KRA/AI or equivalent) in version control/LFS.
- Platform policy check: store size limits and asset requirements are recorded in `policy-register.md` (`POL-005`, `POL-011`); re-verify at build.

## 5. Asset production workflow

1. **Search/reuse first:** run the reuse audit; no shared runtime art library exists, so all assets are `NEW` project-owned (`reuse-register.csv`).
2. **Generate in batches using `asset-engine.md`:** Batch 1 UI, 2 Workshop/wings/chapter cards/Memory Fragments, 3 portraits, 4 Assembly Bench components/hoppers, 5 VFX/store, 6–8 audio. Keep a consistent seed per asset family.
3. **Human review before import:** check silhouette at 25% size, palette tokens, lighting direction, outline, frame count (sheets), 1-6 pips (components), copy-free UI, no existing IP/watermark/blur/robot gore/horror imagery. Reject and regenerate any failure; record rejection reason.
4. **Import settings:** apply per-row `import_settings`; never approve from generator output alone — inspect in the actual Unity camera/scene at target resolution.
5. **Animation:** character sheets follow `animation-audio.md` §2 (6 frames, 3×2, 512 px cells); procedural animations use generated sprites + code/tweens, no skeletal rigs.
6. **Audio:** generate per prompt, measure loudness/peak, loop-check, then import.
7. **Licence/provenance:** record every generated/commissioned asset, tool, font and provenance in `release-legal.md` §5.5; AI-assisted outputs follow `OQ-015`/deferred disclosure requirements.
8. **Replace placeholders before beta:** zero `TEMP-ASSET` in release; release audit fails on any placeholder.

## 6. Placeholder policy

- Prototype/vertical slice may use in-engine greybox placeholders with IDs `TEMP-ASSET-001..` (solid-colour sprites, text labels, simple shapes) to test loop, layout and timing before final art exists.
- A placeholder is never listed as final in `data/asset-register.csv` or `asset-engine.md`; the pack contains zero placeholders.
- Before beta, every `TEMP-ASSET` must be replaced by its mapped `AST-*`/`ANM-*` asset and re-reviewed against acceptance criteria.
- A placeholder in a release build is a **P1 defect**; `TC-ART-004` checks the build manifest for `TEMP-ASSET`.

## 7. Acceptance criteria

- [x] Art direction (pillars, adjectives, 6 mood references, shape/material/light/readability, avoid list) is defined (§1).
- [x] Every asset has full contract fields and an acceptance check in `data/asset-register.csv`.
- [x] 3D fields are correctly `N/A — 2D sprite`; 2D fields include pivot, slicing/atlas, import settings and sorting/depth.
- [x] 2.5D look rules in §2 are specified with exact values and applied in every visual prompt; every wing and the Workshop has 4 layers (far/mid/near/foreground) + restored overlay / station stages.
- [x] Naming, atlas, compression, resolution and import standards are specified (§4).
- [x] Every asset decision begins with reuse audit; no shared art library exists; all visual assets are project-owned `NEW`.
- [x] Every `TEMP-ASSET` has a replacement plan; zero in the final pack; release audit fails on any.
- [x] Visual reward colours reference `references/game-feel-and-reward.md` and `reward-map.md`; reward steps never rest in the base palette.
- [ ] Human art review of generated outputs and in-engine inspection — **pending asset production** (`OQ-006`, `OQ-015`; not claimed).

## Compliance note
This file satisfies `modules/art-and-asset-pipeline.md`: art direction, full 2.5D look system, asset contract, inventory/budgets, naming/compression/placeholder policy and workflow. Counts match `data/asset-register.csv`, `data/spec.json` and `asset-engine.md`. No generated image is claimed to exist or be approved; prompts are production-ready specifications pending human generation and review.
