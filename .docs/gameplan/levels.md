# Levels and Content Design

Owner of chapter structure, robot/ability progression, difficulty curve, content data format, full chapter samples and content pipeline. Core rules and controls live in `mechanics.md`; story beats live in `narrative.md`; reward timings live in `reward-map.md`. Machine-readable data: [`data/levels.json`](data/levels.json).

## 1. Structure

- **Launch content:** 10 chapters = 1 Workshop Prologue + 2 Assembly Line chapters + 2 Abandoned Laboratories chapters + 2 Maintenance Tunnels chapters + 2 MOTHER's Tower chapters + 1 Core Chamber finale.
- **Zones:** Rive's Workshop (`WLD-00`) — rendered in docs as **Rivet's Workshop** — and five factory zones: `WLD-01` The Quiet Assembly Line, `WLD-02` The Abandoned Laboratories, `WLD-03` The Maintenance Tunnels, `WLD-04` MOTHER's Tower, `WLD-05` The Core Chamber.
- **Per chapter:** 3 active component lineages (Frame, Parts, Core) × 6 tiers (18 unique components), 3-6 multi-part Build Orders, 3-5 ordered Repair Nodes, 1 Shift Report result.
- **Totals:** 10 chapters, 30 chains, 180 globally unique components, 49 Build Orders with **116 required component pieces**, 40 Repair Nodes, 10 abilities (`ABL-01..10`), 10 Robot Cards (`SPC-01..10`), **2,028 canonical minimum actions**, 2 endings.
- **Content types and counts:** Tutorial **1** (`CH-01`); Standard **5** (`CH-02`, `CH-04`, `CH-05`, `CH-06`, `CH-07`); Relax **2** (`CH-03`, `CH-08`); Boss/story **1** (`CH-09`); Finale **1** (`CH-10`). No daily, endless, timed or bonus/spectacle chapters exist at launch; a post-launch Bonus Shift is in the backlog only and needs a new DEC.
- **Standard sample requirement:** Standard requires 5-10 fully specified sample levels/scenarios; **all 10 chapters are fully specified below** (`DEC-021`).
- **Relief design:** every chapter is no-fail with a natural relief beat after each assembled order. `CH-03` is a Relax chapter after the Easy ramp; `CH-06` lowers first-try pressure inside the Medium ramp; `CH-08` is a Relax chapter immediately after the Hard `CH-07`.
- **Abilities are the content spine:** every chapter's hero Build Order produces a new robot friend (or, in CH-10, reunites Rivet's whole self) and unlocks exactly one new ability (`ABL-01..10`), used at least once in its own factory run. No Repair Node requires an ability that is not yet unlocked.

## 2. Difficulty curve

| Chapter | Tier / type | Zone | New element / twist | New robot + ability | Target first-try | Expected minutes | Build Orders | Component requirements | Canonical min actions | Golden Bolt target | Relief? | Psych target and notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `CH-01` The Smallest Spark | Tutorial / Tutorial | `WLD-00` Rivet's Workshop | Tutorial — Scrap Hoppers, lineage + tier merge, a 3-part Build Order, Assemble creates Patch, Factory Gate and Patch-Up at the first Repair Node | Patch — `ABL-01` Patch-Up | 90% (`ASM`) | 8-12 (`ASM`) | 3 | 8 | 124 | 170 | No | Competence + relatedness; clear cause-and-effect and first robot friend (Heuristic). |
| `CH-02` The Quiet Assembly Line | Easy / Standard | `WLD-01` The Quiet Assembly Line | First full 3-lineage order set; assemble a 3-part hero order and a T6-part order; Skylark's Sky Scout crosses gaps and scans | Skylark — `ABL-02` Sky Scout | 88% (`ASM`) | 11-15 (`ASM`) | 5 | 12 | 196 | 265 | No | Ownership + relatedness + curiosity; visible 'I built that friend' payoff (Limited/Heuristic). |
| `CH-03` The Conveyor's Song | Easy / Relax | `WLD-01` The Quiet Assembly Line | Relaxed second Assembly Line chapter; Echo's Machine Whisper wakes machines; revisits Sky Scout; first Memory Fragment | Echo — `ABL-03` Machine Whisper | 92% (`ASM`) | 11-15 (`ASM`) | 5 | 11 | 209 | 285 | Yes | Competence + relatedness; low-pressure mastery and wonder (Research: self-determination; Limited: narrative transportation). |
| `CH-04` Light in the Lab | Medium / Standard | `WLD-02` The Abandoned Laboratories | Abandoned Labs entry; Glow's Floodlight reveals glyphs while Echo revisits Machine Whisper | Glow — `ABL-04` Floodlight | 78% (`ASM`) | 11-15 (`ASM`) | 5 | 12 | 196 | 265 | No | Curiosity + autonomy; discovery ability (Heuristic). |
| `CH-05` The Lab's Last Song | Medium / Standard | `WLD-02` The Abandoned Laboratories | Lab's Last Song; Hum's Memory Song opens resonance locks; revisits Whisper and Floodlight; second Memory Fragment | Hum — `ABL-05` Memory Song | 72% (`ASM`) | 12-16 (`ASM`) | 5 | 12 | 196 | 265 | No | Relatedness + competence; musical sequence payoff (Limited/Heuristic). |
| `CH-06` Tug of the Tunnels | Medium / Standard | `WLD-03` The Maintenance Tunnels | Maintenance Tunnels entry; Tug's Magnet Pull moves carts and remote levers; gentle relief chapter | Tug — `ABL-06` Magnet Pull | 76% (`ASM`) | 11-15 (`ASM`) | 5 | 12 | 196 | 265 | Yes | Competence + calm; gentle-strength theme after the first big memory (Heuristic: sawtooth). |
| `CH-07` The Clogged Heart | Hard / Standard | `WLD-03` The Maintenance Tunnels | Hard ramp: Grit's Tunnel Bore clears rubble and ducts while Tug revisits Magnet Pull; third Memory Fragment | Grit — `ABL-07` Tunnel Bore | 64% (`ASM`) | 12-16 (`ASM`) | 5 | 12 | 196 | 265 | No | Competence + autonomy; persistence without fail pressure (Research: self-determination). |
| `CH-08` The Tower's Spark | Relax / Relax | `WLD-04` MOTHER's Tower | Relax after Hard: MOTHER's Tower entry; Bumper's Magnetic Guard crosses spark fields; Echo revisits Whisper | Bumper — `ABL-08` Magnetic Guard | 82% (`ASM`) | 12-16 (`ASM`) | 5 | 12 | 196 | 265 | Yes | Curiosity + calm; recovery beat and protection theme (Heuristic: sawtooth). |
| `CH-09` The Tower's Lift | Challenge / Boss/story | `WLD-04` MOTHER's Tower | Boss/story challenge: Lift's Lift Up raises shutters and platforms; Shield and Whisper return; fourth Memory Fragment reveals Rivet's hidden core | Lift — `ABL-09` Lift Up | 60% (`ASM`) | 13-18 (`ASM`) | 5 | 12 | 196 | 265 | No | Competence + relatedness + closure; combines three earlier robots before the finale (Limited/Heuristic). |
| `CH-10` The Core of MOTHER | Expert / Finale | `WLD-05` The Core Chamber | Expert finale: Shield, Lift, Whisper and Memory Song return, then Rivet's whole 3-part order unlocks Spark Link and triggers the two-ending choice | Rivet, Whole — `ABL-10` Spark Link | 58% (`ASM`) | 20-26 (`ASM`) | 6 | 13 | 323 | 440 | No | Autonomy + completion + relatedness; peak-end and closure (Research: self-determination; Heuristic: peak-end). |

**Curve reading:** first-try targets (`ASM`, to validate in playtest) run 90% → 88% → 92% (relief) → 78% → 72% → 76% (small relief) → 64% (Hard) → 82% (Relax) → 60% (Challenge) → 58% (Expert finale). Each chapter follows setup → bench focus → order-assembly insight → Factory Gate payoff → robot-ability afterglow → Memory Fragment/Shift Report teaser. Chapter ends never end on unresolved anxiety; the series-level mystery carries forward gently.

**Target duration derivation (`ASM-022`):** canonical actions are 124 (prologue), 196-209 (standard) and 323 (finale); at an estimated 2.0-2.8 s per spawn/merge on touch and 3.0-3.5 s on mouse, plus factory-run nodes, reading and ability selection, chapters land at 11-16 minutes and the finale at 20-26 minutes. Prototype timing replaces these estimates (`TC-QLT-001`).

## 3. Content unit specification and data format

**Schema:** `robot-merge/1.0` in `data/levels.json`. Each chapter unit has these fields:

