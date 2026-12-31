# Core Mechanics and Interaction

Owner of player verbs, rules, state transitions, controls, tutorial, hints and recovery. Level content and difficulty live in `levels.md`; feedback timing, colour-combo steps and reward rows live in `reward-map.md` and `animation-audio.md`; accessibility limits live in `accessibility-localization.md`.

## 1. Core loop and play layers

### 1.1 Core loop

```text
INTENTION  "I want to build Patch, the little robot who fixes things."
    ↓
ACTION     Spawn Frame/Parts/Core components from Scrap Hoppers; merge matching pairs on the
           Assembly Bench; bring the Build Order's parts together and press Assemble.
    ↓
SYSTEM     AssemblyRules validate every required component; AssemblyBay consumes them, creates
RESPONSE   the named robot, wakes the Workshop, unlocks Patch-Up and grants +2 Gears once.
    ↓
FEEDBACK   Tick → Pop → combo Burst; spark-assembly animation; robot's first line; SFX + haptic.
    ↓
CONSEQUENCE New robot friend and ability unlocked; Factory Gate fills; next Build Order active.
    ↓
NEXT       Build more friends, or—when every order in the chapter is assembled—press Start Run.
DECISION
```

### 1.2 Play layers

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1-3 s | Pleasant tactile merge | Tap hopper, drag component, drop on match | Squash, soft tick/pop, merge burst Tier 2-6, small haptic | Competence, calm | Clear cause-and-effect and immediate feedback (Heuristic); flow from low-friction repeated action (Heuristic). |
| Level / chapter | 9-18 min bench + 6-12 min run | Assemble a new robot friend and wake a factory wing | Merge components → assemble Build Orders → Start Run → use robot abilities at Repair Nodes | Robot assembly reveal, Workshop awakening, ability world change, Memory Fragment, Shift Report | Competence, curiosity, relatedness, ownership | Goal-gradient and ownership toward a named friend (Limited/Heuristic); narrative transportation (Heuristic); relatedness (Research: self-determination). |
| Session | 25-40 min (or one Build Order) | Close one story loop and stop cleanly | Finish a chapter or a set of Build Orders and return to the Workshop | Shift Report, Robot Card, Memory Fragment, station unlock preview, autosave | Completion, relatedness | Peak-end rule: end on warmth and a tidy summary (Heuristic); closure (Limited). |
| Daily | N/A — no daily system | No reason to return on a clock | Return whenever curiosity brings the player back | Workshop shows the next chapter, newest robot and station | Autonomy, curiosity | `DEC-009` removes streaks, timers, robot neglect and FOMO; any return is chosen. |
| Long-term | 10-20 h to finish | Wake Halcyon Works, learn who Rivet is, restore the Workshop | Complete 10 chapters, restore 15 station tiers, collect 5 keepsakes, see both endings | Robot Cards, Memory Fragments, two epilogues, restored Workshop | Completion, ownership, relatedness | Self-determination (Research): autonomy over stations and robot use, visible mastery, meaningful friendships; narrative transportation (Heuristic). |

### 1.3 Second-by-second, minute-by-minute and session sequences

- **0-3 s:** tap the Frame Scrap Hopper → a Tier-1 Loose Bolt pops into the lowest free bench cell (`ANM-BENCH-001`, `SFX-BENCH-001`); tap again, drag one onto the other → Tier-2 Scrap Plate merges with a 150-280 ms squash/pop.
- **3-60 s:** repeat with a plan; match lineage icons and tier pips; check the Assembly Queue for the parts the next Build Order needs.
- **Minute 1-9:** build components through Tier 4-6; every time an order's full component set is present, tap its card and **Assemble**; a new named robot appears, the Workshop lights up, and the next order becomes active.
- **Minute 9-10:** final Build Order → **Factory Gate** opens with a warm pulse → tap **Start Run** → camera pushes through the gate into the 2.5D factory wing.
- **Minute 10-16:** walk Rivet along the lane; at each Repair Node select the matching robot medallion and use its ability; short dialogue and a visible factory change follow. A wrong ability gives a gentle hint only.
- **Minute 16-18:** final node → Memory Fragment reveal (where authored) → **Shift Report** counts Gears, shows Golden Bolt if earned, awards the Robot Card and previews the next chapter; the player may stop here.
- **Minute 18-20 (optional):** return to the Workshop, spend Gears on a station tier, see the station change, stop cleanly.
- **Natural stopping point:** after every assembled Build Order (autosaved; bench and Workshop persist), at the Factory Gate, after every Repair Node, at the Shift Report, and at the Workshop.

## 2. Controls

