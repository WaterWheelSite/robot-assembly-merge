# Game Profile

Profile version: 1.0 (Gate 1) · Date: 2026-12-31 · Preset: **Standard** (`ASM-001`, `DEC-001`)

## Identity
- Working title: **Robot Assembly Merge — The Robots Nobody Wanted**
- Tagline: "They were built to follow orders. They were abandoned for being different. Now, one little robot is giving them a reason to live."
- One-line concept: A cozy 2.5D sci-fi adventure in which Rivet, a tiny maintenance robot in the abandoned Halcyon Works factory, magnetically combines scrapped frames, parts and cores into new robot friends with personalities and abilities, then leads those friends into factory zones to wake forgotten machines and discover why MOTHER erased everyone's memories.
- Source material / reference: User brief "Robot Assembly Merge — The Robots Nobody Wanted" (`FACT-USER`, 2026-12-31). No other source, licensed IP or reference game was supplied.
- Repository: `WaterWheelSite/robot-assembly-merge` (public, created 2026-12-31; `DEC-002`). `WaterWheelSite` is the accessible organization for the user's game repositories; the literal public `waterwheel` organization is unrelated and inaccessible to the authenticated account.
- Status: Gate 1 complete; design package complete at design level; prototype build and playtest have not been run (`HOLD`, `OQ-004`).

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)
- Primary player types: **builder/collector** (combining frames, parts and cores into new robot friends and watching the Workshop come alive) and **explorer** (what is behind each factory door, what happened to the humans, who is Rivet?).
- Secondary player types: **relaxer** (untimed, no-fail tactile assembly), **narrative-immersed player** (Rivet, Sprocket, MOTHER and the nine imperfect companions), and **completionist** (30 chains, 49 Build Orders, 10 Robot Cards, 5 Memory Fragments, 5 stations, 5 keepsakes).
- Top three needs served:
  1. **Competence / ownership** — deterministic magnetic assembly; each finished Build Order produces a visible, named robot friend with a personality and ability that is then used in the factory (Research: self-determination; Heuristic: ownership).
  2. **Relatedness** — the robots are imperfect, funny, afraid and loyal; giving forgotten machines a second chance is the emotional core (Limited/Heuristic: narrative transportation; Research: relatedness).
  3. **Curiosity** — five Memory Fragments uncover MOTHER's "perfection protocol", the humans' departure and Rivet's origin as the first independent robot (`ASM`; Heuristic: narrative transportation; Limited evidence for twist recall).
- Needs intentionally not targeted: competitive ranking, social comparison, time pressure, scarcity anxiety, gambling-style variable rewards, pay-to-win, robot gore/death, pet neglect, or daily-habit pressure.
- Why this player chooses this game: it makes robot-building personal. The player is not optimizing a machine for efficiency; they are matching a body, an attachment and a core to give a forgotten robot a second chance, then watching that particular friend's fear or quirk become the exact ability that opens the next door.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because they gave imperfect little robots a second chance, used each friend's peculiar gift to help others, and left with a warm, complete story about what makes someone alive — without being hurried, scolded, monetised or made to grind."*

### Core experience
- Player fantasy: You are Rivet, the smallest maintenance robot in a giant abandoned factory, with a magnetic touch that can turn scattered parts into friends — and a hidden core that holds the truth about why everyone left.
- Player promise: *Build a friend. Use their gift. Give the forgotten a second chance.* Every Build Order combines specific frames, parts and maybe a core into a named robot with a fear, a personality and a real ability used at authored Repair Nodes in the factory below.
- Core action: Spawn components from three Scrap Hoppers (Frame, Parts, Core), merge identical components from Tier 1 to Tier 6 on the 5×6 Assembly Bench, pull the components required by a Build Order into the Assembly Bay, and press **Assemble** to create the robot; after all orders in a chapter, open the **Factory Gate** and use each robot's ability at ordered **Repair Nodes**.
- Core rule: Two components merge only when lineage and tier match; a Build Order is assembled only when every required Frame/Parts/Core component is present; the Factory Gate opens only when every Build Order in the chapter is assembled; a Repair Node completes only when the matching unlocked robot ability (or the authored manual interaction) is used at it; a chapter closes only when every authored Repair Node is done.
- Core loop: **Choose** an unlocked chapter from the Work Board → **read** the Assembly Queue (3 chains, Build Orders, robot friends, new ability) → **spawn and merge** components on the Assembly Bench → **assemble** orders to welcome robot friends and awaken the Workshop → **Factory Gate opens** → **select** a robot ability and **run** the 2.5D factory zone → **solve** Repair Nodes → **recover** a Memory Fragment where authored → **Shift Report** (Gears, Robot Card, Golden Bolt) → **return** to the Workshop to restore stations or unlock the next chapter.
- Win condition: Complete all 10 chapters, wake the four factory wings, reach MOTHER's Core, use Spark Link, and choose one of the two complete endings (`ENDING-FREE` "The Imperfect Dawn" — give MOTHER the freedom to be imperfect — or `ENDING-OFF` "The Quiet Workshop" — shut MOTHER down). All 15 station tiers and 5 keepsakes are optional completion goals.
- Fail condition: **None by design** (`ASM-007`, `DEC-005`). The Assembly Bench cannot deadlock because Scrap Hoppers are unlimited and components can be returned; factory runs have no hazards, timers, enemies, damage or oxygen. Golden Bolt is optional mastery feedback only.
- Session length (target): 25-40 minutes for one chapter (Assembly Bench phase 9-18 minutes, factory run 6-12 minutes), with natural stops after every Build Order, at the Factory Gate, after each Repair Node and at the Workshop (`ASM-005`).
- Intended emotional / cognitive experience: calm tactile focus → curiosity about what robot is being built → delight when a new friend with a quirk appears → warm tension while using its ability to help others → hope and gentle ache at each Memory Fragment → closure and anticipation at the Shift Report.
- Natural stopping point: Every Build Order (autosaved, Workshop visibly changed), the Factory Gate, every Repair Node, the Shift Report, and the Workshop after a chapter or station restoration. The game never requires a full chapter in one sitting.

