# Module Activation Report

- Preset: **Standard** (`ASM-001`, `DEC-001`)
- Classification summary: Story-driven 2.5D sci-fi merge-adventure + character-driven magnetic crafting + light Workshop restoration; 10 authored chapters; 5 factory zones + Workshop; premium one-time purchase; offline single-player.
- Experience Hypothesis: see `profile.md` — combine frames, parts and cores into robot friends, then use each friend's imperfect gift to wake the factory.
- Active module count: **19** · NOT APPLICABLE: **4** · BLOCKED: **0**

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core; Gate 1 requires a complete profile and falsifiable hypothesis | User brief, classification, audience assumptions | `profile.md`, registers | Gate 1 review |
| Mechanics and interaction | ACTIVE | Core Assembly Bench merge, multi-part Build Orders, Assembly Bay, Factory Gate, ability-gated Repair Nodes, Echo Hint, Undo, tutorial, Bench Tidy | `levels.json`, `economy.json` | `mechanics.md`, `test-notes.md` | Content replay, test cases |
| UI and screens | ACTIVE | 22 screens/popups, HUD, Assembly Queue, ability palette, Workshop, archives, settings, final choice | `mechanics.md`, art tokens | `screens-and-ui.md` | Screen tests, layout matrix |
| Player experience | ACTIVE | Always-loaded needs, promise and Psych Rationale for every mechanic | `profile.md` | Rationale in `mechanics.md`, `reward-map.md` | Design review |
| Prototype and validation | ACTIVE | Always-loaded gates; prototype scope, protocol and HOLD outcome | `quality-gates-and-validation.md` | `test-notes.md` §4, `PROGRESS.md` | Gate 4 protocol |
| Reuse audit | ACTIVE | Always-loaded Gate 2; inspect workspace, Unity packages and sibling package pattern | Workspace inspection | `reuse-register.csv` | Gate 2 review |
| Technical architecture | ACTIVE | Unity architecture, deterministic rules/ability gates, save, performance, builds, debug strip | `unity-engineering.md`, `content_data.py` | `technical-plan.md` | Technical criteria, test hooks |
| Art and asset pipeline | ACTIVE | 2.5D look system, asset contract, budgets, placeholder policy, 5 zones + Workshop | `art-and-asset-pipeline.md`, UI tokens | `art-assets.md`, `data/asset-register.csv` | Asset register + prompt coverage |
| QA and playtesting | ACTIVE | 110 test cases, validators, device matrix, playtest protocol, Gate 4/6 outcomes | Requirements, risks, content | `test-notes.md` | Validator PASS |
| Accessibility and localization | ACTIVE | Measurable accessibility rules, English launch, fonts, expansion, keyboard/gamepad ability use | `accessibility-and-localization.md` | `accessibility-localization.md` | A11y test cases |
| Ethics | ACTIVE | Full audit `EQ-01..EQ-21`; premium, no-fail, no-tracking design still audited | `ethics.md`, all feature owners | `ethics-audit.md` | All PASS rule |
| Game feel and reward | ACTIVE | Always-loaded feedback ladder, colour combo, reward map and reduced-motion versions | `game-feel-and-reward.md` | `reward-map.md`, `animation-audio.md` | Reward row checklist |
| Level and content design | ACTIVE | 10 authored chapters fully specify the Standard 5-10 sample count; 10 abilities, multi-part Build Orders, difficulty curve | User brief, `content_data.py` | `levels.md`, `data/levels.json` | `verify_content.py` PASS |
| Narrative and world | ACTIVE | Halcyon Works, MOTHER, Rivet's origin twist, five Memory Fragments, two endings | User brief, `levels.json` | `narrative.md` | Story delivery checklist |
| Progression and economy | ACTIVE | Gears, 15 station tiers, 5 keepsakes, unlock schedule, full balance, simulator | `economy.json`, content | `economy.md`, `simulate_economy.py` | 10,000-run simulator PASS |
| Simulation and systems | ACTIVE | Deterministic assembly/Workshop/ability-gate model: component conservation, order assembly, ability unlock order, node resolution, save/continue, station effects | `simulation-and-systems.md`, content data | `simulation.md` | Validation scenarios, replay |
| AI and procedural systems | NOT APPLICABLE | All 10 chapters, 30 chains, 180 components, 49 Build Orders, 40 Repair Nodes and 10 abilities are hand-authored; hints come from a deterministic solver and node hints from authored ability tags; MOTHER is a scripted narrative character, not a simulation AI | — | No file | N/A — reason recorded here and in manifest |
| Animation and audio | ACTIVE | Every screen/button/component/robot/zone layer gets ANM, SFX, MUS, HAP IDs and prompts | `animation-and-audio.md`, `spec_data.py` | `animation-audio.md`, prompts in `asset-engine.md` | Generated counts + tests |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase; no ads, IAP, subscriptions, events or live ops (`DEC-008`) | — | No file | N/A — reason recorded |
| Retention | NOT APPLICABLE | No daily rewards, streaks, notifications, timers or FOMO; return is by robot curiosity and Workshop completion (`DEC-009`) | — | No file | N/A — reason recorded |
| Analytics and privacy | NOT APPLICABLE | No runtime telemetry, accounts, SDKs, ads or consent-gated data flow; local save only; data inventory lives in `release-legal.md` §5 (`DEC-008`, `ASM-023`) | — | No file | N/A — reason recorded |
| Release and legal | ACTIVE | Standard checklist: policy register, store assets/copy, privacy/data inventory, licences, IP check, production plan, 90-day plan | `release-and-legal.md`, registers | `release-legal.md` | Checklist + policy tests |
| Asset prompts | ACTIVE | Mandatory `asset-engine.md`: every AST, ANM, SFX variant, MUS and store output, in batches | `asset-prompts.md`, `spec_data.py` | `asset-engine.md` | Coverage audit zero missing |

## Notes
- Every conditional module has a status and reason; no module is silently omitted.
- Multiplayer/network: not requested; no network module exists, so no networking is designed.
- `NOT APPLICABLE` reasons are copied into `deliverable-manifest.md` and `GAME-DESIGN.md`.
- Active deliverables: 19 module-owned files plus the always-loaded registers and the mandatory `asset-engine.md`.