Input intents are separated from device events (`RAM-INPUT-ROUTER`). All interactive bounds are at least 48×48 dp.

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Spawn Tier-1 component | Tap Scrap Hopper button | Left-click; `1/2/3` or `Space` selects focused hopper then `Enter`; controller `A` on focused hopper | 48 dp target; spawn resolves ≤100 ms | `ANM-BENCH-001`, `SFX-BENCH-001`, `HAP-001` | Bench and tray full → gentle shake + "No room — assemble an order or return a part"; no spawn, no penalty. |
| `CTRL-02` | Pick up component | Press-drag on bench or tray component | Mouse drag; keyboard/controller: focus cell, `Enter` pick, move focus, `Enter` drop, `Esc`/`B` cancels | Drag begins after 6 dp movement; 24 dp snap radius; component follows pointer | `ANM-BENCH-002`, `SFX-BENCH-002`, `HAP-001` | Rapid double-tap does not duplicate component; pause/background cancels drag and returns component to source cell. |
| `CTRL-03` | Drop / merge | Release on target cell | Release mouse; `Enter` drop; `Esc` cancel | Target cell = nearest cell centre within cell bounds; merge valid only if lineage+tier equal | Valid merge: `ANM-BENCH-005..008`, `SFX-BENCH-005..009`, `HAP-002/003`; empty move: `ANM-BENCH-003`, `SFX-BENCH-003`; invalid: `ANM-BENCH-012`, `SFX-BENCH-004` | Dropping on mismatched occupied cell returns component to origin and shows lineage/tier icons; no loss. |
| `CTRL-04` | Assemble a Build Order | Tap the active order card, then tap **Assemble**; or drag the final missing component onto the order card | Click Assemble (`D`/`Enter` on focused card); controller `X` on focused card | 64 dp card target; requires every listed component on bench/tray | `ANM-BENCH-009`, `SFX-BENCH-010`, `HAP-004`, Assembly Bay reveal | Missing/wrong component: card shakes gently, lists missing parts by icon and name, nothing consumed. Double-tap debounced 300 ms and idempotent. |
| `CTRL-05` | Return component to hopper | Drag component onto its Scrap Hopper button, or select and press "Return" | Drag; `R` on focused component; controller `Y` | Hopper button 56 dp; no confirm required | `ANM-BENCH-010`, `SFX-BENCH-011` | Returned components never refund or cost GR; cannot return a component already consumed by an assembled order. |
| `CTRL-06` | Parts Tray store/retrieve | Drag component between bench and tray slot; tap tray slot then bench cell | Drag; focus tray slot + `Enter`; controller `A` | Tray slot 64 dp | `ANM-BENCH-011`, `SFX-BENCH-012/013` | Tray full/bench cell occupied → gentle reject; tray capacity = 3 + Parts Bin tier (max 6). |
| `CTRL-07` | Undo | Tap Undo button | `Ctrl+Z`/`Z`; controller `L1/LB` | 56 dp; 300 ms debounce | `ANM-UI-013`, `SFX-UI-009` | Undo stack holds last 10 bench/tray actions; undo on empty stack disabled; assembled orders/GR not undoable. |
| `CTRL-08` | Echo Hint | Tap conch/bulb button | `H`/`Tab`; controller `R1/RB` | 56 dp; debounce 400 ms | `ANM-UI-025`, `SFX-UI-013` | Always returns one legal step on the bench or names the matching robot ability on a Repair Node; never consumes GR or components. |
| `CTRL-09` | Start Run / Factory Gate | Tap enabled Factory Gate | `Enter` on focused gate; controller `A` | 300 ms confirm beat, then transition starts | `ANM-RUN-001`, `SFX-RUN-001` | Disabled until every Build Order in the chapter is assembled; rapid taps ignored during 900 ms transition. |
| `CTRL-10` | Move Rivet | Tap a node or lane point | Click node; keyboard `←/→` move, `Enter` interact; controller stick/d-pad + `A` | Walk speed 340 px/s at 1920 px reference; node approach offset 120 px | `ANM-RUN-002`, `SFX-RUN-002` | Tapping another node mid-walk retargets cleanly; no hazards, timer or fall state. |
| `CTRL-11` | Use selected robot ability at Repair Node | Tap node in range, then tap "Use {ability}" (or tap matching ability medallion then Use) | `E`/`Enter` in range; controller `A`/`X` | Node target 72 dp + lane proximity 140 px; Use button 64 dp | `ANM-RUN-003/004`, `SFX-RUN-003`, `HAP-002/005` | Wrong selected ability: gentle "That's not the right gift for this job" line, matching medallion pulses, no penalty. Node not next in order shows "Not yet". |
| `CTRL-12` | Select / cycle robot ability | Tap ability medallion in bottom palette (4 visible slots; More opens full palette); tap one to select | `1`-`9`/`0` select unlocked ability; `Tab`/`Q`/`E` cycle; controller LB/RB cycle, hold `Y` radial palette | Each medallion 64 dp; radial items 72 dp; selection persists within the run | `ANM-UI-006`, `SFX-UI-004`, `HAP-001`; selected medallion lifts + shows robot name | Selected ability is shown by icon + robot name + pattern, not colour only; only unlocked abilities are selectable; no cooldowns or charges. |
| `CTRL-13` | Advance / skip story beat | Tap "Continue"; "Skip" | `Space`/`Enter`; controller `A`; hold `Esc` to skip | Tap advance allowed after 200 ms; skip immediate | `ANM-RUN-006`, `SFX-RUN-005`, `SFX-UI-002` | Skip jumps to the beat's end state; skipped beats are marked seen (skipped) in Archives; no reward difference. |
| `CTRL-14` | Pause | Tap Pause | `Esc`/`P`; controller `Menu/Start` | 56 dp | `ANM-UI-019`, `SFX-UI-005` | In bench mode, opens Bench Pause; in run mode, opens Run Pause; focus loss opens Pause automatically and saves. |
| `CTRL-15` | Back / close popup | Tap Back/Close | `Esc`/`Backspace`; controller `B`; Android back | Top popup first; 300 ms debounce | `ANM-SCR-005`, `SFX-UI-002` | Back in bench/run opens Pause, never discards progress; confirm only for Bench Tidy or leaving an unfinished tutorial. |
| `CTRL-16` | Bench Tidy | Pause → Bench Tidy → hold 1.2 s + confirm | Hold `Enter` 1.2 s; controller hold `A` | Hold 1.2 s; confirm dialog | `ANM-UI-027`, `SFX-UI-015` | Bench Tidy clears the bench and Parts Tray only. It never changes assembled orders, Workshop progress, Gears or action count. Golden Bolt is evaluated on total chapter actions; a completed chapter can be replayed from the Work Board to try for Golden Bolt (no duplicate GR). |
| `CTRL-17` | Final choice | Tap FREE / OFF card, then "Make this choice" | `←/→` select, `Enter` confirm; controller d-pad + `A` | Both cards 640×720 px; equal prominence; no pre-selection | `ANM-RUN-010/011`, `SFX-RUN-009/010`, `HAP-006` | Choice cannot be cancelled until one is confirmed; both record completion; replay later allows the other. |
| `CTRL-18` | UI navigation | Tap buttons | Tab/Shift+Tab or arrows; controller d-pad/stick; `Enter`; `Esc` back | 48 dp min; focus ring visible; debounce 300 ms | `ANM-UI-003/004`, `SFX-UI-001/002` | Focus trapped inside modal popups and restored to invoking control on close; no trap outside modals. |