## Classification (axes kept separate)
- Primary experience / genre: Story-driven sci-fi adventure with character-driven magnetic crafting and light community restoration (`FACT-USER` genre; `DEC-003`, `DEC-004`).
- Secondary genre influences: merge puzzle, robot/character collection, gentle environmental puzzle adventure, workshop restoration.
- Session model: Level session — one 25-40 minute Production Chapter is the core unit; persistent Workshop hub between chapters.
- Content structure: 10 authored chapters: Prologue + 4 factory wings × 2 chapters + 1 Core finale. 3 component lineages per chapter, 6 tiers per lineage, 10 robot abilities.
- Dimension: **2.5D** — 2D layered side-view factory dioramas with 3D-looking rendered sprites, faux depth planes and a 2.5D-look UI (`DEC-003`).
- Camera: Orthographic side view for the Workshop and factory zones with gentle horizontal follow; fixed 3/4 view for the Assembly Bench; no free camera, no combat camera.
- Art style and asset representation: Handmade retro-futurist toybox sci-fi with tactile 2.5D depth; rendered 2D sprites on layered planes; warm copper, teal, safety yellow and cool lab light. Five reference adjectives: **tactile, plucky, retro-futurist, warm-hearted, handmade**.
- Interaction model: Tap/click, drag-and-drop, select, point-to-walk, ability activation, dialogue advance; no twitch, combat or timing input.
- Narrative model: Character-led linear sci-fi fable with five mystery boxes, collectible Memory Fragments, one origin twist and one two-option final choice.
- Complexity: Layered — deterministic Assembly Bench, multi-component Build Orders, ability-gated Repair Nodes and a light Workshop restoration economy; no combat, no physics hazards, no procedural content.
- Platform and input: Android 9+, iOS 15+ (landscape) and Windows 10/11 via Steam; touch, mouse/keyboard and gamepad (`ASM-003`).
- Business model: **Premium one-time purchase**; no ads, IAP, subscriptions, live ops, notifications or runtime telemetry (`ASM-002`, `DEC-008`).
- Production scale: Small-to-medium team; 9-11 months; USD 180,000-280,000 planning envelope (`ASM-009`, `ASM-010`).
- Preset: **Standard** (`ASM-001`; default selection rule because no preset was named; all 10 chapters authored, meeting the top of the 5-10 sample requirement).

## Audience and constraints
- Intended audience / age band: Family-friendly **8+**, primary cozy sci-fi/crafting/puzzle players aged 10-35, parent co-play welcome (`ASM-004`). Reading level is middle-grade; all dialogue is short and skippable; abilities use icons plus text and are easy to trigger.
- Age / safety considerations: No violence, robot gore, weapons, horror, romance, gambling, social pressure, external links, accounts, free-text input or purchases inside the game. MOTHER is calm and misguided, not a screaming villain; "memory erasure" and "shut down" are treated as gentle sci-fi ideas, never as on-screen torture or death. All named robot friends remain alive and themselves in both endings; no robot is shown starving, abandoned to freeze, injured in distress or begging. The humans left to preserve their own choices; they are not depicted as cruel.
- Accessibility needs: WCAG 2.2 AA baseline; 4.5:1 text / 3:1 essential UI contrast; lineage and ability identity use colour plus icon, pattern, tier pips and glyphs; reduced motion; complete sound-off play; 150% text; full keyboard/gamepad navigation including ability selection; 48 dp targets; screen-reader labels; no more than 3 flashes per second; optional haptics (`REQ-029`, `DEC-014`).
- Team / skills: Small team — product/design, 1-2 Unity developers, 1 art/UI artist with illustrator support, 1 audio designer, QA/playtest support (`ASM-009`).
- Time / budget constraints: 9-11 months, USD 180,000-280,000 (`ASM-010`); MVP and cut list in `release-legal.md`.
- Technical constraints: Offline single-player; local save only; no server; Addressables streaming; low-end mobile memory ceiling; no runtime generative content.
- Reuse opportunities: Unity Input System, TextMeshPro, URP 2D, Unity Localization, Addressables, Unity Test Framework; the sibling portfolio provides a Python authoring/validation pattern only (no shared Unity runtime code). All game-specific systems and art/audio are `NEW` (`reuse-register.csv`).

