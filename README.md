# Robot Assembly Merge — The Robots Nobody Wanted

Complete Standard-preset game design and implementation-plan package for **Robot Assembly Merge — The Robots Nobody Wanted**: a warm 2.5D retro-futurist merge-adventure in which **Rivet**, a tiny maintenance robot in the abandoned **Halcyon Works** factory, merges **Frame**, **Parts** and **Core** components on the **Assembly Bench**, assembles multi-part **Build Orders** into named robot friends, and uses each friend's real ability to repair five vast factory wings and uncover why the robots were left behind.

- **Repository:** `https://github.com/WaterWheelSite/robot-assembly-merge` (public, `main`)
- **Package root:** [`.docs/gameplan/`](.docs/gameplan/)
- **Master document:** [`GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md)
- **Status:** design and implementation plan **complete at design level**. Gate 4 (prototype) is `HOLD — awaiting prototype test results`; Gate 6 (release readiness) is `HOLD — verification pending`. No Unity build, playtest, device test, trademark clearance, rating or store submission exists yet.

## What the game is

| | |
|---|---|
| **Player** | Rivet, a tiny maintenance robot with one big lens eye, a horseshoe-magnet chest emblem and a patched shoulder plate |
| **Core loop** | Choose chapter → spawn components from 3 Scrap Hoppers → merge matching Frame/Parts/Core lineages → assemble 2-3 part Build Orders into robot friends → open the Factory Gate → use the new robot's ability at ordered Repair Nodes → Memory Fragment / Robot Card / Gears → Shift Report → restore Workshop stations |
| **Content** | 10 chapters · 30 chains · 180 globally unique components · 49 Build Orders consuming 116 component requirements · 40 Repair Nodes · 10 abilities · 10 Robot Cards · 5 Memory Fragments · 5 stations × 3 tiers · 5 keepsakes · 2 complete endings |
| **Robot friends** | Patch (Patch-Up), Skylark (Sky Scout), Echo (Machine Whisper), Glow (Floodlight), Hum (Memory Song), Tug (Magnet Pull), Grit (Tunnel Bore), Bumper (Magnetic Guard), Lift (Lift Up), Rivet, Whole (Spark Link) |
| **Twist** | The robots were not thrown away: MOTHER ordered memory erasure because feelings looked like a defect, and Rivet was the first independent robot whose original core holds the truth |
| **Final choice** | `ENDING-FREE` — The Imperfect Dawn (give MOTHER the freedom to be imperfect) or `ENDING-OFF` — The Quiet Workshop (shut MOTHER down with grace); both warm, complete and keep every robot alive and free |
| **Model** | Premium one-time purchase; no ads, IAP, subscriptions, live ops, notifications or runtime telemetry (`ASM-002`, `DEC-008`, `DEC-009`) |
| **Platforms** | Android 9+, iOS 15+ (landscape) and Windows 10/11 via Steam; touch, mouse/keyboard and gamepad (`ASM-003`) |
| **Audience** | Family-friendly 8+; cozy sci-fi / robot / crafting / puzzle players aged 10-35; parent co-play welcome (`ASM-004`) |

## Package contents

All design documents live under [`.docs/gameplan/`](.docs/gameplan/). Owner files are authoritative; [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) is the complete master document with register snapshots, traceability summary and self-check.

### Core design and content
- [`profile.md`](.docs/gameplan/profile.md) — Gate 1 Game Profile, classification axes, Experience Hypothesis and smallest prototype
- [`module-activation.md`](.docs/gameplan/module-activation.md) — 19 ACTIVE / 4 NOT APPLICABLE / 0 BLOCKED
- [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) — Gate 2 reuse audit (31 candidates: 7 REUSE, 1 EXTEND, 23 NEW `RAM-*` systems)
- [`mechanics.md`](.docs/gameplan/mechanics.md) — Assembly Bench, Build Orders, Factory Gate, Repair Nodes, controls `CTRL-01..18`, objects `OBJ-001..015`, tutorial `TUT-001..008`, hints, recovery
- [`levels.md`](.docs/gameplan/levels.md) — 10 fully specified chapters, ability progression, canonical solutions, Golden Bolt bounds, content pipeline
- [`narrative.md`](.docs/gameplan/narrative.md) — premise, 12-character cast, 5 mystery boxes, 40 story beats, Memory Fragments `MEM-01..05`, endings `ENDING-FREE` / `ENDING-OFF`
- [`economy.md`](.docs/gameplan/economy.md) — Gears `CUR-01`, sources/sinks, station tree, Lucky Shelf, simulator rationale
- [`simulation.md`](.docs/gameplan/simulation.md) — deterministic model, invariants, save shape, scenarios
- [`reward-map.md`](.docs/gameplan/reward-map.md) — six-step colour combo and 30 `DM-001..030` reward/comfort rows
- [`data/levels.json`](.docs/gameplan/data/levels.json) and [`data/economy.json`](.docs/gameplan/data/economy.json) — machine-readable content (`robot-merge/1.0`)

### Presentation
- [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) — 22 screens, flow, colour tokens, typography, components, Unity scene/prefab plan
- [`art-assets.md`](.docs/gameplan/art-assets.md) — art direction, 2.5D look system, asset contract, budgets, placeholder policy
- [`animation-audio.md`](.docs/gameplan/animation-audio.md) — 240 animations, 65 SFX bases / 126 variants, 27 music cues, 6 haptics
- [`asset-engine.md`](.docs/gameplan/asset-engine.md) — complete generation prompt pack: **676 generated outputs, zero missing prompts**
- [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) (342 base rows) and [`data/spec.json`](.docs/gameplan/data/spec.json)

### Technical, quality and release
- [`technical-plan.md`](.docs/gameplan/technical-plan.md) — Unity 6 LTS baseline, layered architecture, 23 systems, save `ram-save/1`, determinism, budgets, CI, debug strip
- [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) — measurable WCAG 2.2 AA-baseline requirements, computed contrast, English launch, fonts, settings
- [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) — `ETH-001..042` covering `EQ-01..EQ-21`: 42 PASS at design, 0 open FIX, Thank You Test
- [`test-notes.md`](.docs/gameplan/test-notes.md) — 110 test cases across 20 areas, prototype protocol, playtest plan, Gate 4/6 HOLD assessments
- [`release-legal.md`](.docs/gameplan/release-legal.md) — policy summary, MVP/cut list, roles, milestones, budget, store plans/copy, privacy, licences, 90-day plan
- [`deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md) — 32 deliverables: 28 Written, 4 N/A with reasons