## 3. Rules

### 3.1 Objective, win and lose conditions

- **Chapter objective:** assemble every Build Order on the chapter's Assembly Queue (`ORD-<NN>-<NN>`), then enter the factory wing and complete every ordered Repair Node using the matching robot ability.
- **Win condition (chapter):** `assembledOrders == orders.length` AND `nodesCompleted == nodes.length`. The Shift Report appears once; wrap GR, Golden Bolt GR if earned, Robot Card and Memory Fragment (where authored) are granted once.
- **Win condition (game):** Chapter 10 final choice confirmed (`ENDING-FREE` or `ENDING-OFF`). Both grant the same completion flag and credits.
- **Lose condition:** **none** (`ASM-007`, `DEC-005`). There is no time limit, move limit, life count, damage, enemy, robot death or bench deadlock.
- **Partial success:** assembling a subset of Build Orders is persistent progress; every assembled robot remains in the Workshop. Leaving the chapter after any order keeps it. Golden Bolt is optional mastery feedback, not a partial win.
- **Simultaneous conditions:** a Factory Gate cannot open until every Build Order is assembled; the final Repair Node cannot complete until the Factory Gate has been used. Golden Bolt is evaluated only at chapter close and cannot conflict with another state.

### 3.2 Moves, actions and scoring

- **Action count (`actions`):** increments by 1 on each successful Scrap Hopper spawn and each successful merge. Drops/moves, assembling Build Orders, returns, tray moves, undo, ability use, walking and UI taps do not increment actions. `actionCount` starts at 0 when a chapter attempt begins (first entry or replay of a completed chapter) and is never reduced by Bench Tidy, undo, leaving to the Workshop or re-entering mid-attempt.
- **Golden Bolt threshold:** authored per chapter in `data/levels.json` (`golden_bolt_actions`, = `ceil(1.35 × canonical_min_actions / 5) × 5`). Canonical minimum actions are the sum over every Build Order's required components of `2^tier - 1`; a depth-first canonical replay proves each chapter is solvable in that many actions (`verify_content.py`). Authored thresholds: CH-01 170; CH-02 265; CH-03 285; CH-04..09 265; CH-10 440.
- **Golden Bolt award:** at chapter close, if `actions <= golden_bolt_actions`, grant `+5 GR` once per chapter lifetime and show the Golden Bolt stamp. Boundary example (CH-02, threshold 265): actions 264 or 265 → Golden Bolt; 266 → not earned; at 266 the summary shows the computed difference, "1 action over the Golden Bolt target". The number is computed, never hard-coded.
- **Gears:** +2 per assembled Build Order (49 × 2 = 98 lifetime), wrap bonus 8/10/14 (CH-01 / CH-02..09 / CH-10 = 102 lifetime), Golden Bolt +5 × 10 = 50 lifetime. Lifetime maximum 250 GR; cap 999; starting balance 0. Sources and sinks are owned by `economy.md`.
- **No star rating, no multiplier, no leaderboard.**
- **Ability scope:** an ability unlocked by a chapter's hero Build Order can be used in that chapter's run and all later runs. Repair Nodes never require an ability that is not yet unlocked (validated by `verify_content.py`). Abilities are always available once unlocked; no cooldowns, charges or consumables.

### 3.3 Combo and chain feedback (purely audiovisual)

- **Merge chain:** productive merges within 5 s build a feedback chain: step 1 (Tier 2), step 2 (Tier 3-4), step 3 (Tier 5), step 4 (Tier 6 or robot assembly), step 5 (Factory Gate / major Repair Node change / Shift Report), step 6 (chapter wrap / all-stations milestone / ending). Steps 1-3 reset after 5 s idle, invalid drop, pause or screen change; steps 4-6 are single payoff events, never stacked back-to-back (150-300 ms quiet dip before each).
- **Pitch ladder:** C5, D5, E5 for chain steps 1-3, G5 for assembly, A5 for milestone, C6 for finale (`animation-audio.md`, `reward-map.md`).
- **No combo affects rewards, GR or difficulty.** Chain length never multiplies currency.

### 3.4 State model and transitions