## Experience Hypothesis
> "For cozy sci-fi and crafting players aged 10-35 who enjoy merge games, charming robots and gentle exploration, **Robot Assembly Merge — The Robots Nobody Wanted** delivers the feeling of giving forgotten machines a second chance by combining a body, an attachment and a core into a new robot friend, then using that specific friend's quirky ability to help a huge abandoned factory wake up, through a deterministic 6-tier component bench whose multi-part Build Orders create named robots with fears and abilities and unlock 2.5D ability-gated factory runs, and succeeds if at least 4 of 5 target players in a 15-minute prototype can explain how components become a robot friend and how that robot's ability changes the factory, want to build the next robot, and rate enjoyment at least 4/5 within one session (`ASM-015`)."

## Risks and unknowns
- The one thing that must be fun: **the assemble-a-friend → use-their-gift payoff** — combining a body, attachment and core into a named robot with a fear and personality, then selecting that friend at a Repair Node and watching its ability solve the problem in the factory. If Build Orders feel like generic crafting recipes and the robots feel like tools, the game fails.
- Largest design risk: robot personalities and abilities feel interchangeable or the bench becomes a grind between builds (`RSK-001`). Mitigation: each chapter has one hero robot with a distinct voice, fear, silhouette and ability used at authored nodes; every Build Order lists its parts with icons/names; the hero order uses varied tiers; prototype measures whether players can name a robot's fear/ability and a world change it caused, and whether table phase stays within 15 minutes.
- Largest technical risk: memory/load budget for 5 four-layer factory zones + Workshop + 180 component sprites + 12 character sheets on low-end mobile (`RSK-005`). Mitigation: one active zone via Addressables, per-zone atlases 2048², shared VFX/UI, 2.5D sprites instead of 3D meshes, early device memory spike in the vertical slice.
- Narrative risk: MOTHER and the two endings must not read as "good robot vs evil AI"; "shut down" must not feel like killing a character, and both endings must be warm for 8+ (`RSK-009`, `RSK-010`). Mitigation: calm, sympathetic MOTHER; both endings keep every robot alive and free; explicit "both endings are complete"; narrative/sensitivity review; replay after completion.
- Assumptions (`ASM`): 24 tracked in `registers/assumptions.md`.
- Open questions (`OQ`): 15 tracked in `registers/open-questions.md`.

## Smallest prototype
- Smallest prototype that tests the fun and the two risks: a greybox **Chapter 02 "The Quiet Assembly Line"** slice: 5×6 Assembly Bench, 3 lineages (Scout Frame / Wing / Scan Core; Tier 1-6), 5 Build Orders with 2-3 components each, Assembly Bay that visibly creates robots, Factory Gate, one 4-layer Assembly Line zone with 4 Repair Nodes using Patch-Up (Patch, given from CH-01) and Sky Scout (Skylark), a Memory Fragment stub, 8 tutorial prompts for first-time players, Pause/Help, free Echo Hint, Undo, return-to-hopper, Bench Tidy, ability palette for 2 abilities, Shift Report with Gears/Golden Bolt, and one station-restoration stub. Placeholder art uses `TEMP-ASSET-*` IDs only in-engine.
- Success criteria (Gate 4 pass test, `ASM-015`): 5 target players; at least 4/5 explain the goal unaided; at least 4/5 want to play more; median enjoyment ≥4/5; median perceived fairness ≥4/5; zero crashes/P0 blockers; plus design-risk measures — median time-to-first-merge ≤20 s, at least 4/5 can name one robot's ability and one world change that robot caused, and median bench phase ≤15 minutes for Chapter 02.
- Test method: 15-20 minute moderated session per participant with think-aloud, observation checklist, post-session 5-point enjoyment/fairness scales, Thank You Test, and one follow-up question on the best and slowest moment. Notes stored without personal data; guardian consent for minors (`test-notes.md` §4).