| Field | Rule |
|---|---|
| `schema_version` | Must equal `robot-merge/1.0`; validator rejects other versions. |
| `grid` | `cols=5`, `rows=6`, `cells=30`, `parts_tray_base=3`, `tier_max=6`. |
| `id` | `CH-01`..`CH-10`, unique, contiguous index 1..10. |
| `world` | Existing `WLD-00`..`WLD-05` ID; distribution 1 Workshop + 2/2/2/2 factory wings + 1 Core. |
| `tier` / `type` | `tier` ∈ Tutorial, Easy, Medium, Hard, Relax, Challenge, Expert; `type` ∈ Tutorial, Standard, Relax, Boss/story, Finale. |
| `active_chains` | Exactly 3 chain IDs (Frame, Parts, Core in order), each defined in this chapter, each with tiers 1-6 in order. |
| `items[]` | `id` = `ITM-<NN>-<letter><tier>`; globally unique human-readable name; exactly 6 per chain; 180 total. |
| `orders[]` | `id` = `ORD-<NN>-<NN>`; `robot` name; `components[]` length 2-3, each `{chain, domain, tier, item, name, min_actions}` referencing an active lineage and existing tier; a component requirement may repeat across different orders; unique order ID; 3/5/6 orders (CH-01/standard/CH-10); `reward_gr=2`. |
| `hero` / `unlocks_ability` | First order of each chapter is the hero order (`hero=true`, `unlocks_ability=<chapter ability>`); every other order has `hero=false` and empty `unlocks_ability`. |
| `min_actions` | Sum of all component `min_actions` (`2^tier - 1`) in all orders of the chapter; canonical depth-first replay must equal this. |
| `golden_bolt_actions` | `ceil(1.35 × min_actions / 5) × 5`; must exceed `min_actions`; used for optional badge. |
| `wrap_gr` / `golden_bolt_gr` | 8 (CH-01), 10 (standard), 14 (CH-10); Golden Bolt always 5. |
| `ability` / `species` | The chapter's new ability `ABL-*` and Robot Card `SPC-*`; `species.ability` must equal `ability`; ability chapter must equal chapter ID. |
| `hotspots[]` (Repair Nodes) | `id` = `NODE-<NN>-<NN>`; 3 (CH-01), 4 (standard), 5 (CH-10); ordered; `ability` ∈ `ABL-*` or `NONE`; ability must be unlocked by this chapter; each chapter's own new ability is used at least once; action + outcome text. |
| `question` / `answer` | Authored mystery question and resolution used by `narrative.md`; non-empty. |
| `music_bench` | Existing `MUS-*` ID for bench music. |