| State ID | State | Entry condition | Exit condition / event | Notes |
|---|---|---|---|---|
| `ST-BOOT` | Boot / load | App launch | Save loaded → `ST-MENU` | Shows splash/loading; failure → friendly error with Retry. |
| `ST-MENU` | Main Menu | Boot complete | Continue/New Game → `ST-WORKSHOP`; Settings/Archives/Credits overlays | Primary button "Continue" if save exists, else "New Game". |
| `ST-WORKSHOP` | Workshop | Enter from menu, credits, station detail, Work Board | Select chapter → `ST-BENCH`; station → `ST-STATION-DETAIL`; Archives → `ST-ARCHIVE` | Five stations interactive; locked stations show unlock text; no timers. |
| `ST-STATION-DETAIL` | Station detail / restore | Select a station in Workshop | Awaken, view, back → `ST-WORKSHOP` | Lists 3 tiers, cost, unlock, effect; restore applies immediately and autosaves. |
| `ST-BENCH` | Assembly Bench | Select an unlocked incomplete chapter, or replay | All orders assembled → Factory Gate enabled; Start Run → `ST-RUN`; Pause → `ST-BENCH-PAUSE` | 5×6 bench, Parts Tray, Scrap Hoppers, Assembly Queue, Workshop preview. |
| `ST-BENCH-PAUSE` | Bench pause/help | Pause/Back/focus loss on bench | Resume → `ST-BENCH`; Help/Tutorial overlay; Bench Tidy (confirmed, bench/tray only) stays in `ST-BENCH` | Autosave on entry; audio ducked. |
| `ST-RUN` | Factory Run | Start Run or Free Roam | All nodes → `ST-FRAGMENT` (if fragment) / `ST-RESULT`; final node CH-10 → `ST-FINAL-CHOICE`; Pause → `ST-RUN-PAUSE` | Walk lane; ordered Repair Nodes; robot ability palette; story beats. |
| `ST-RUN-PAUSE` | Run pause | Pause/Back/focus loss in run | Resume → `ST-RUN`; Exit to Workshop with confirmation (solved nodes saved) | Same audio/save rules. |
| `ST-FRAGMENT` | Memory Fragment viewer | Final node of CH-03, 05, 07, 09 (CH-10 in wrap) | Continue → `ST-RESULT` | Displays `MEM-*` still + caption; skippable; unlocks Archives entry. |
| `ST-RESULT` | Shift Report | Final node completed (non-finale), or ending complete (finale) | Continue → `ST-WORKSHOP` | Shows GR breakdown, Golden Bolt stamp, Robot Card, Memory Fragment, next unlock preview. |
| `ST-FINAL-CHOICE` | Final choice | Spark Link node in CH-10 after final beat | Choose FREE → `ST-ENDING-FREE`; OFF → `ST-ENDING-OFF` | Mandatory, equal-weight; cannot be dismissed without choosing. |
| `ST-ENDING-FREE` / `ST-ENDING-OFF` | Ending epilogue | Final choice selected | Continue → `ST-RESULT` (finale wrap) → `ST-WORKSHOP` post-game | Skippable epilogue; both set `gameCompleted=true` and grant identical completion/rewards. |
| `ST-ARCHIVE` | Archives overlay | From menu/Workshop/wrap | Back → previous | Tabs: Memory Fragments, Robot Cards, Scrap Journal, Robot Gallery, Factory Gallery, Endings (subject to station tiers). |
| `ST-SETTINGS` | Settings overlay | From menu/pause/Workshop | Back → previous | Audio, text size, reduced motion, high contrast, colourblind palette, captions, haptics, dialogue speed, show Golden Bolt target. |
| `ST-ERROR` | Recoverable error popup | Save/load failure, missing content | Retry or Continue offline | Plain-language message; no raw codes; never blocks play if content is intact. |

### 3.5 Edge cases

- **Full bench and full tray:** spawn and tray-store reject gently; Echo Hint and message tell the player to assemble a ready Build Order or return a component to its hopper. Because returning is always allowed, there is no deadlock.
- **Zero actions / zero GR:** Bench Tidy works from any bench state; stations cannot be bought at 0 GR (button disabled with cost).
- **Rapid taps:** all nav/claim/restore/assemble/ability-use buttons debounce ≥300 ms; repeated Assemble taps are idempotent by order ID; repeated hopper taps are processed one at a time at animation end.
- **Invalid drop:** cross-lineage or cross-tier drops onto occupied cells are rejected; component stays at origin; no action count increment; no component loss.
- **Missing/wrong component at Assemble:** order card lists missing parts; nothing consumed; all present components stay where they are.
- **Wrong ability at a Repair Node:** gentle line, matching medallion pulses, no node state change, no penalty. **Node out of order:** gentle "Not yet — the path is not ready." **Same ability used twice:** second use is a harmless sparkle with no state change.
- **Pause/resume/backgrounding:** pause on focus loss, cancel active drag, save, duck audio; resume restores bench, ability selection and node position; no timers exist to punish absence.
- **Rapid back / double confirm:** back closes one layer per press; confirm dialog buttons debounce; Bench Tidy hold cancels if pointer/finger leaves before 1.2 s.
- **Completed chapter re-entry:** Assembly Bench becomes a read-only "Orders Complete" view with Start Run (Free Roam if STA-05 T1) or Replay for Golden Bolt; no duplicate rewards.
- **Chapter 10 before final choice:** if app closes after `ChooseEnding`, save records `pendingEnding`; resume opens at epilogue start, not re-choosing.
- **Node dialogue skipped:** skip jumps to the node's world-change end state; node counts as completed; no reward difference.
- **Missing/corrupt localization string:** show the string key in brackets in dev builds; fallback to English in release; log once.

### 3.6 Restart and quit

- **Bench Tidy** is available from Bench Pause and the Blocked message (hold 1.2 s + confirm); it clears only the bench and Parts Tray. Assembled orders, Workshop progress, GR and action count are unchanged, so it can never farm GR or reset Golden Bolt.
- **Quit to Workshop** from bench/run is always allowed via Pause; progress autosaves on every assembled order and Repair Node. No confirmation needed because nothing is lost; a tooltip states "Progress saved."
- **App quit** saves on pause/background; nothing is lost. A completed chapter can be replayed for Golden Bolt from the Work Board; best badge and +5 GR are stored once.

## 4. Objects, power-ups and obstacles