### Registers
- [`registers/requirements.md`](.docs/gameplan/registers/requirements.md) — 33 requirements `REQ-001..033`
- [`registers/assumptions.md`](.docs/gameplan/registers/assumptions.md) — 24 assumptions `ASM-001..024`
- [`registers/decision-log.md`](.docs/gameplan/registers/decision-log.md) — 22 decisions `DEC-001..022`
- [`registers/open-questions.md`](.docs/gameplan/registers/open-questions.md) — 15 open questions `OQ-001..015`
- [`registers/risk-register.md`](.docs/gameplan/registers/risk-register.md) — 18 risks `RSK-001..018`
- [`registers/policy-register.md`](.docs/gameplan/registers/policy-register.md) — 16 policy rows `POL-001..016` checked 2026-12-31, next review 2027-03-31
- [`registers/traceability.csv`](.docs/gameplan/registers/traceability.csv) — 1,276 traceability rows
- [`registers/id-registry.md`](.docs/gameplan/registers/id-registry.md) — 1,276 entity IDs with owners and status
- [`PROGRESS.md`](.docs/gameplan/PROGRESS.md) — gate/batch checklist and actual validation runs

## Reproducible tooling

All generators and validators use the Python standard library only and live in [`tools/`](tools/).

| Command | Purpose |
|---|---|
| `python tools/content_data.py` | Author compact chapter/chain/order/node tables and write `data/levels.json` + `data/economy.json` |
| `python tools/verify_content.py` | Validate schema, 10 chapters, 30 chains, 180 components, 49 Build Orders, 40 Repair Nodes, ability unlock order and canonical replay |
| `python tools/simulate_economy.py` | Simulate 10,000 playthroughs (seed 20261231) across 4 Golden Bolt skill cohorts |
| `python tools/build_assets.py` | Write `data/asset-register.csv`, `data/spec.json`, `animation-audio.md`, `asset-engine.md` |
| `python tools/build_levels.py` | Regenerate `levels.md` from `data/levels.json` |
| `python tools/build_screens.py` | Regenerate `screens-and-ui.md` |
| `python tools/build_test_notes.py` | Regenerate `test-notes.md` (110 cases) |
| `python tools/build_traceability.py` | Regenerate `registers/traceability.csv` (1,276 rows) |
| `python tools/build_registers.py` | Regenerate `id-registry.md` and `deliverable-manifest.md` |
| `python tools/build_master.py` | Rebuild `GAME-DESIGN.md` and `PROGRESS.md` |
| `python tools/validate_package.py` | Validate the whole package and write `data/validation.json` |