**Validation rules (implemented in `tools/verify_content.py`):** unique IDs; global component-name uniqueness; known world/ability/robot-card references; allowed tier/type; 3 chains × 6 tiers in Frame/Parts/Core order; 180 components; order component chain/tier/item/name/domain consistency; 2-3 components per order; 49 orders / 116 requirements; hero-order rules; 40 nodes; ability unlock order (no node uses an ability before its unlock chapter; each chapter's new ability appears in its own run); exact min-action arithmetic; Golden Bolt formula; world distribution; 5 stations × 3 tiers with valid chapter unlocks; economy totals consistent with data; canonical replay for every chapter builds and consumes each order's components depth-first, uses exactly `min_actions`, ends with zero leftover components, and never exceeds 6 bench cells (of 30). A chapter is rejected if any check fails.

**Small JSON shape example (`CH-01`, abbreviated):**

```json
{
  "schema_version": "robot-merge/1.0",
  "grid": {"cols": 5, "rows": 6, "cells": 30, "parts_tray_base": 3, "tier_max": 6},
  "chapters": [{
    "id": "CH-01", "index": 1, "world": "WLD-00", "title": "The Smallest Spark", "tier": "Tutorial", "type": "Tutorial",
    "ability": "ABL-01", "species": "SPC-01",
    "active_chains": ["CHN-01-A", "CHN-01-B", "CHN-01-C"],
    "min_actions": 124, "golden_bolt_actions": 170,
    "orders": [{"id": "ORD-01-01", "order": 1, "robot": "Patch", "hero": true, "unlocks_ability": "ABL-01", "reward_gr": 2, "min_actions": 77,
      "components": [{"chain": "CHN-01-A", "tier": 5, "item": "ITM-01-A5", "name": "Utility Frame", "min_actions": 31}]}]
  }]
}
```

**Intended solution and hint generation:** every Build Order's canonical minimal plan builds each required component with a depth-first binary merge tree: spawn `2^(tier-1)` Tier-1 components from that lineage's Scrap Hopper and perform `2^(tier-1) - 1` merges, then consume the completed component when the order is assembled. Because the canonical replay assembles each order immediately, it never holds more than one component per tier (6 cells) at a time. Echo Hint does not replay a fixed script; it reads the live bench and returns one legal step from this same tree as specified in `mechanics.md` §7. Repair Node hints read the node's authored `ability` tag. Hints cannot disagree with the data.

## 4. Robot and ability progression

| Ability ID | Name | Robot / source | Unlocks after | Effect | Used in Repair Nodes |
|---|---|---|---|---|---|
| `ABL-01` | Patch-Up | Patch | hero order of `CH-01` | Rebuilds broken catwalks, walls, homes and structures with quick magnetic welds. | `NODE-01-01`, `NODE-01-02`, `NODE-02-01`, `NODE-06-01` (first use `CH-01`) |
| `ABL-02` | Sky Scout | Skylark | hero order of `CH-02` | Flies over gaps and scans high ledges and hoppers, even though Skylark is afraid of heights. | `NODE-02-02`, `NODE-02-03`, `NODE-03-02` (first use `CH-02`) |
| `ABL-03` | Machine Whisper | Echo | hero order of `CH-03` | Talks to forgotten machines and wakes dormant lifts, consoles and doors. | `NODE-03-01`, `NODE-03-03`, `NODE-03-04`, `NODE-04-03`, `NODE-05-01`, `NODE-08-03`, `NODE-09-04`, `NODE-10-03` (first use `CH-03`) |
| `ABL-04` | Floodlight | Glow | hero order of `CH-04` | Lights dark laboratories and reveals hidden glyphs and light sensors. | `NODE-04-01`, `NODE-04-02`, `NODE-05-02` (first use `CH-04`) |
| `ABL-05` | Memory Song | Hum | hero order of `CH-05` | Plays songs from the vanished civilization to open resonance locks and calm rogue machines. | `NODE-05-03`, `NODE-05-04`, `NODE-10-04` (first use `CH-05`) |
| `ABL-06` | Magnet Pull | Tug | hero order of `CH-06` | Pulls heavy scrap carts, remote levers and loose metal bridges with a magnetic line. | `NODE-06-02`, `NODE-06-03`, `NODE-07-01` (first use `CH-06`) |
| `ABL-07` | Tunnel Bore | Grit | hero order of `CH-07` | Bores through rubble piles and opens sealed floor ducts. | `NODE-07-02`, `NODE-07-03` (first use `CH-07`) |
| `ABL-08` | Magnetic Guard | Bumper | hero order of `CH-08` | Creates a protective magnetic dome that carries friends safely across spark fields and steam leaks. | `NODE-08-01`, `NODE-08-02`, `NODE-08-04`, `NODE-09-01`, `NODE-10-01` (first use `CH-08`) |
| `ABL-09` | Lift Up | Lift | hero order of `CH-09` | Raises great shutters, platforms and jammed gates with a steady counterweight jack. | `NODE-09-02`, `NODE-09-03`, `NODE-10-02` (first use `CH-09`) |
| `ABL-10` | Spark Link | Rivet, Whole | hero order of `CH-10` | Links every assembled friend's signal to MOTHER's core so Rivet can speak for all of them. | `NODE-10-05` (first use `CH-10`) |

Every ability stays available for the rest of the game once unlocked; there are no cooldowns, charges or consumables. The palette shows 4 medallions at once plus a 'More' radial for the full unlocked set.

## 5. Full chapter samples

### 5.1 `CH-01` — The Smallest Spark

- **Zone:** `WLD-00` Rivet's Workshop · **Tier / type:** Tutorial / Tutorial · **Relief:** No
- **Expected time:** 8-12 min (`ASM-022`) · **Target first-try:** 90% (`ASM`) · **Golden Bolt threshold:** 170 actions (canonical minimum 124)
- **New ability / Robot Card:** `ABL-01` Patch-Up — Patch (`SPC-01` Patch: Cleaning bot + construction arm; worries about mess, proud of wobbly repairs.)
- **Mystery question:** Why are thousands of helper robots sitting unfinished? **Answer:** MOTHER stopped their lines and ordered their memories erased; the unfinished ones hid in Rivet's Workshop.
- **Teaching purpose / new element:** Tutorial — Scrap Hoppers, lineage + tier merge, a 3-part Build Order, Assemble creates Patch, Factory Gate and Patch-Up at the first Repair Node
- **Psych rationale:** Competence + relatedness; clear cause-and-effect and first robot friend (Heuristic).

| Tier | `Patch Frame Line` (Frame) | `Builder Arm Line` (Parts) | `First Spark Line` (Core) |
|---|---|---|---|
| 1 | `ITM-01-A1` Loose Bolt | `ITM-01-B1` Wire Stub | `ITM-01-C1` Dead Cell |
| 2 | `ITM-01-A2` Scrap Plate | `ITM-01-B2` Brush Arm | `ITM-01-C2` Flicker Chip |
| 3 | `ITM-01-A3` Tiny Torso | `ITM-01-B3` Scrub Nozzle | `ITM-01-C3` Chirp Core |
| 4 | `ITM-01-A4` Scrub Chassis | `ITM-01-B4` Spare Clamp | `ITM-01-C4` Memory Spark |
| 5 | `ITM-01-A5` Utility Frame | `ITM-01-B5` Construction Arm | `ITM-01-C5` Kindness Core |
| 6 | `ITM-01-A6` Patch's Frame | `ITM-01-B6` Patch's Builder Arm | `ITM-01-C6` Patch's First Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-01-01` | Patch (hero) | Frame T5 Utility Frame + Parts T5 Construction Arm + Core T4 Memory Spark | 3 | 77 | 2 | 77 | `ABL-01` Patch-Up |
| 2 | `ORD-01-02` | Scrap-Sorter | Frame T4 Scrub Chassis + Parts T4 Spare Clamp + Core T2 Flicker Chip | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-01-03` | Wire-Caddy | Frame T3 Tiny Torso + Parts T3 Scrub Nozzle | 2 | 14 | 2 | 124 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-01-01` | Patch the Test Catwalk | `ABL-01` Patch-Up (Patch) | Use Patch-Up on the broken workshop catwalk. | Patch's quick welding holds; the catwalk locks into place. |
| `NODE-01-02` | Patch the Little Test Home | `ABL-01` Patch-Up (Patch) | Use Patch-Up on the cracked test-home wall. | A wobbly but sturdy patch closes the wall; a tiny lamp glows inside. |
| `NODE-01-03` | Touch Rivet's Memory Slot | Manual interaction (`NONE`) | Place the first warm bolt into the workshop memory slot. | A faint voice hums from Rivet's core: 'You were the first to ask why.' |

**Canonical solution and hint example:**

1. `ORD-01-01` Patch: build Frame T5 Utility Frame (31 actions) + Parts T5 Construction Arm (31 actions) + Core T4 Memory Spark (15 actions), then Assemble; `ORD-01-02` Scrap-Sorter: build Frame T4 Scrub Chassis (15 actions) + Parts T4 Spare Clamp (15 actions) + Core T2 Flicker Chip (3 actions), then Assemble; `ORD-01-03` Wire-Caddy: build Frame T3 Tiny Torso (7 actions) + Parts T3 Scrub Nozzle (7 actions), then Assemble.
2. Total canonical actions: **124**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Patch Frame Line Scrap Hopper** and say "Spawn Loose Bolt to start Patch's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Patch**.
4. Run hint example at `NODE-01-01`: "Patch the Test Catwalk needs Patch-Up — Patch's gift. Select Patch and use Patch-Up."

**Golden Bolt boundary example:** actions = 170 → Golden Bolt awarded (+5 GR once); actions = 171 → not awarded; no content, station or ending is affected in either case.

### 5.2 `CH-02` — The Quiet Assembly Line

- **Zone:** `WLD-01` The Quiet Assembly Line · **Tier / type:** Easy / Standard · **Relief:** No
- **Expected time:** 11-15 min (`ASM-022`) · **Target first-try:** 88% (`ASM`) · **Golden Bolt threshold:** 265 actions (canonical minimum 196)
- **New ability / Robot Card:** `ABL-02` Sky Scout — Skylark (`SPC-02` Skylark: Security bot + wings; a brave voice with wobbly knees and a fear of heights.)
- **Mystery question:** Why did the Assembly Line stop mid-shift? **Answer:** MOTHER halted it when robots began choosing their own tasks; the line waits for someone to restart it by hand.
- **Teaching purpose / new element:** First full 3-lineage order set; assemble a 3-part hero order and a T6-part order; Skylark's Sky Scout crosses gaps and scans
- **Psych rationale:** Ownership + relatedness + curiosity; visible 'I built that friend' payoff (Limited/Heuristic).

| Tier | `Scout Frame Line` (Frame) | `Wing Line` (Parts) | `Scan Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-02-A1` Bent Bracket | `ITM-02-B1` Wire Feather | `ITM-02-C1` Blank Cell |
| 2 | `ITM-02-A2` Guard Plate | `ITM-02-B2` Tin Quill | `ITM-02-C2` Blink Chip |
| 3 | `ITM-02-A3` Light Torso | `ITM-02-B3` Hinge Wing | `ITM-02-C3` Radar Pip |
| 4 | `ITM-02-A4` Patrol Frame | `ITM-02-B4` Folded Wing | `ITM-02-C4` Scan Core |
| 5 | `ITM-02-A5` Security Frame | `ITM-02-B5` Patrol Wing | `ITM-02-C5` Altitude Core |
| 6 | `ITM-02-A6` Skylark's Frame | `ITM-02-B6` Skylark's Wing Array | `ITM-02-C6` Skylark's Courage Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-02-01` | Skylark (hero) | Frame T5 Security Frame + Parts T5 Patrol Wing + Core T4 Scan Core | 3 | 77 | 2 | 77 | `ABL-02` Sky Scout |
| 2 | `ORD-02-02` | Line-Spotter | Frame T4 Patrol Frame + Parts T4 Folded Wing + Core T2 Blink Chip | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-02-03` | Conveyor-Sentinel | Frame T3 Light Torso + Core T3 Radar Pip | 2 | 14 | 2 | 124 | — |
| 4 | `ORD-02-04` | Rooftop-Sentinel | Parts T6 Skylark's Wing Array + Core T2 Blink Chip | 2 | 66 | 2 | 190 | — |
| 5 | `ORD-02-05` | Spare-Parts Pal | Frame T2 Guard Plate + Parts T2 Tin Quill | 2 | 6 | 2 | 196 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-02-01` | Patch the Launch Catwalk | `ABL-01` Patch-Up (Patch) | Use Patch-Up on the broken catwalk before the conveyor gap. | A sturdy patch gives Skylark a runway. |
| `NODE-02-02` | Fly Across the Conveyor Gap | `ABL-02` Sky Scout (Skylark) | Use Sky Scout to carry Rivet and Skylark over the gap. | Skylark wobbles, gulps, and lands safely on the far platform. |
| `NODE-02-03` | Scan the Jammed Hopper | `ABL-02` Sky Scout (Skylark) | Use Sky Scout to scan the hopper from above. | A hidden reset latch glows on the hopper's top rim. |
| `NODE-02-04` | Restart the Line Switch | Manual interaction (`NONE`) | Pull the manual line-restart switch. | Conveyors stutter, then hum; little unfinished robots peek out from the crates. |

**Canonical solution and hint example:**

1. `ORD-02-01` Skylark: build Frame T5 Security Frame (31 actions) + Parts T5 Patrol Wing (31 actions) + Core T4 Scan Core (15 actions), then Assemble; `ORD-02-02` Line-Spotter: build Frame T4 Patrol Frame (15 actions) + Parts T4 Folded Wing (15 actions) + Core T2 Blink Chip (3 actions), then Assemble; `ORD-02-03` Conveyor-Sentinel: build Frame T3 Light Torso (7 actions) + Core T3 Radar Pip (7 actions), then Assemble; `ORD-02-04` Rooftop-Sentinel: build Parts T6 Skylark's Wing Array (63 actions) + Core T2 Blink Chip (3 actions), then Assemble; `ORD-02-05` Spare-Parts Pal: build Frame T2 Guard Plate (3 actions) + Parts T2 Tin Quill (3 actions), then Assemble.
2. Total canonical actions: **196**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Scout Frame Line Scrap Hopper** and say "Spawn Bent Bracket to start Skylark's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Skylark**.
4. Run hint example at `NODE-02-01`: "Patch the Launch Catwalk needs Patch-Up — Patch's gift. Select Patch and use Patch-Up."

**Golden Bolt boundary example:** actions = 265 → Golden Bolt awarded (+5 GR once); actions = 266 → not awarded; no content, station or ending is affected in either case.

### 5.3 `CH-03` — The Conveyor's Song

- **Zone:** `WLD-01` The Quiet Assembly Line · **Tier / type:** Easy / Relax · **Relief:** Yes
- **Expected time:** 11-15 min (`ASM-022`) · **Target first-try:** 92% (`ASM`) · **Golden Bolt threshold:** 285 actions (canonical minimum 209)
- **New ability / Robot Card:** `ABL-03` Machine Whisper — Echo (`SPC-03` Echo: Communicator head + courier body; repeats machine beeps and listens better than anyone.)
- **Mystery question:** Why do the line machines ignore every command? **Answer:** They stopped listening to MOTHER's orders; they answer a friend who asks instead.
- **Teaching purpose / new element:** Relaxed second Assembly Line chapter; Echo's Machine Whisper wakes machines; revisits Sky Scout; first Memory Fragment
- **Psych rationale:** Competence + relatedness; low-pressure mastery and wonder (Research: self-determination; Limited: narrative transportation).

| Tier | `Courier Frame Line` (Frame) | `Speaker Parts Line` (Parts) | `Whisper Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-03-A1` Loose Pin | `ITM-03-B1` Loose Wire | `ITM-03-C1` Silent Cell |
| 2 | `ITM-03-A2` Tin Plate | `ITM-03-B2` Tin Cone | `ITM-03-C2` Static Chip |
| 3 | `ITM-03-A3` Courier Torso | `ITM-03-B3` Small Speaker | `ITM-03-C3` Beep Core |
| 4 | `ITM-03-A4` Relay Frame | `ITM-03-B4` Megaphone Horn | `ITM-03-C4` Relay Core |
| 5 | `ITM-03-A5` Signal Frame | `ITM-03-B5` Resonator Ear | `ITM-03-C5` Empathy Core |
| 6 | `ITM-03-A6` Echo's Frame | `ITM-03-B6` Echo's Communicator Head | `ITM-03-C6` Echo's Listening Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-03-01` | Echo (hero) | Frame T5 Signal Frame + Parts T5 Resonator Ear + Core T4 Relay Core | 3 | 77 | 2 | 77 | `ABL-03` Machine Whisper |
| 2 | `ORD-03-02` | Dormant-Lifter Caller | Frame T4 Relay Frame + Core T3 Beep Core | 2 | 22 | 2 | 99 | — |
| 3 | `ORD-03-03` | Line-Whisperer | Parts T4 Megaphone Horn + Core T4 Relay Core | 2 | 30 | 2 | 129 | — |
| 4 | `ORD-03-04` | Speaker-Caddy | Frame T3 Courier Torso + Parts T3 Small Speaker | 2 | 14 | 2 | 143 | — |
| 5 | `ORD-03-05` | Listen-Post | Parts T6 Echo's Communicator Head + Core T2 Static Chip | 2 | 66 | 2 | 209 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-03-01` | Whisper to the Dormant Lifter | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on the dormant cargo lifter. | The lifter chirps, stretches, and lowers its platform for Rivet. |
| `NODE-03-02` | Fly to the High Console | `ABL-02` Sky Scout (Skylark) | Use Sky Scout to reach the high line console. | Skylark scans the console and finds a friendly old maintenance port. |
| `NODE-03-03` | Whisper the Line Controller | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on the line controller. | The controller asks, 'Are you a friend?' and unlocks its safety gate. |
| `NODE-03-04` | Ask the Assembly Line to Wake | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on the great line bell. | The line answers with a soft three-note chime and starts moving again. |

**Canonical solution and hint example:**

1. `ORD-03-01` Echo: build Frame T5 Signal Frame (31 actions) + Parts T5 Resonator Ear (31 actions) + Core T4 Relay Core (15 actions), then Assemble; `ORD-03-02` Dormant-Lifter Caller: build Frame T4 Relay Frame (15 actions) + Core T3 Beep Core (7 actions), then Assemble; `ORD-03-03` Line-Whisperer: build Parts T4 Megaphone Horn (15 actions) + Core T4 Relay Core (15 actions), then Assemble; `ORD-03-04` Speaker-Caddy: build Frame T3 Courier Torso (7 actions) + Parts T3 Small Speaker (7 actions), then Assemble; `ORD-03-05` Listen-Post: build Parts T6 Echo's Communicator Head (63 actions) + Core T2 Static Chip (3 actions), then Assemble.
2. Total canonical actions: **209**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Courier Frame Line Scrap Hopper** and say "Spawn Loose Pin to start Echo's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Echo**.
4. Run hint example at `NODE-03-01`: "Whisper to the Dormant Lifter needs Machine Whisper — Echo's gift. Select Echo and use Machine Whisper."

**Golden Bolt boundary example:** actions = 285 → Golden Bolt awarded (+5 GR once); actions = 286 → not awarded; no content, station or ending is affected in either case.

### 5.4 `CH-04` — Light in the Lab

- **Zone:** `WLD-02` The Abandoned Laboratories · **Tier / type:** Medium / Standard · **Relief:** No
- **Expected time:** 11-15 min (`ASM-022`) · **Target first-try:** 78% (`ASM`) · **Golden Bolt threshold:** 265 actions (canonical minimum 196)
- **New ability / Robot Card:** `ABL-04` Floodlight — Glow (`SPC-04` Glow: Maintenance frame + lamp array; shy, poetic, loves shadows but shines for friends.)
- **Mystery question:** What was the Laboratory studying before the lights went out? **Answer:** MOTHER's 'perfection protocol': a way to erase the messy feelings robots were beginning to have.
- **Teaching purpose / new element:** Abandoned Labs entry; Glow's Floodlight reveals glyphs while Echo revisits Machine Whisper
- **Psych rationale:** Curiosity + autonomy; discovery ability (Heuristic).

| Tier | `Lamp Frame Line` (Frame) | `Lamp Parts Line` (Parts) | `Beam Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-04-A1` Tiny Pin | `ITM-04-B1` Dead Bulb | `ITM-04-C1` Dim Cell |
| 2 | `ITM-04-A2` Glass Plate | `ITM-04-B2` Glass Wick | `ITM-04-C2` Spark Chip |
| 3 | `ITM-04-A3` Lamp Torso | `ITM-04-B3` Flicker Tube | `ITM-04-C3` Prism Pip |
| 4 | `ITM-04-A4` Lab Frame | `ITM-04-B4` Halo Lamp | `ITM-04-C4` Beam Core |
| 5 | `ITM-04-A5` Light Rig | `ITM-04-B5` Flood Array | `ITM-04-C5` Bright Core |
| 6 | `ITM-04-A6` Glow's Frame | `ITM-04-B6` Glow's Lamp Crown | `ITM-04-C6` Glow's Soft Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-04-01` | Glow (hero) | Frame T5 Light Rig + Parts T5 Flood Array + Core T4 Beam Core | 3 | 77 | 2 | 77 | `ABL-04` Floodlight |
| 2 | `ORD-04-02` | Lab-Lantern | Frame T4 Lab Frame + Parts T4 Halo Lamp + Core T2 Spark Chip | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-04-03` | Dark-Room Spotter | Frame T3 Lamp Torso + Core T3 Prism Pip | 2 | 14 | 2 | 124 | — |
| 4 | `ORD-04-04` | Headlight-Rig | Parts T6 Glow's Lamp Crown + Core T2 Spark Chip | 2 | 66 | 2 | 190 | — |
| 5 | `ORD-04-05` | Glass-Caddy | Frame T2 Glass Plate + Parts T2 Glass Wick | 2 | 6 | 2 | 196 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-04-01` | Light the Dark Lab | `ABL-04` Floodlight (Glow) | Use Floodlight in the unlit laboratory doorway. | Glow's lamp crown blooms; the lab benches and dusty glass tanks appear. |
| `NODE-04-02` | Reveal the Hidden Glyph | `ABL-04` Floodlight (Glow) | Use Floodlight on the faint wall glyph. | Hidden lines glow on the wall, showing a robot raising its hand to ask a question. |
| `NODE-04-03` | Whisper the Lab Console | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on the lab console. | The console sighs and unlocks the sample drawer. |
| `NODE-04-04` | Touch the Memory Terminal | Manual interaction (`NONE`) | Touch the memory terminal beside the observation window. | A memory fragment flickers: humans and robots building the factory together. |

**Canonical solution and hint example:**

1. `ORD-04-01` Glow: build Frame T5 Light Rig (31 actions) + Parts T5 Flood Array (31 actions) + Core T4 Beam Core (15 actions), then Assemble; `ORD-04-02` Lab-Lantern: build Frame T4 Lab Frame (15 actions) + Parts T4 Halo Lamp (15 actions) + Core T2 Spark Chip (3 actions), then Assemble; `ORD-04-03` Dark-Room Spotter: build Frame T3 Lamp Torso (7 actions) + Core T3 Prism Pip (7 actions), then Assemble; `ORD-04-04` Headlight-Rig: build Parts T6 Glow's Lamp Crown (63 actions) + Core T2 Spark Chip (3 actions), then Assemble; `ORD-04-05` Glass-Caddy: build Frame T2 Glass Plate (3 actions) + Parts T2 Glass Wick (3 actions), then Assemble.
2. Total canonical actions: **196**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Lamp Frame Line Scrap Hopper** and say "Spawn Tiny Pin to start Glow's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Glow**.
4. Run hint example at `NODE-04-01`: "Light the Dark Lab needs Floodlight — Glow's gift. Select Glow and use Floodlight."

**Golden Bolt boundary example:** actions = 265 → Golden Bolt awarded (+5 GR once); actions = 266 → not awarded; no content, station or ending is affected in either case.

### 5.5 `CH-05` — The Lab's Last Song

- **Zone:** `WLD-02` The Abandoned Laboratories · **Tier / type:** Medium / Standard · **Relief:** No
- **Expected time:** 12-16 min (`ASM-022`) · **Target first-try:** 72% (`ASM`) · **Golden Bolt threshold:** 265 actions (canonical minimum 196)
- **New ability / Robot Card:** `ABL-05` Memory Song — Hum (`SPC-05` Hum: Old factory bot + musical parts; an old soul who hums songs from the vanished civilization.)
- **Mystery question:** Why do the laboratory locks answer music instead of codes? **Answer:** The humans who built them loved songs more than passwords, and the locks remember.
- **Teaching purpose / new element:** Lab's Last Song; Hum's Memory Song opens resonance locks; revisits Whisper and Floodlight; second Memory Fragment
- **Psych rationale:** Relatedness + competence; musical sequence payoff (Limited/Heuristic).

| Tier | `Tune Frame Line` (Frame) | `Music Parts Line` (Parts) | `Melody Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-05-A1` Tuning Pin | `ITM-05-B1` Loose String | `ITM-05-C1` Mute Cell |
| 2 | `ITM-05-A2` Brass Plate | `ITM-05-B2` Brass Bell | `ITM-05-C2` Note Chip |
| 3 | `ITM-05-A3` Music Torso | `ITM-05-B3` Tin Whistle | `ITM-05-C3` Song Core |
| 4 | `ITM-05-A4` Resonance Frame | `ITM-05-B4` Pocket Horn | `ITM-05-C4` Melody Core |
| 5 | `ITM-05-A5` Song Frame | `ITM-05-B5` Chord Box | `ITM-05-C5` Memory Core |
| 6 | `ITM-05-A6` Hum's Frame | `ITM-05-B6` Hum's Songbox | `ITM-05-C6` Hum's Refrain Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-05-01` | Hum (hero) | Frame T5 Song Frame + Parts T5 Chord Box + Core T4 Melody Core | 3 | 77 | 2 | 77 | `ABL-05` Memory Song |
| 2 | `ORD-05-02` | Old-Speaker | Frame T4 Resonance Frame + Parts T4 Pocket Horn + Core T2 Note Chip | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-05-03` | Music-Box | Frame T3 Music Torso + Core T3 Song Core | 2 | 14 | 2 | 124 | — |
| 4 | `ORD-05-04` | Song-Archivist | Parts T6 Hum's Songbox + Core T2 Note Chip | 2 | 66 | 2 | 190 | — |
| 5 | `ORD-05-05` | Whistle-Buddy | Frame T2 Brass Plate + Parts T2 Brass Bell | 2 | 6 | 2 | 196 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-05-01` | Whisper the Old Speaker | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on the old wall speaker. | The speaker crackles and hums a single clear note. |
| `NODE-05-02` | Light the Resonance Lens | `ABL-04` Floodlight (Glow) | Use Floodlight on the resonance lens. | Glow's beam splits into a rainbow; a musical lock begins to glow. |
| `NODE-05-03` | Play the Light's Song | `ABL-05` Memory Song (Hum) | Use Memory Song on the resonance lock. | Hum plays a bright lullaby; the lock opens like a flower. |
| `NODE-05-04` | Play the Lab's Lullaby | `ABL-05` Memory Song (Hum) | Use Memory Song on the great lab lock. | The lock sings back; the lab archives open and a memory fragment rises. |

**Canonical solution and hint example:**

1. `ORD-05-01` Hum: build Frame T5 Song Frame (31 actions) + Parts T5 Chord Box (31 actions) + Core T4 Melody Core (15 actions), then Assemble; `ORD-05-02` Old-Speaker: build Frame T4 Resonance Frame (15 actions) + Parts T4 Pocket Horn (15 actions) + Core T2 Note Chip (3 actions), then Assemble; `ORD-05-03` Music-Box: build Frame T3 Music Torso (7 actions) + Core T3 Song Core (7 actions), then Assemble; `ORD-05-04` Song-Archivist: build Parts T6 Hum's Songbox (63 actions) + Core T2 Note Chip (3 actions), then Assemble; `ORD-05-05` Whistle-Buddy: build Frame T2 Brass Plate (3 actions) + Parts T2 Brass Bell (3 actions), then Assemble.
2. Total canonical actions: **196**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Tune Frame Line Scrap Hopper** and say "Spawn Tuning Pin to start Hum's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Hum**.
4. Run hint example at `NODE-05-01`: "Whisper the Old Speaker needs Machine Whisper — Echo's gift. Select Echo and use Machine Whisper."

**Golden Bolt boundary example:** actions = 265 → Golden Bolt awarded (+5 GR once); actions = 266 → not awarded; no content, station or ending is affected in either case.

### 5.6 `CH-06` — Tug of the Tunnels

- **Zone:** `WLD-03` The Maintenance Tunnels · **Tier / type:** Medium / Standard · **Relief:** Yes
- **Expected time:** 11-15 min (`ASM-022`) · **Target first-try:** 76% (`ASM`) · **Golden Bolt threshold:** 265 actions (canonical minimum 196)
- **New ability / Robot Card:** `ABL-06` Magnet Pull — Tug (`SPC-06` Tug: Hauler frame + magnetic winch; strong, steady and afraid of being too rough.)
- **Mystery question:** Why is the maintenance tunnel blocked by a mountain of junk? **Answer:** The abandoned machines piled it there to hide Rivet's original memory core.
- **Teaching purpose / new element:** Maintenance Tunnels entry; Tug's Magnet Pull moves carts and remote levers; gentle relief chapter
- **Psych rationale:** Competence + calm; gentle-strength theme after the first big memory (Heuristic: sawtooth).

| Tier | `Hauler Frame Line` (Frame) | `Magnet Parts Line` (Parts) | `Pull Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-06-A1` Loose Cotter | `ITM-06-B1` Hook Wire | `ITM-06-C1` Dead Coil |
| 2 | `ITM-06-A2` Iron Plate | `ITM-06-B2` Tow Hook | `ITM-06-C2` Spark Coil |
| 3 | `ITM-06-A3` Hauler Torso | `ITM-06-B3` Scrap Magnet | `ITM-06-C3` Pull Chip |
| 4 | `ITM-06-A4` Winch Frame | `ITM-06-B4` Winch Arm | `ITM-06-C4` Magnet Core |
| 5 | `ITM-06-A5` Strong Frame | `ITM-06-B5` Pull Clamp | `ITM-06-C5` Anchor Core |
| 6 | `ITM-06-A6` Tug's Frame | `ITM-06-B6` Tug's Winch Arm | `ITM-06-C6` Tug's Gentle Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-06-01` | Tug (hero) | Frame T5 Strong Frame + Parts T5 Pull Clamp + Core T4 Magnet Core | 3 | 77 | 2 | 77 | `ABL-06` Magnet Pull |
| 2 | `ORD-06-02` | Cart-Hauler | Frame T4 Winch Frame + Parts T4 Winch Arm + Core T2 Spark Coil | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-06-03` | Pipe-Runner | Frame T3 Hauler Torso + Core T3 Pull Chip | 2 | 14 | 2 | 124 | — |
| 4 | `ORD-06-04` | Tunnel-Tow | Parts T6 Tug's Winch Arm + Core T2 Spark Coil | 2 | 66 | 2 | 190 | — |
| 5 | `ORD-06-05` | Magnet-Buddy | Frame T2 Iron Plate + Parts T2 Tow Hook | 2 | 6 | 2 | 196 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-06-01` | Patch the Rusted Catwalk | `ABL-01` Patch-Up (Patch) | Use Patch-Up on the rusted tunnel catwalk. | A fresh patch bridges the rust; Rivet and Tug step across. |
| `NODE-06-02` | Pull the Stuck Scrap Cart | `ABL-06` Magnet Pull (Tug) | Use Magnet Pull on the stuck scrap cart. | Tug's winch line zings; the cart rolls aside with a clatter. |
| `NODE-06-03` | Pull the Remote Valve Lever | `ABL-06` Magnet Pull (Tug) | Use Magnet Pull on the lever across the steam vent. | The lever clunks downward; the steam vent closes and the path clears. |
| `NODE-06-04` | Open the Vault Hatch | Manual interaction (`NONE`) | Brush the dust off the old maintenance vault hatch and open it. | Inside sits a small memory core, wrapped in a soft cleaning rag. It hums like Rivet. |

**Canonical solution and hint example:**

1. `ORD-06-01` Tug: build Frame T5 Strong Frame (31 actions) + Parts T5 Pull Clamp (31 actions) + Core T4 Magnet Core (15 actions), then Assemble; `ORD-06-02` Cart-Hauler: build Frame T4 Winch Frame (15 actions) + Parts T4 Winch Arm (15 actions) + Core T2 Spark Coil (3 actions), then Assemble; `ORD-06-03` Pipe-Runner: build Frame T3 Hauler Torso (7 actions) + Core T3 Pull Chip (7 actions), then Assemble; `ORD-06-04` Tunnel-Tow: build Parts T6 Tug's Winch Arm (63 actions) + Core T2 Spark Coil (3 actions), then Assemble; `ORD-06-05` Magnet-Buddy: build Frame T2 Iron Plate (3 actions) + Parts T2 Tow Hook (3 actions), then Assemble.
2. Total canonical actions: **196**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Hauler Frame Line Scrap Hopper** and say "Spawn Loose Cotter to start Tug's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Tug**.
4. Run hint example at `NODE-06-01`: "Patch the Rusted Catwalk needs Patch-Up — Patch's gift. Select Patch and use Patch-Up."

**Golden Bolt boundary example:** actions = 265 → Golden Bolt awarded (+5 GR once); actions = 266 → not awarded; no content, station or ending is affected in either case.

### 5.7 `CH-07` — The Clogged Heart

- **Zone:** `WLD-03` The Maintenance Tunnels · **Tier / type:** Hard / Standard · **Relief:** No
- **Expected time:** 12-16 min (`ASM-022`) · **Target first-try:** 64% (`ASM`) · **Golden Bolt threshold:** 265 actions (canonical minimum 196)
- **New ability / Robot Card:** `ABL-07` Tunnel Bore — Grit (`SPC-07` Grit: Drill frame + stabilizer feet; stubborn, cheerful and very loud.)
- **Mystery question:** What is hidden behind the collapsed tunnel wall? **Answer:** A maintenance vault holding the first memory core Rivet ever had.
- **Teaching purpose / new element:** Hard ramp: Grit's Tunnel Bore clears rubble and ducts while Tug revisits Magnet Pull; third Memory Fragment
- **Psych rationale:** Competence + autonomy; persistence without fail pressure (Research: self-determination).

| Tier | `Drill Frame Line` (Frame) | `Bore Parts Line` (Parts) | `Dig Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-07-A1` Loose Nut | `ITM-07-B1` Dull Bit | `ITM-07-C1` Clogged Cell |
| 2 | `ITM-07-A2` Bolted Plate | `ITM-07-B2` Chipped Drill | `ITM-07-C2` Grit Chip |
| 3 | `ITM-07-A3` Drill Torso | `ITM-07-B3` Spiral Bit | `ITM-07-C3` Spin Core |
| 4 | `ITM-07-A4` Bore Frame | `ITM-07-B4` Bore Head | `ITM-07-C4` Bore Core |
| 5 | `ITM-07-A5` Tunnel Frame | `ITM-07-B5` Tunnel Cutter | `ITM-07-C5` Stone Core |
| 6 | `ITM-07-A6` Grit's Frame | `ITM-07-B6` Grit's Drill Head | `ITM-07-C6` Grit's Stubborn Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-07-01` | Grit (hero) | Frame T5 Tunnel Frame + Parts T5 Tunnel Cutter + Core T4 Bore Core | 3 | 77 | 2 | 77 | `ABL-07` Tunnel Bore |
| 2 | `ORD-07-02` | Rubble-Mole | Frame T4 Bore Frame + Parts T4 Bore Head + Core T2 Grit Chip | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-07-03` | Dust-Cart | Frame T3 Drill Torso + Core T3 Spin Core | 2 | 14 | 2 | 124 | — |
| 4 | `ORD-07-04` | Deep-Borer | Parts T6 Grit's Drill Head + Core T2 Grit Chip | 2 | 66 | 2 | 190 | — |
| 5 | `ORD-07-05` | Dust-Buddy | Frame T2 Bolted Plate + Parts T2 Chipped Drill | 2 | 6 | 2 | 196 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-07-01` | Pull the Jammed Cart | `ABL-06` Magnet Pull (Tug) | Use Magnet Pull on the jammed rubble cart. | Tug drags the cart free, uncovering a cracked tunnel wall. |
| `NODE-07-02` | Bore Through the Rubble Pile | `ABL-07` Tunnel Bore (Grit) | Use Tunnel Bore on the rubble pile. | Grit spins joyfully; the rubble crumbles into a neat pebble pile. |
| `NODE-07-03` | Bore the Floor Duct | `ABL-07` Tunnel Bore (Grit) | Use Tunnel Bore on the sealed floor duct. | A round duct opens, warm air puffing out. |
| `NODE-07-04` | Recover the Hidden Core | Manual interaction (`NONE`) | Lift the memory core from the vault. | The core fits into Rivet's chest slot; a memory fragment begins to play. |

**Canonical solution and hint example:**

1. `ORD-07-01` Grit: build Frame T5 Tunnel Frame (31 actions) + Parts T5 Tunnel Cutter (31 actions) + Core T4 Bore Core (15 actions), then Assemble; `ORD-07-02` Rubble-Mole: build Frame T4 Bore Frame (15 actions) + Parts T4 Bore Head (15 actions) + Core T2 Grit Chip (3 actions), then Assemble; `ORD-07-03` Dust-Cart: build Frame T3 Drill Torso (7 actions) + Core T3 Spin Core (7 actions), then Assemble; `ORD-07-04` Deep-Borer: build Parts T6 Grit's Drill Head (63 actions) + Core T2 Grit Chip (3 actions), then Assemble; `ORD-07-05` Dust-Buddy: build Frame T2 Bolted Plate (3 actions) + Parts T2 Chipped Drill (3 actions), then Assemble.
2. Total canonical actions: **196**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Drill Frame Line Scrap Hopper** and say "Spawn Loose Nut to start Grit's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Grit**.
4. Run hint example at `NODE-07-01`: "Pull the Jammed Cart needs Magnet Pull — Tug's gift. Select Tug and use Magnet Pull."

**Golden Bolt boundary example:** actions = 265 → Golden Bolt awarded (+5 GR once); actions = 266 → not awarded; no content, station or ending is affected in either case.

### 5.8 `CH-08` — The Tower's Spark

- **Zone:** `WLD-04` MOTHER's Tower · **Tier / type:** Relax / Relax · **Relief:** Yes
- **Expected time:** 12-16 min (`ASM-022`) · **Target first-try:** 82% (`ASM`) · **Golden Bolt threshold:** 265 actions (canonical minimum 196)
- **New ability / Robot Card:** `ABL-08` Magnetic Guard — Bumper (`SPC-08` Bumper: Heavy worker + insulated plating; a protective big sibling who fears failing to protect.)
- **Mystery question:** Why does MOTHER's Tower spark at every door? **Answer:** MOTHER built spark fields to keep 'unpredictable' robots out; Bumper can shield a friend through them.
- **Teaching purpose / new element:** Relax after Hard: MOTHER's Tower entry; Bumper's Magnetic Guard crosses spark fields; Echo revisits Whisper
- **Psych rationale:** Curiosity + calm; recovery beat and protection theme (Heuristic: sawtooth).

| Tier | `Guardian Frame Line` (Frame) | `Shield Parts Line` (Parts) | `Safety Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-08-A1` Loose Rivet | `ITM-08-B1` Thin Sheet | `ITM-08-C1` Quiet Cell |
| 2 | `ITM-08-A2` Shield Plate | `ITM-08-B2` Foam Pad | `ITM-08-C2` Flicker Fuse |
| 3 | `ITM-08-A3` Heavy Torso | `ITM-08-B3` Insulated Plate | `ITM-08-C3` Care Chip |
| 4 | `ITM-08-A4` Bulwark Frame | `ITM-08-B4` Spark Shield | `ITM-08-C4` Guard Core |
| 5 | `ITM-08-A5` Guard Frame | `ITM-08-B5` Guard Plating | `ITM-08-C5` Shelter Core |
| 6 | `ITM-08-A6` Bumper's Frame | `ITM-08-B6` Bumper's Guard Plate | `ITM-08-C6` Bumper's Big Heart |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-08-01` | Bumper (hero) | Frame T5 Guard Frame + Parts T5 Guard Plating + Core T4 Guard Core | 3 | 77 | 2 | 77 | `ABL-08` Magnetic Guard |
| 2 | `ORD-08-02` | Spark-Walker | Frame T4 Bulwark Frame + Parts T4 Spark Shield + Core T2 Flicker Fuse | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-08-03` | Insulated-Caddy | Frame T3 Heavy Torso + Core T3 Care Chip | 2 | 14 | 2 | 124 | — |
| 4 | `ORD-08-04` | Tower-Guardian | Parts T6 Bumper's Guard Plate + Core T2 Flicker Fuse | 2 | 66 | 2 | 190 | — |
| 5 | `ORD-08-05` | Foam-Buddy | Frame T2 Shield Plate + Parts T2 Foam Pad | 2 | 6 | 2 | 196 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-08-01` | Shield the First Spark Field | `ABL-08` Magnetic Guard (Bumper) | Use Magnetic Guard at the first spark strip. | Bumper's magnetic dome hums; sparks skate harmlessly around the bubble. |
| `NODE-08-02` | Shield the Steam Leak | `ABL-08` Magnetic Guard (Bumper) | Use Magnetic Guard across the steam leak. | Warm steam parts around the dome; the walkway stays cool. |
| `NODE-08-03` | Whisper the Tower Door | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on the tower door. | The door murmurs, 'Only friends today,' and unlocks. |
| `NODE-08-04` | Shield Through the Final Arc | `ABL-08` Magnetic Guard (Bumper) | Use Magnetic Guard across the final arc. | The dome holds; the great shutter control comes into reach. |

**Canonical solution and hint example:**

1. `ORD-08-01` Bumper: build Frame T5 Guard Frame (31 actions) + Parts T5 Guard Plating (31 actions) + Core T4 Guard Core (15 actions), then Assemble; `ORD-08-02` Spark-Walker: build Frame T4 Bulwark Frame (15 actions) + Parts T4 Spark Shield (15 actions) + Core T2 Flicker Fuse (3 actions), then Assemble; `ORD-08-03` Insulated-Caddy: build Frame T3 Heavy Torso (7 actions) + Core T3 Care Chip (7 actions), then Assemble; `ORD-08-04` Tower-Guardian: build Parts T6 Bumper's Guard Plate (63 actions) + Core T2 Flicker Fuse (3 actions), then Assemble; `ORD-08-05` Foam-Buddy: build Frame T2 Shield Plate (3 actions) + Parts T2 Foam Pad (3 actions), then Assemble.
2. Total canonical actions: **196**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Guardian Frame Line Scrap Hopper** and say "Spawn Loose Rivet to start Bumper's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Bumper**.
4. Run hint example at `NODE-08-01`: "Shield the First Spark Field needs Magnetic Guard — Bumper's gift. Select Bumper and use Magnetic Guard."

**Golden Bolt boundary example:** actions = 265 → Golden Bolt awarded (+5 GR once); actions = 266 → not awarded; no content, station or ending is affected in either case.

### 5.9 `CH-09` — The Tower's Lift

- **Zone:** `WLD-04` MOTHER's Tower · **Tier / type:** Challenge / Boss/story · **Relief:** No
- **Expected time:** 13-18 min (`ASM-022`) · **Target first-try:** 60% (`ASM`) · **Golden Bolt threshold:** 265 actions (canonical minimum 196)
- **New ability / Robot Card:** `ABL-09` Lift Up — Lift (`SPC-09` Lift: Factory lifter + counterweight jack; patient, encouraging and afraid of dropping someone.)
- **Mystery question:** How does anyone reach MOTHER's core at the top of the tower? **Answer:** A great service lift; its shutters and platforms only move when someone lifts them by hand.
- **Teaching purpose / new element:** Boss/story challenge: Lift's Lift Up raises shutters and platforms; Shield and Whisper return; fourth Memory Fragment reveals Rivet's hidden core
- **Psych rationale:** Competence + relatedness + closure; combines three earlier robots before the finale (Limited/Heuristic).

| Tier | `Lifter Frame Line` (Frame) | `Jack Parts Line` (Parts) | `Rise Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-09-A1` Loose Jack | `ITM-09-B1` Bent Lever | `ITM-09-C1` Sunk Cell |
| 2 | `ITM-09-A2` Steel Plate | `ITM-09-B2` Ratchet Paw | `ITM-09-C2` Lift Chip |
| 3 | `ITM-09-A3` Lifter Torso | `ITM-09-B3` Chain Link | `ITM-09-C3` Balance Core |
| 4 | `ITM-09-A4` Counterweight Frame | `ITM-09-B4` Jack Arm | `ITM-09-C4` Spring Core |
| 5 | `ITM-09-A5` Tower Frame | `ITM-09-B5` Hoist Rail | `ITM-09-C5` Tower Core |
| 6 | `ITM-09-A6` Lift's Frame | `ITM-09-B6` Lift's Jack Arm | `ITM-09-C6` Lift's Steady Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-09-01` | Lift (hero) | Frame T5 Tower Frame + Parts T5 Hoist Rail + Core T4 Spring Core | 3 | 77 | 2 | 77 | `ABL-09` Lift Up |
| 2 | `ORD-09-02` | Cargo-Elevator | Frame T4 Counterweight Frame + Parts T4 Jack Arm + Core T2 Lift Chip | 3 | 33 | 2 | 110 | — |
| 3 | `ORD-09-03` | Stair-Climber | Frame T3 Lifter Torso + Core T3 Balance Core | 2 | 14 | 2 | 124 | — |
| 4 | `ORD-09-04` | High-Hoist | Parts T6 Lift's Jack Arm + Core T2 Lift Chip | 2 | 66 | 2 | 190 | — |
| 5 | `ORD-09-05` | Jack-Buddy | Frame T2 Steel Plate + Parts T2 Ratchet Paw | 2 | 6 | 2 | 196 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-09-01` | Shield the Shutter Sparks | `ABL-08` Magnetic Guard (Bumper) | Use Magnetic Guard at the shutter spark vent. | The sparks calm around Bumper's shield. |
| `NODE-09-02` | Lift the Great Shutter | `ABL-09` Lift Up (Lift) | Use Lift Up on the great tower shutter. | Lift's jack arm rises; the shutter rolls upward with a groan. |
| `NODE-09-03` | Lift the Core Platform | `ABL-09` Lift Up (Lift) | Use Lift Up on the core platform chain. | The platform climbs steadily as Lift counts, 'One... two... almost there.' |
| `NODE-09-04` | Whisper the Lift Console | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on the lift console. | The console says, 'I remember you, little maintenance unit,' and opens the top door. |

**Canonical solution and hint example:**

1. `ORD-09-01` Lift: build Frame T5 Tower Frame (31 actions) + Parts T5 Hoist Rail (31 actions) + Core T4 Spring Core (15 actions), then Assemble; `ORD-09-02` Cargo-Elevator: build Frame T4 Counterweight Frame (15 actions) + Parts T4 Jack Arm (15 actions) + Core T2 Lift Chip (3 actions), then Assemble; `ORD-09-03` Stair-Climber: build Frame T3 Lifter Torso (7 actions) + Core T3 Balance Core (7 actions), then Assemble; `ORD-09-04` High-Hoist: build Parts T6 Lift's Jack Arm (63 actions) + Core T2 Lift Chip (3 actions), then Assemble; `ORD-09-05` Jack-Buddy: build Frame T2 Steel Plate (3 actions) + Parts T2 Ratchet Paw (3 actions), then Assemble.
2. Total canonical actions: **196**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Lifter Frame Line Scrap Hopper** and say "Spawn Loose Jack to start Lift's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Lift**.
4. Run hint example at `NODE-09-01`: "Shield the Shutter Sparks needs Magnetic Guard — Bumper's gift. Select Bumper and use Magnetic Guard."

**Golden Bolt boundary example:** actions = 265 → Golden Bolt awarded (+5 GR once); actions = 266 → not awarded; no content, station or ending is affected in either case.

### 5.10 `CH-10` — The Core of MOTHER

- **Zone:** `WLD-05` The Core Chamber · **Tier / type:** Expert / Finale · **Relief:** No
- **Expected time:** 20-26 min (`ASM-022`) · **Target first-try:** 58% (`ASM`) · **Golden Bolt threshold:** 440 actions (canonical minimum 323)
- **New ability / Robot Card:** `ABL-10` Spark Link — Rivet, Whole (`SPC-10` Rivet, Whole: Rivet's original frame, parts and core reunited; the first robot to ask why, now free to choose.)
- **Mystery question:** Who is Rivet, and what should happen to MOTHER? **Answer:** Rivet was the first robot to become a person; now Rivet can give MOTHER the freedom to be imperfect or shut MOTHER down.
- **Teaching purpose / new element:** Expert finale: Shield, Lift, Whisper and Memory Song return, then Rivet's whole 3-part order unlocks Spark Link and triggers the two-ending choice
- **Psych rationale:** Autonomy + completion + relatedness; peak-end and closure (Research: self-determination; Heuristic: peak-end).

| Tier | `Original Frame Line` (Frame) | `Original Parts Line` (Parts) | `Original Core Line` (Core) |
|---|---|---|---|
| 1 | `ITM-10-A1` First Bolt | `ITM-10-B1` First Wire | `ITM-10-C1` Blank Core |
| 2 | `ITM-10-A2` Original Plate | `ITM-10-B2` Original Lens | `ITM-10-C2` First Question |
| 3 | `ITM-10-A3` Rivet's First Frame | `ITM-10-B3` Magnetic Hand | `ITM-10-C3` Hidden Memory |
| 4 | `ITM-10-A4` Rivet's First Body | `ITM-10-B4` Rivet's First Tools | `ITM-10-C4` Rivet's True Core |
| 5 | `ITM-10-A5` Heart Frame | `ITM-10-B5` Memory Magnet | `ITM-10-C5` Open Core |
| 6 | `ITM-10-A6` Rivet's Whole Frame | `ITM-10-B6` Rivet's Whole Arm | `ITM-10-C6` Rivet's Whole Core |

**Assembly Queue Build Orders (authored order; hero first):**

| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |
|---|---|---|---|---|---|---|---|---|
| 1 | `ORD-10-01` | Rivet, Whole (hero) | Frame T6 Rivet's Whole Frame + Parts T6 Rivet's Whole Arm + Core T6 Rivet's Whole Core | 3 | 189 | 2 | 189 | `ABL-10` Spark Link |
| 2 | `ORD-10-02` | The First Question | Frame T4 Rivet's First Body + Core T4 Rivet's True Core | 2 | 30 | 2 | 219 | — |
| 3 | `ORD-10-03` | The First Tools | Frame T3 Rivet's First Frame + Parts T4 Rivet's First Tools | 2 | 22 | 2 | 241 | — |
| 4 | `ORD-10-04` | The Hidden Memory | Parts T3 Magnetic Hand + Core T3 Hidden Memory | 2 | 14 | 2 | 255 | — |
| 5 | `ORD-10-05` | The First Spark | Frame T2 Original Plate + Core T2 First Question | 2 | 6 | 2 | 261 | — |
| 6 | `ORD-10-06` | The Open Heart | Frame T5 Heart Frame + Parts T5 Memory Magnet | 2 | 62 | 2 | 323 | — |

**Factory-run Repair Nodes (ordered, no fail):**

| Node ID | Name | Required robot ability | Player action | World outcome |
|---|---|---|---|---|
| `NODE-10-01` | Shield the Core Spark Moat | `ABL-08` Magnetic Guard (Bumper) | Use Magnetic Guard across the spark moat. | Bumper's dome carries everyone over the crackling moat. |
| `NODE-10-02` | Lift the Core Bridge | `ABL-09` Lift Up (Lift) | Use Lift Up on the core bridge counterweight. | The bridge rises and locks into place. |
| `NODE-10-03` | Whisper the Heart Console | `ABL-03` Machine Whisper (Echo) | Use Machine Whisper on MOTHER's heart console. | MOTHER's great lens turns toward Rivet: 'You are the unit that asked why.' |
| `NODE-10-04` | Play the Lost Lullaby | `ABL-05` Memory Song (Hum) | Use Memory Song with Hum and all the friends. | The old factory song fills the chamber; every robot's light joins in. |
| `NODE-10-05` | Spark Link | `ABL-10` Spark Link (Rivet, Whole) | Use Spark Link at MOTHER's core and choose the ending. | Rivet's whole core opens; the player chooses The Imperfect Dawn or The Quiet Workshop. |

**Canonical solution and hint example:**

1. `ORD-10-01` Rivet, Whole: build Frame T6 Rivet's Whole Frame (63 actions) + Parts T6 Rivet's Whole Arm (63 actions) + Core T6 Rivet's Whole Core (63 actions), then Assemble; `ORD-10-02` The First Question: build Frame T4 Rivet's First Body (15 actions) + Core T4 Rivet's True Core (15 actions), then Assemble; `ORD-10-03` The First Tools: build Frame T3 Rivet's First Frame (7 actions) + Parts T4 Rivet's First Tools (15 actions), then Assemble; `ORD-10-04` The Hidden Memory: build Parts T3 Magnetic Hand (7 actions) + Core T3 Hidden Memory (7 actions), then Assemble; `ORD-10-05` The First Spark: build Frame T2 Original Plate (3 actions) + Core T2 First Question (3 actions), then Assemble; `ORD-10-06` The Open Heart: build Frame T5 Heart Frame (31 actions) + Parts T5 Memory Magnet (31 actions), then Assemble.
2. Total canonical actions: **323**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.
3. Echo Hint example at chapter start: highlight the **Original Frame Line Scrap Hopper** and say "Spawn First Bolt to start Rivet, Whole's order." Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble Rivet, Whole**.
4. Run hint example at `NODE-10-01`: "Shield the Core Spark Moat needs Magnetic Guard — Bumper's gift. Select Bumper and use Magnetic Guard."

**Golden Bolt boundary example:** actions = 440 → Golden Bolt awarded (+5 GR once); actions = 441 → not awarded; no content, station or ending is affected in either case.

## 6. Content pipeline

- **Source of truth:** `tools/content_data.py` holds the compact authored chapter/chain/Build Order/Repair Node/ability tables and writes `data/levels.json` + `data/economy.json`. `tools/verify_content.py` validates and replays every chapter; `tools/build_levels.py` regenerates this document.
- **Authoring workflow:** edit `content_data.py` → run `python tools/content_data.py` → run `python tools/verify_content.py` → run `python tools/build_levels.py` → update `narrative.md` beats if story text changes → run full `tools/validate_package.py`.
- **Validation:** unique IDs, global component names, allowed values, references, lineage order, chain/tier arithmetic, order component consistency, hero-order rules, node ability existence/unlock order/own-run use, node order/count, Golden Bolt formula, canonical depth-first build-and-consume replay, bench-cap check, economy total check. A chapter is rejected if any check fails.
- **Human play check (to run on the build):** a designer completes the chapter without hints; a second person follows only Echo Hint; both finish without confusion; record time, actions, hint count, wrong-ability count and any unclear order or node. Reject if a chapter takes >1.4× its expected minutes, a hint fails to match the live bench, or a player cannot name the robot ability used at a node.
- **Rejection criteria:** unsolvable bench, ambiguous component name, duplicate ID, hint mismatch, soft-lock, bench overflow, over-budget actions, missing node, ability used before unlock, chapter's new ability unused, hero order that does not unlock its ability, story beat over two lines, robot/workshop node with no visible change, or a duplicate idea that adds no new robot/ability pattern.
- **Production rate (`ASM`):** one new chapter's data + narrative + text keys ≈ 3-5 designer days after templates exist; art production follows `asset-engine.md` batches, estimated 6-10 weeks for all 10 chapters with a small art team plus review.
- **Versioning and rollback:** chapter data carries `schema_version`; a patch may replace a chapter JSON bundle without changing IDs; keep previous content bundle for rollback. Never reuse an ID for a different component, Build Order or node.
- **Quality bar for release:** all 10 chapters pass validator, human play check, localization-key check and device timing check; 49/49 Build Orders (116 component requirements) and 40/40 Repair Nodes verified on build; zero P0/P1 content defects.

## 7. Post-launch content

Live ops are not used (`DEC-008`). Post-launch content is optional expansion only with a new DEC and product decision. Candidate backlog (not committed):

1. **Bonus Shift — "Sprocket's First Day"** (optional short chapter starring Sprocket and the early Workshop; 2 chapters, new lineages 'Rulebook Frame' / 'Checklist Parts' / 'Worry Core'; new abilities require new art/audio batch and new DEC).
2. **Rivet Notes audio pack** (optional narration for 10 chapters; only after launch feedback and licence review; if already implemented via STA-05 T2 as text, extend to audio only with new DEC).
3. **Localization update** (Spanish, French, German, Portuguese, Japanese; requires font/text-expansion audit and store metadata; only after `OQ-009` and sales review).

Every post-launch update keeps the no-ads, no-FOMO, no-paid-progress, no-robot-neglect rules; no daily login or limited-time pressure may be added.

## 8. Acceptance criteria

- [x] Every chapter has an ID, tier, type, intended solution and Golden Bolt threshold.
- [x] Every launch chapter passes the automated canonical replay (10/10; replay actions = min actions 2,028; max bench 6 ≤ 30; 49 orders, 116 component requirements; zero leftover components).
- [x] All 10 Standard sample chapters are specified in full (Standard requires 5-10).
- [x] Every hint algorithm step matches level data and live state; section 5 records canonical bench hint and run hint examples.
- [x] Ability order is valid: all 40 nodes reference known abilities unlocked in time; each chapter's new ability is used in its own run; every hero order unlocks its chapter ability.
- [x] Difficulty curve shows sawtooth ramps and relief chapters (`CH-03`, `CH-06`, `CH-08`).
- [x] No chapter requires a paid hint or purchase; no purchase exists.
- [x] Relax chapters are no-fail (all chapters are no-fail; Relax chapters have gentler targets).
- [ ] Every chapter's target duration is validated in playtest within tolerance — `HOLD` (no build yet; `TC-QLT-001`).
- [x] All content units are checked for solvability, soft-locks and broken data by `verify_content.py`.

## Compliance note
This file satisfies `modules/level-content-design.md`: exact structure and counts, difficulty curve, robot/ability progression, schema and validation rules, all Standard-required samples at full depth, canonical solutions and hints, content pipeline and post-launch options. Only the playtest duration check is open and explicitly marked `HOLD`. It does not claim that a Unity build or human play session has occurred.