| Object ID | Name | Category | First chapter | Behaviour and states | Physics values | Counter-play | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Scrap Hopper (3 per chapter: Frame, Parts, Core) | Spawner | `CH-01` | Idle, pressed, spawn, disabled (bench full); unlimited use; belongs to one lineage | N/A — grid/state rules; no collider physics | Return components to hopper; manage bench space | Free, unlimited; spawns Tier-1 only into an empty cell | Competence / autonomy (no resource anxiety) | `ANM-BENCH-001`, `SFX-BENCH-001` |
| `OBJ-002` | Component (Tier 1-6, 30 chains × 6) | Crafting component / order part | `CH-01` | Idle bob, selected, dragged, snapped, merged, consumed by order, tray-stored, returned | N/A — grid/state | Matching lineage + tier; plan tier path; check order requirements | Spawned/merged; no cost; consumed by Build Orders; tray storage | Competence, ownership (Heuristic) | `ANM-BENCH-002..012`; `SFX-BENCH-002..013` |
| `OBJ-003` | Assembly Bench (5×6) | Workspace | `CH-01` | 30 cells; valid-drop highlights, invalid shake, hint path overlay | N/A | Bench-space management | Capacity 30; no expansion | Competence / gentle spatial puzzle | `ANM-BENCH-004`, `ANM-UI-025` |
| `OBJ-004` | Parts Tray | Storage | `CH-01` | 3-6 slots; empty/occupied/selected; store/retrieve | N/A | Keeps key components safe while freeing bench cells | Capacity 3 + Parts Bin tier (max 6) | Autonomy / control | `ANM-BENCH-011`, `SFX-BENCH-012/013` |
| `OBJ-005` | Build Order card | Objective tracker / recipe | `CH-01` | Unassembled (locked future, active, ready), assembling, assembled | N/A | Provide every listed Frame/Parts/Core component; assemble in any order | One completion per `ORD-*`; +2 GR once; creates named robot | Relatedness, competence, goal gradient | `ANM-BENCH-009`, `ANM-BENCH-013`, `SFX-BENCH-010` |
| `OBJ-006` | Workshop awakening preview | Progress visual | `CH-01` | Quiet Bay (0), Waking (1..n-1), Buzzing (n) + per-order robot/workshop overlay | N/A | None needed; purely consequential | Updates on assembly; never resets except full chapter replay display rebuilt from unlocked state | Ownership, reward prediction (Heuristic) | `ANM-SET-001..010`, `ANM-WORKSHOP-001/002` |
| `OBJ-007` | Factory Gate | Gate button | `CH-01` | Locked, filling, open-idle, pressed, transitioning | N/A | Assemble all Build Orders | One transition per entry | Goal gradient + anticipation | `ANM-RUN-001`, `SFX-RUN-001` |
| `OBJ-008` | Repair Node | Run interaction | `CH-01` | Idle shimmer, available, in-range, wrong-ability hint, solved | N/A | Select matching robot ability and use it; authored ability tag | 40 authored nodes; no fail; ordered; wrong ability no penalty | Competence, curiosity, relatedness | `ANM-RUN-003/004`, `SFX-RUN-003` |
| `OBJ-009` | Robot ability palette | Ability HUD | `CH-01` | 4 visible slots + More radial; locked, available, selected, in-use; up to 10 total | N/A | Pick the right robot for the node | Unlimited uses; no cooldown/charge; keyboard 1-9, gamepad LB/RB, touch medallions | Autonomy, competence | `ANM-UI-006`, `ANM-UI-031`, `SFX-UI-004` |
| `OBJ-010` | Story beat card | Dialogue UI | `CH-01` | Enter, reveal, idle, advance, skip, exit | N/A | Continue or Skip | Max two short lines; no choices except `FINAL-CHOICE` | Relatedness, narrative transportation (Heuristic) | `ANM-RUN-006`, `SFX-RUN-005` |
| `OBJ-011` | Memory Fragment | Collectible / story key | `CH-03` (first fragment) | Locked, floating, playing, viewed, archived | N/A | Watch or skip | 5 Fragments (`MEM-01..05`); non-consumable | Curiosity, meaning-making | `ANM-RUN-007`, `SFX-RUN-006` |
| `OBJ-012` | Gear chip | Currency display | `CH-01` | Idle, gain count-up, spend, insufficient | N/A | None — display only | 0..999; earned not bought | Feedback clarity | `ANM-UI-017`, `SFX-UI-010/011` |
| `OBJ-013` | Station restoration card | Upgrade | `ST-WORKSHOP` | Locked (chapter), affordable, unaffordable, restored, max tier | N/A | Spend GR; no timer | 15 tiers; 196 GR total; optional | Ownership, autonomy | `ANM-WORKSHOP-002`, `SFX-WORKSHOP-004` |
| `OBJ-014` | Lucky Keepsake | Collectible | post-stations | Locked (shelf closed), available, bought, viewed | N/A | Spend 6 GR after all stations T3 | 5 items; 30 GR total; cosmetic + vignette | Completion, relatedness | `ANM-WORKSHOP-003`, `SFX-WORKSHOP-005` |
| `OBJ-015` | Final-choice card | Mandatory narrative choice | `CH-10` | Idle, focused, pressed, chosen | N/A | Choose FREE or OFF | One choice per finale attempt; both complete; replayable | Autonomy, relatedness | `ANM-END-004/005`, `SFX-RUN-009/010` |

- **Power-ups:** none. No boosters, extra moves, energy refills, paid hints, repair kits, time skips or consumables exist. `N/A — no power-up system; the design relies on player planning and free assists.`
- **Obstacles:** none that can fail the player. Environmental gates are Repair Nodes that open only with the authored robot ability; there are no enemies, hazards, timers or damage sources.

## 5. Physics and determinism

`N/A — not a physics game; deterministic grid/state rules apply.`