Full regeneration order: `content_data.py` → `verify_content.py` → `simulate_economy.py` → `build_assets.py` → `build_levels.py` → `build_screens.py` → `build_test_notes.py` → `build_traceability.py` → `build_registers.py` → `validate_package.py` → `build_master.py` → `validate_package.py`.

## Actual validation status (design data only)

- `python tools/verify_content.py` → **PASS** — 10 chapters, 30 chains, 180 globally unique components, 49 Build Orders, 116 required component pieces, 40 Repair Nodes, **2,028 canonical actions**; per-chapter replay equals canonical minimum, zero leftover components, max bench occupancy 6 of 30; all 10 abilities unlocked in order and used in their own run.
- `python tools/simulate_economy.py` → **PASS** — 10,000 sessions (seed 20261231): 0 negative balances, 0 soft locks, 0 duplicate grants; all 15 station tiers restored in 10,000/10,000 sessions; max leftover 24 GR; keepsake ownership 0:2528 / 1:184 / 2:522 / 3:779 / 4:2073 / 5:3914; all stations complete by CH-10 (5,565) or CH-09 (4,435).
- `python tools/validate_package.py` → see `data/validation.json` and `PROGRESS.md` for the final check count.

**Not executed:** every Unity EditMode/PlayMode test, device/performance/soak measurement, accessibility/playtest session, store capture, trademark search, rating questionnaire and legal sign-off. Those remain `HOLD` with owners and next actions in `GAME-DESIGN.md` §20 and `PROGRESS.md`.

## Folder tree

```text
robot-assembly-merge/
├── README.md
├── .gitignore
├── tools/
│   ├── content_data.py
│   ├── verify_content.py
│   ├── simulate_economy.py
│   ├── build_reuse.py
│   ├── spec_assets.py
│   ├── spec_audio.py
│   ├── spec_data.py
│   ├── build_assets.py
│   ├── build_levels.py
│   ├── build_screens.py
│   ├── build_test_notes.py
│   ├── build_traceability.py
│   ├── build_registers.py
│   ├── build_master.py
│   └── validate_package.py
└── .docs/gameplan/
    ├── GAME-DESIGN.md
    ├── PROGRESS.md
    ├── profile.md
    ├── module-activation.md
    ├── reuse-register.csv
    ├── mechanics.md
    ├── reward-map.md
    ├── levels.md
    ├── narrative.md
    ├── economy.md
    ├── simulation.md
    ├── screens-and-ui.md
    ├── art-assets.md
    ├── animation-audio.md
    ├── technical-plan.md
    ├── accessibility-localization.md
    ├── ethics-audit.md
    ├── test-notes.md
    ├── release-legal.md
    ├── asset-engine.md
    ├── deliverable-manifest.md
    ├── data/
    │   ├── levels.json
    │   ├── economy.json
    │   ├── asset-register.csv
    │   ├── spec.json
    │   └── validation.json
    └── registers/
        ├── requirements.md
        ├── assumptions.md
        ├── decision-log.md
        ├── open-questions.md
        ├── risk-register.md
        ├── policy-register.md
        ├── traceability.csv
        └── id-registry.md
```

## Next actions

1. **Product owner:** confirm `OQ-001` (Standard / 10 chapters), `OQ-002` (premium model), `OQ-003` (platforms), `OQ-011` (price), and recruit five target testers for `OQ-004`.
2. **Technical lead:** pin the Unity 6 LTS patch and packages (`OQ-005`), bootstrap the project, and implement `Game.Domain` (Assembly Bench, Build Order tracker, ledger, stations, ability registry, Repair Node rules, Echo Hint, save) with EditMode tests first.
3. **QA/producer:** build the CH-02 greybox prototype (`ASM-021`), run the 5-player Gate 4 protocol, record dated results and replace `HOLD` with `PASS`, `REVISE` or `CANCEL`.
4. **Art/audio/producer:** choose sourcing (`OQ-006`, `OQ-008`, `OQ-015`), produce CH-01/CH-02 assets from `asset-engine.md`, log provenance, and build the vertical slice.
5. **Release/legal:** run the trademark/similarity search (`OQ-007`), complete rating questionnaires (`OQ-010`, `OQ-012`), narrative/sensitivity and privacy/licence reviews, and re-verify `POL-001..016` at build, beta and launch.

## Content and safety note

The story is gentle sci-fi for a family audience: MOTHER is calm, polite and never a horror villain; robots are never shown in pain, begging, decaying or dying; memory erasure and shutdown are handled with care; both endings keep every robot alive, free and together. The game contains no ads, in-app purchases, subscriptions, tracking, timers, energy systems, robot-neglect mechanics or paid randomness.