- Bench cells are addressed by stable integer index `row * 5 + col`; components by `(chainId, tier)` and unique instance ID. No Rigidbody, Collider-based gameplay, raycast physics or random outcomes exist.
- Merge validation is a pure function of source cell, target cell and component definitions; order: (1) pick up source, (2) resolve target, (3) if same lineage + tier and tier < 6 → merge into tier+1 at target cell, source emptied; (4) else if target empty → move; (5) else reject and return to source.
- Build Order assembly: (1) sum required components per `(chainId, tier)` from the order's `components` list; (2) check the bench + Parts Tray contain at least those counts for every required component; (3) if not, reject and list missing components, consuming nothing; (4) consume exactly the required components (choosing lowest cell/slot instances deterministically); (5) mark order assembled, create robot, unlock ability if hero order, advance Workshop view; (6) grant +2 GR if first time; (7) autosave. Orders may be assembled in any sequence; the Assembly Queue displays authored order but accepts any unassembled order whose components are present.
- Repair Node resolution: (1) node must be next in order; (2) used ability must equal node's authored `ability` (or node is `NONE` and player interacts manually); (3) mark node complete; (4) apply world-change animation/state; (5) autosave; (6) if final node, route to Memory Fragment/Shift Report or Final Choice.
- No RNG is used by gameplay. Visual particle/spark variation may use a seeded visual-only RNG; it never affects state.
- App background/resume mid-drag: drag cancels and component returns to origin; no half-merge state can persist because a merge commits atomically on release.
- Performance: at most 30 bench components + 6 tray components active; component views pooled by chapter; no active physics bodies.

## 6. Tutorial and onboarding

Tutorial is Chapter 01 "The Smallest Spark": 8 steps, one idea each, no timer, no purchase prompts, skippable from step 2 via Pause/Skip, replayable from Settings → Tutorial and Pause → Help. Returning players with `tutorialComplete=true` skip automatically unless they choose Replay.

| Step | Screen / highlight | Exact prompt (localization key) | One idea taught | Safe practice | Exit condition | Accessibility variants |
|---|---|---|---|---|---|---|
| `TUT-001` | `SCR-BENCH-01` full bench; Sprocket portrait; Assembly Queue highlighted | `tut.01` — "Wake up, Rivet! This factory is full of unfinished robots. Let's build one a friend." | Goal: assemble Build Orders to make robot friends and open the Factory Gate | Tap Continue/Skip | Step seen | Text 150%, captions for Sprocket's beeps, reduced-motion still card, sound-off text, keyboard Enter / controller A. |
| `TUT-002` | Frame Scrap Hopper pulsing with hand tap | `tut.02` — "Tap the Frame Hopper to pull out a Loose Bolt." | Hoppers make Tier-1 components for free | Spawn one Frame component | One Frame component spawned | Hand icon + arrow + pattern; focus lands on Frame Hopper; keyboard Space/Enter. |
| `TUT-003` | Two Tier-1 Frame components; drag path arrow | `tut.03` — "Drag one Loose Bolt onto the other to merge them." | Matching components merge upward | Merge to Tier 2 (undo allowed) | Tier-2 component exists | Highlighted source/target outlines; keyboard pick/drop; controller A focus. |
| `TUT-004` | Patch's Build Order card + Frame/Parts hoppers highlighted | `tut.04` — "Patch's order needs a Utility Frame and a Construction Arm. Same family, same pips — keep merging!" | Build Orders combine several specific components; lineage and tier are the match rules | Build Utility Frame (Frame Tier 5) and Construction Arm (Parts Tier 5) at own pace; hint available | Both components present on bench/tray | Shape icons, pips, text labels; colourblind palette; hint reads name + tier. |
| `TUT-005` | Patch's order card pulsing with Assemble button | `tut.05` — "Add a Memory Spark from the Core Hopper, then tap Assemble to build Patch!" | Assemble consumes every required component and creates a robot friend with an ability | Build Core Tier 4, tap Assemble | `ORD-01-01` assembled; Patch appears; Patch-Up unlocked; Workshop wakes; +2 GR counted | Card labels + icons; GR gain text; reduced-motion static stamp. |
| `TUT-006` | Remaining order cards + Parts Tray highlighted | `tut.06` — "Two more friends to build: Scrap-Sorter and Wire-Caddy. Use the tray and return parts to hoppers whenever you like." | Multiple orders and free bench/tray management | Assemble orders 2 and 3 | Both remaining Build Orders assembled | Same multi-signal prompt variants. |
| `TUT-007` | Factory Gate pulsing | `tut.07` — "The Factory Gate is open! Select Patch and start the run." | All orders assembled → Factory Gate opens into the factory wing | Tap Start Run and enter the Test Bay | `ST-RUN` entered; Patch medallion visible and selected | Button reads "Start Run"; Enter/A; captions; no timer. |
| `TUT-008` | First Repair Node glowing; Patch medallion highlighted | `tut.08` — "Every robot has a gift. When a node shows Patch's icon, select Patch and use Patch-Up!" | Robot abilities solve Repair Nodes and change the factory; wrong ability is safe | Walk to node 1 and use Patch-Up | First Repair Node solved; `tutorialComplete=true` saved; run continues normally | Node shows catwalk/patch icon + label; keyboard `1` selects Patch, `Enter` uses; controller LB/RB + A; touch medallion; reduced motion static highlight. |

**Tutorial exit criteria:** `tutorialComplete=true` set when node 1 of CH-01 is solved; skip also sets `tutorialSkipped=true` and `tutorialComplete=true` so replay is optional. Wrong input triggers a gentle nudge: target pulses and the hint line repeats once; no failure sound, no scolding. Returning players can skip the whole tutorial from step 1 via a "Skip tutorial" button in the first card.

## 7. Hints, undo and assist

- **Echo Hint button:** Conch/bulb "Echo Hint" on the bench and run HUD (`SCR-BENCH-01`, `SCR-RUN-01`, top-right, 56 dp). Always enabled unless the chapter's orders are complete and no run is active. Free and unlimited; no ad/IAP hook exists.
- **Bench hint solver (`RAM-HINT-SOLVER`):** computes a legal next action from the live bench, tray and remaining Build Orders:
  1. If any unassembled Build Order has every required component present on the bench or tray → highlight "Assemble {robot}".
  2. Else choose the earliest unassembled Build Order `O` and find its missing required components (counting duplicates). Pick the highest-tier missing component (tie-break: Frame, Parts, Core; then lowest chain index).
  3. If the bench/tray holds two same-lineage same-tier components on the path toward that requirement (tier ≤ target), highlight the pair that produces the highest tier ≤ target.
  4. Else if one matching component on the path is already held and there is an empty cell, highlight its Scrap Hopper and say "Spawn another {lineage} component to match your {name}".
  5. Else highlight the Scrap Hopper for that lineage and say "Spawn {Tier-1 name}".
  6. If bench and tray are completely full and no merge/assemble is possible, highlight Return-to-Hopper on the lowest-tier component not required by any unassembled order (or the most irrelevant extra) and say "Return a component to its hopper to make room".
- **Run hint:** at a Repair Node, Echo Hint reads the authored `ability` tag and shows "This node needs {ability name} — {robot}'s gift. Select {robot} and use {ability}." If the player has not selected that robot, the matching medallion pulses gently after 5 s idle; no penalty for a wrong ability.
- **Assist:** after 3 invalid drops in one chapter, the Echo Hint button pulses once and a one-time line appears: "Stuck? Echo Hint is always free." After 2 wrong ability uses at one node, the prompt becomes explicit ("Select {robot} then press Use"). After 2 Bench Tidies in the same chapter, Pause offers "Show me a sample merge path" (short text/graphic example, no state change). Assist never changes difficulty or rewards; no purchases or ads.
- **Undo:** holds the last 10 bench/tray actions (spawn, merge, move, tray store/retrieve, return). Undo restores the exact previous bench/tray snapshot and action count; it does not undo assembled orders, GR grants, abilities or run nodes. Undo is free and unlimited within the 10-step stack. Undo button shows count badge `Undo (n)` or is disabled at 0.
- **No paid hints, no rewarded hints, no hint currency.**

## 8. Failure and recovery

- **No fail screen exists.** The closest states are "Blocked bench" (full bench/tray with no legal merge/assembly), "Out of empty cells", "Missing parts on an order", "Wrong ability" and "Voluntary Bench Tidy". Recovery rules:
  - Full bench: primary action is **Return a component to its hopper** (free), secondary **Assemble** if any order is ready, tertiary **Echo Hint**. The message is neutral: "The Assembly Bench is full. Return a part to its hopper or assemble a ready friend." No timer, no purchase prompt.
  - Full bench and full tray: Return-to-hopper still available on any bench or tray component; cannot deadlock.
  - Missing parts at Assemble: order card lists the missing parts with icons/names; nothing consumed; no penalty.
  - Wrong ability at node: "That's not the right gift for this job. {node name} is asking for {ability}." The matching medallion pulses; no GR, component or node state lost.
  - Bench Tidy: confirmation dialog with primary **Keep Playing**, secondary **Bench Tidy**; target <1 s from confirm to playable bench (`ASM`; measured in prototype). It clears bench/tray only.
  - If hint latency exceeds 250 ms, show a small spinner and disable the button until resolved; if solver throws, fall back to the deterministic earliest order's hopper highlight.
- No failure copy uses shame ("You failed", "You let them down" is forbidden). No near-miss chance messaging exists because outcomes are deterministic and skill-based.
- **Chapter replay after completion:** no reward duplication; if a player wants to improve Golden Bolt, they can replay the bench from the Work Board and their best badge is retained.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced chapter | Mastery arc | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Scrap Hopper Spawn & Bench Management | Tap hopper → Tier-1 component into an empty cell; 5×6 bench; tray 3+ slots; return-to-hopper free; no cost/limit. | `CH-01` | First: spawn one component. Practice: keep bench organized for Tier 5-6. Expert: pre-build future order parts, use tray and returns to keep space. | Competence, autonomy (Research: self-determination); low-friction repeated action (Heuristic). | Bench clutter could frustrate → 30 cells, free return, hint and tray; prototype checks time-to-first-merge. |
| `MECH-002` | Matching Merge (3 lineages × 6 tiers) | Two same-lineage, same-tier components merge to tier+1 at target cell; tier 6 is max; 30 authored chains, 180 components. | `CH-01` | First: merge two Tier-1s. Practice: plan Tier 5-6 chains with limited space. Expert: optimize action count for Golden Bolt without wasted spawns. | Competence, ownership (Research: self-determination; Heuristic: clear rule + visible transformation). | 180 component names could overwhelm → only 3 lineages/chapter shown; tier pips, lineage icons; Blueprint Codex reveals full names. |
| `MECH-003` | Build Orders & Assembly Bay | Each Build Order lists 2-3 exact Frame/Parts/Core components and a named robot. Assemble consumes all required components, creates the robot, advances the Workshop, unlocks the hero ability, grants +2 GR once; Factory Gate opens when all orders are assembled. | `CH-01` | First: assemble Patch (3 parts). Practice: sequence 5 orders and use the tray. Expert: pre-build future order parts and hit Golden Bolt. | Relatedness, competence, ownership (Research: self-determination; Limited/Heuristic: ownership, goal gradient). | If robots feel like generic outputs, the fantasy fails → each order has a name, portrait, quirk and first line; hero order unlocks a real ability; prototype measures robot recall. |
| `MECH-004` | Factory Gate & Robot-Gated Repair Nodes | Factory Gate enabled only on all orders assembled; camera pushes into the 2.5D factory wing; ordered Repair Nodes require the authored robot ability (or `NONE` manual interaction); wrong ability is safe; final node closes chapter. | `CH-01` | First: select Patch's Patch-Up at the broken catwalk. Practice: match the node icon to the right robot. Expert: chain abilities across later wings using earlier friends. | Curiosity, competence, relatedness, narrative transportation (Heuristic). | Could feel like guess-the-button → node shows ability icon + robot name, medallion pulses after 5 s idle, wrong use gives explicit hint; prototype measures ability/world-change recall. |
| `MECH-005` | Robot Ability Palette | Up to 10 unlocked abilities (1 per chapter); 4 visible slots + More radial; touch medallions, keyboard 1-9/Tab/Q/E, gamepad LB/RB; unlimited uses; no cooldowns. | `CH-01` | First: tap Patch's medallion. Practice: switch between Patch-Up, Sky Scout, Machine Whisper. Expert: use a growing roster without opening More. | Autonomy, competence (Research: self-determination). | 10 abilities could crowd mobile HUD → 4 visible slots with paging, icons + names, recap in Pause; all selection methods available. |
| `MECH-006` | Memory Fragments & Story Beats | Final node of a chapter triggers a short Memory Fragment (`MEM-*`) revealing Rivet's hidden past; beats are ≤2 lines and skippable. | `CH-01` (first beats; `MEM-01` at `CH-03`) | First: watch a beat. Practice: read/skip freely. Expert: notice links across Fragments. | Curiosity, relatedness, meaning-making (Limited/Heuristic: narrative transportation). | Could become "click through text" → every node changes the factory; Fragments are emotional payoffs, not lore dumps. |
| `MECH-007` | Golden Bolt Rating | Optional mastery rating at chapter close if actions ≤ authored threshold; +5 GR once; never gates content. | `CH-01` (first shown at Shift Report) | First: notice the badge. Practice: reduce wasted spawns/moves. Expert: earn Golden Bolt on Hard/Challenge chapters. | Competence, autonomy (Research: self-determination; Heuristic: optional mastery goal). | Could feel like punishment → framed as Rivet's handmade badge, never "failed", no lost rewards, hints/undo don't count as actions. |
| `MECH-008` | Workshop Stations & Keepsakes | Spend Gears on 15 station tiers across 5 stations; unlocks optional QoL/archive effects and visible station awakening; keepsakes after all stations T3. | `ST-WORKSHOP` after `CH-01` | First: restore Memory Alcove T1. Practice: choose station order and see effects. Expert: complete all stations and keepsakes. | Ownership, autonomy, completion (Research: self-determination; Heuristic: ownership). | Could feel like a sink or forced → every station effect optional; no effect required to finish; baseline income funds stations; rooms visibly change. |
| `MECH-009` | Final Choice & Ending Replay | After Spark Link node, mandatory equal-weight choice FREE or OFF; both complete epilogues; first completion unlocks CH-10 replay and both endings in Archives after STA-01 T3. | `CH-10` | First: choose one. Practice: replay CH-10 later for the other ending. Expert: view both epilogues and post-game Workshop details. | Autonomy, relatedness, closure (Research: self-determination; Heuristic: peak-end). | Players may feel one ending is "wrong" or that OFF harms robots → both endings explicitly show every robot alive and free, no death/monster framing (`RSK-010`). |
| `MECH-010` | Echo Hint / Undo / Assist | Free unlimited Echo Hint (bench + node hint), 10-step Undo, gentle nudge after 3 invalid drops/2 wrong abilities/2 Bench Tidies; no purchase hooks. | `CH-01` | First: use hint once. Practice: use undo for bench planning. Expert: rarely need either. | Competence, autonomy, calm (Research: self-determination; Heuristic: scaffolding). | Hint could become a crutch → still teaches via highlighting a legal next step or naming the robot/ability; solution ownership stays with player. |

## 10. Prototype acceptance criteria

- [x] Core mechanic can be explained simply and played in the prototype: spawn → merge → assemble a multi-part Build Order → Factory Gate → select robot → use ability at node → Memory Fragment stub → Shift Report.
- [x] Player goal, rules, feedback and consequence are documented; CH-02 prototype tests them with 5 players.
- [x] Win/fail/retry/pause/exit paths are specified; no fail state by design; Bench Tidy/Pause/Exit/Free Roam tested.
- [x] The one thing that must be fun (assemble-a-friend → use-their-gift payoff) is the first thing tested in the prototype.
- [x] Every mechanic has a Psych Rationale and edge cases recorded.
- [x] No unsupported feature included only because it is common in the genre: no energy, lives, ads, boosters, timers, gacha, paid hints, robot hunger/decay or leaderboards.
- [ ] Prototype gate passes per `references/quality-gates-and-validation.md` — **not yet tested** (`HOLD`, `OQ-004`).

## Compliance note
This file satisfies `modules/mechanics-and-interaction.md`: core loop and layers, controls (`CTRL-01..18`), rules and exact thresholds, state model (`ST-*`), objects (`OBJ-001..015`), determinism (`N/A — grid/state rules plus authored ability tags`), tutorial (`TUT-001..008`), hints/undo/assist, failure/recovery (no fail state), mechanics with Psych Rationale (`MECH-001..010`) and prototype acceptance criteria. Numeric values are `ASM` starting values unless produced by `verify_content.py` / `simulate_economy.py`; real-build verification is tracked in `test-notes.md` and is not claimed.
