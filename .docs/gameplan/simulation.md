# Assembly, Order and Ability-Gate Simulation

Owner of the light deterministic system model that connects the Assembly Bench, multi-component Build Orders, Factory Gate, robot abilities, Repair Nodes, Workshop stations, keepsakes and save/continue. Core bench rules live in `mechanics.md`; currency balance lives in `economy.md`; chapter/ability data lives in `levels.md`; this file defines the state model, update order, invariants and validation scenarios.

## 1. System boundary and intended fidelity

- **Player-facing questions the system answers:** "What has to be true for this Build Order to become a robot friend, for this robot's ability to be available, for the Factory Gate to open, for this Repair Node to wake, and for my Workshop to change?"
- **Included:** chapter progress state (Assembly Bench, Parts Tray, assembled Build Orders, action count, Golden Bolt, Factory Gate, entered-run flag, ordered Repair Nodes, selected robot ability), ability/robot-card unlock sets, Memory Fragment flags, wallet and idempotent ledger, station tiers/effects, keepsake ownership, ending state, save/load and resume.
- **Excluded:** physics, pathfinding, enemy AI, real-time simulation, calendars, timers, robot maintenance/decay, weather, economy inflation, production queues with durations. Workshop stations are authored progression nodes, not a live factory-management sim.
- **Fidelity target:** exact deterministic state transitions for authored data; no hidden variables affecting player outcomes. Any value the player needs (GR, orders, components, station tier, cost, node requirement, unlocked robots) is visible before the player commits.
- **Why this model exists:** the design promise is "assemble a friend → use their gift to help others". Multi-component Build Orders are the one new deterministic rule over a simple merge bench; an explicit model keeps component consumption, order completion and ability unlock order testable without adding robot-neglect or tycoon complexity that would conflict with the care tone.

## 2. Entities, state variables and units

| Entity ID | Entity | Fields (type, range, unit) | Invariants |
|---|---|---|---|
| `SIM-WORKSHOP` | Workshop profile | `schemaVersion` (string), `gr` (int 0..999), `ownedStations` (map `STA-*` → 0..3), `keepsakes` (set `KEEP-01..05`), `abilitiesUnlocked` (set `ABL-01..10`), `robotCards` (set `SPC-01..10`), `fragmentsViewed` (set `MEM-01..05`), `grantedKeys` (set), `endingChosen` (`FREE`/`OFF`/unset), `endingSeenFREE` (bool), `endingSeenOFF` (bool), `gameCompleted` (bool), `tutorialComplete` (bool) | `gr` never negative; station tier ≤3; keepsake requires all stations T3; ability unlocked only by its authored chapter's hero order assembly; `gameCompleted` implies an ending chosen. |
| `SIM-CHAPTER` | Chapter progress | `chapterId` (`CH-01..10`), `unlocked` (bool), `completed` (bool), `bestGoldenBolt` (bool), `actionCount` (int ≥0), `bench` (30 cell map `cell→componentInstance`), `tray` (list of 3-6 `componentInstance`), `ordersAssembled` (set `ORD-*`), `factoryGateOpen` (derived), `nodesCompleted` (set `NODE-*`), `runEntered` (bool), `selectedAbility` (`ABL-*` or unset), `pendingEnding` (`FREE`/`OFF`/unset) | One component per cell/tray slot; assembled orders ⊆ chapter orders; `actionCount` starts at 0 on first entry/completed replay and is never reduced by Bench Tidy/undo/leave-and-return; `completed` set once; nodes complete only in order. |
| `SIM-COMPONENT` | Component instance | `instanceId` (int), `chainId` (`CHN-NN-X`), `tier` (1..6), `location` (`bench:<cell>` / `tray:<slot>` / `consumed` / `removed`) | Chain active in owning chapter; tier 1..6; immutable except location/replacement by merge; globally unique component names at content level. |
| `SIM-ORDER` | Build Order state | `orderId` (`ORD-*`), `robot` (name), `components[]` (chain, tier, required count), `assembled` (bool), `hero` (bool), `unlocksAbility` (`ABL-*` or empty) | `components` length 2-3; each required component exists in an active chapter chain; exactly one hero order per chapter (first) unlocking that chapter's ability; assembled only once. |
| `SIM-RUN` | Factory-run state | `chapterId`, `nextNodeIndex` (1..5), `nodeStatus` (idle/available/in-range/solved), `selectedAbility` (`ABL-*`), `worldChangedMask` (bitmask of solved nodes) | Next node is first unsolved in authored order; required ability equals node's `ability` tag (or node is `NONE`); required ability must be unlocked; wrong ability never changes state. |
| `SIM-STATION` | Station tier node | `stationId`, `tier` (1..3), `cost` (GR), `unlockAfter` (`CH-*`), `effectId` (enum) | Cost/unlock match `data/economy.json`; cannot buy tier n+1 before tier n and unlock chapter; purchase one-way. |
| `SIM-WORKSHOPVIEW` | Workshop/order presentation state | `chapterId`, `ordersAssembled` (0..n), `stage` (`Quiet` 0, `Waking` 1..n-1, `Buzzing` n), `robotsCreated` (set), `releasedPieces` (set) | Derived only from assembled orders; never ahead/behind; visible art matches `AST-SET-*` stage. |
| `SIM-LEDGER` | Economy ledger | `grants[]` (key, amount, chapter), `spends[]` (key, amount, node), `gr` (int) | Each grant key once; each sink key once per purchased node; sum(grants) − sum(spends) = `gr`; 0 ≤ `gr` ≤ 999. |

Units: GR is an integer "gear"; actions are integer counts of hopper spawns + merges; node index is an integer 1..5; ability IDs are stable enum strings `ABL-01..10`; time is real seconds for animation only and never affects state.

## 3. Inputs, outputs, constraints and invariants

### 3.1 Inputs (player commands; each is an explicit command with a precondition)

| Command ID | Input | Preconditions | Effect | Failure behaviour |
|---|---|---|---|---|
| `CMD-01` | `Spawn(chainId)` | Chapter active; hopper exists for lineage; chapter not in read-only completed view; empty bench cell exists | Create Tier-1 component in lowest-index empty cell; `actionCount += 1`; append undo snapshot | Bench full → reject with "No room" message; no state change; no action increment. |
| `CMD-02` | `Drop(from, to)` | Source holds a component; target is a bench cell, tray slot or hopper | Resolve merge/move/return per `mechanics.md` §5; update undo stack for bench/tray moves and merges | Invalid target → reject; source unchanged; no action increment. |
| `CMD-03` | `Undo()` | Undo stack non-empty | Pop last bench/tray snapshot; restore `actionCount` to snapshot value; no GR/order rollback | Empty stack → button disabled; no change. |
| `CMD-04` | `AssembleOrder(orderId)` | Order belongs to chapter; not yet assembled; bench+tray contain at least the required count of every listed `(chainId, tier)` | Consume exactly the required components (lowest cell then lowest tray slot deterministically); mark order assembled; create robot; unlock ability if hero; advance Workshop view; grant +2 GR once; autosave | Any required component missing → reject and return the list of missing components; nothing consumed; no state change. |
| `CMD-05` | `StartRun()` | All chapter orders assembled; chapter not yet in run (or Free Roam unlocked and completed) | `runEntered=true`; load zone at first pending node (or Free Roam entry); select chapter's new ability if available | Gate not open → command not offered; no event. |
| `CMD-06` | `UseAbility(nodeId, abilityId)` | Run active; nodeId is next in order; `abilityId` is unlocked; Rivet is in range | If node.ability == `NONE` or `abilityId` == node.ability → mark node complete, apply world change, autosave; else → gentle hint event with required ability | Wrong ability → no node state change, matching medallion pulse, explicit hint; out-of-order → "Not yet"; no penalty. |
| `CMD-07` | `BuyStationTier(stationId)` | Next tier exists; previous tiers owned; unlock chapter completed; `gr >= cost`; content valid | Deduct GR; set owned tier; add ledger spend; apply effect flag; autosave | Any precondition false → disabled/reject; no state change. |
| `CMD-08` | `BuyKeepsake(keepsakeId)` | All 5 stations tier 3; keepsake not owned; `gr >= 6` | Deduct 6 GR; add keepsake; record vignette seen; autosave | Shelf closed/insufficient → disabled; no state change. |
| `CMD-09` | `ChooseEnding(endingId)` | Chapter 10 at `ST-FINAL-CHOICE`; ending ∈ {FREE, OFF}; no pending ending unresolved | Set `endingChosen`, `pendingEnding`, `endingSeen[endingId]`, completion/robot-card/fragment flags; play matching epilogue | Invalid ID → reject; no completion flag set. |
| `CMD-10` | `BenchTidy()` | Bench mode (not read-only completed view); confirmation hold completed | Clear the 30 bench cells and every tray slot; keep assembled orders, Workshop view, GR, actions and bestGoldenBolt unchanged; autosave | Completed/read-only → hidden; no GR returned; cannot reduce action count. |
| `CMD-11` | `SelectAbility(abilityId)` | Run active; ability is unlocked | Set `selectedAbility`; update palette highlight/name | Locked/unknown ability → no selection; disabled medallion shows unlock chapter. |
| `CMD-12` | `SetSetting(key, value)` | Setting key allowed; value in allowed range | Update in-memory settings; save debounced ≤250 ms | Invalid value → ignore and keep previous. |

### 3.2 Outputs (observable state)

`BenchChanged(cells, tray)`, `WorkshopViewChanged(chapter, ordersAssembled, stage)`, `OrderAssembled(orderId, robot, rewardGr)`, `AbilityUnlocked(ablId, robot)`, `RobotCardEarned(spcId)`, `FactoryGateOpened(chapterId)`, `NodeSolved(nodeId, worldChange)`, `RunHint(nodeId, requiredAbilityId)`, `MemoryFragmentUnlocked(memId)`, `WalletChanged(gr, delta, reason)`, `StationTierChanged(stationId, tier, effect)`, `ChapterCompleted(chapterId, wrapGr, goldenBolt, robotCard)`, `SaveCommitted(version)`, `EndingChosen(endingId)`.

### 3.3 Invariants (checked in tests and at load)

1. `CONS-COMPONENT`: a component is in at most one place (bench cell, tray slot, consumed, removed); merging consumes two and creates one, so Tier-n mass is conserved (Tier n = 2^(n-1) Tier-1 units) except on assembly/return, which remove exactly the required/returned components.
2. `CONS-ACTION`: `actionCount` increments exactly once per successful `CMD-01` and per successful merge; never on moves, assemblies, returns, ability use, undo or UI actions; undo restores the snapshot count; only a fresh chapter attempt or completed-chapter replay starts it at 0.
3. `CONS-ORDER`: `ordersAssembled` ⊆ chapter orders; each order assembled once; assembling consumes exactly the multiset of `(chainId, tier)` required by `SIM-ORDER.components`; `ordersAssembled` count matches `SIM-WORKSHOPVIEW`; Factory Gate open iff `ordersAssembled` == all chapter orders.
4. `CONS-ABILITY`: `ABL-01..10` unlock exactly once, tied to assembling their authored chapter's hero Build Order; an ability is never available before its hero order is assembled; `UseAbility` never succeeds with a locked ability; every node's `ability` is unlocked by the chapter in which it appears.
5. `CONS-NODE`: nodes complete only in authored order; a node marks complete only when `node.ability == NONE` or the used ability equals `node.ability`; chapter `completed` iff all orders assembled and all nodes solved.
6. `CONS-GR`: `gr = sum(grants) − sum(spends)`; 0 ≤ gr ≤ 999; every grant/spend key unique; no negative balance.
7. `CONS-STATION`: station tier ∈ 0..3; next purchase requires previous tier and unlock chapter; keepsake purchase requires all stations 3; effects are boolean flags derived from owned tiers.
8. `CONS-END`: `gameCompleted` iff an ending is chosen; both endings set identical completion, rewards, Robot Card `SPC-10` and Memory Fragment `MEM-05`; later replay changes only `endingSeen`/`endingChosenView`, not first `endingChosen` or GR.
9. `CONS-DATA`: every active chapter has 3 chains × 6 tiers, orders reference existing chain/tier components with 2-3 requirements, node abilities exist and are unlocked in time, each chapter's new ability is used in its own run, station/keepsake IDs exist.

## 4. Time model and update order

- **Time model:** event-driven, turn-based at the command level. Only animation, idle bob, sparks, ambient layers and audio fades run on real time; they never change simulation state. No resource accumulates with time; there are no cooldowns, ticks, schedules, robot maintenance or offline deltas.
- **Command update order (single-threaded main thread, deterministic):**
  1. Debounce/UI gate (≥300 ms navigation; drag release event).
  2. Validate command preconditions against current state (pure function).
  3. Apply state mutation atomically (bench/tray/wallet/order/ability/node as applicable).
  4. Append idempotency key to `grantedKeys`/`spentKeys` and update ledger.
  5. Persist via atomic save (write temp → flush/close → replace → rotate backup), debounced no more than 50 ms after the mutation; UI never depends on save success before showing local state, but a save failure raises `ST-ERROR` with Retry.
  6. Emit output/event(s) and start presentation animations/audio (fire-and-forget; cannot fail state).
- **Tie-breaks:** spawn cell = lowest row-major free cell; merge result cell = target cell; assembly consumes required components from lowest bench cell index first, then lowest tray slot; hint tie-break = highest missing tier first, then lineage order Frame→Parts→Core, then lowest chain index; station purchase ordering in simulator = cheapest first, then station ID, then tier; ability palette order = `ABL-01..10`; node order = authored order.
- **Determinism:** no gameplay RNG; the only optional RNG is visual-only spark variation with a separate seed and no effect on state. Replaying the same command sequence from the same save produces identical state and GR. `tools/verify_content.py` replays the canonical sequence for every chapter and confirms exact `min_actions`, 0 leftover components and max bench use 6.

## 5. Resource flows, bottlenecks and feedback loops

```text
Scrap Hopper (unlimited) → Tier-1 components → merges consume 2 → Tier n+1
                                         ↓ Build Order needs 2-3 exact components
                  collect required components on bench/tray → Assemble → robot friend
                                         ↓
                         +2 GR (once) + ability unlock (hero order) + Workshop waking
                                         ↓ all orders assembled
                  Factory Gate → Start Run → Repair Nodes (select robot, use ability)
                                         ↓ final node
            Memory Fragment + wrap GR (10/8/14) + Robot Card + Golden Bolt +5 GR (optional)
                                         ↓
             Station tiers (196 GR) / Keepsakes (30 GR, after stations T3)
                                         ↓
                optional QoL/archive effects + visible Workshop restoration
```

- **Sources:** unlimited hopper spawns (components, not GR); GR only from Build Orders, wrap, Golden Bolt. **Sinks:** GR only stations and keepsakes; components only order assembly, merge consumption, return-to-hopper. No other source/sink exists.
- **Bottlenecks:** player time and bench space (30 cells); the highest-cost steps are Tier 5-6 merges (31-63 actions); multi-part orders require holding or re-building several components; the Factory Gate and Repair Nodes are pacing gates. Repair Nodes require selecting the right robot but have no mechanical failure or cost. No artificial resource bottleneck exists (no energy, timer, lives or wait timers).
- **Runaway growth / dead states:** none possible: GR lifetime bounded at 250; components conserved; bench full always recoverable via return-to-hopper; chapters unlock in order; abilities unlock in order; completed chapters have no duplicate rewards; every node's ability is guaranteed unlocked before use (validator).
- **Feedback loops:** positive ownership loop (component → order → robot friend → run → ability changes factory → Memory Fragment → GR → station awakened → Workshop grows); negative loops are absent by design (no punishment, decay, neglect or inflation).

## 6. Agent decision rules and failure behaviour

- **Agents / NPC AI:** `N/A — no simulation agents; robot friends and MOTHER are authored dialogue/ability participants with fixed node order.` Echo Hint is a deterministic planning helper (rules in `mechanics.md` §7), not an AI agent.
- **Failure behaviour:**
  - Missing components at assembly: order card lists each missing part with icon/name; nothing consumed; components stay where they are.
  - Wrong ability at node: no state change; matching medallion pulses after 5 s; explicit hint line names required ability and robot; after 2 wrong uses the prompt becomes step-by-step.
  - Out-of-order node: gentle "Not yet — the path is not ready"; no state change.
  - Save write fails (storage full/permission): keep in-memory state, show plain-language `ST-ERROR` with Retry and Continue; never claim saved; next successful command retries save.
  - Save corrupt on load: load backup; if backup corrupt, offer New Game while preserving backup files for support.
  - Missing zone/ability content bundle: friendly content-unavailable message with Retry (Addressables) before entering; never enter a half-loaded zone.
  - Solver failure or timeout >250 ms: fall back to highlighting the earliest order's hopper; run hint falls back to authored ability name; log sanitized error; never block input.
  - Out-of-memory warning: unload cached chapter bench atlases/VFX first; keep active state; show no modal unless OS requires.
  - Station purchase animation interrupted: purchase committed before animation; resume shows owned tier without second charge.
  - Final choice interrupted after `pendingEnding` saved: resume at epilogue start; choice never re-offered or lost.

## 7. Player controls and observability

- **Observable:** GR chip (exact value, gain/spend count-up), Assembly Queue progress (`n / m` orders, each with robot name and required component icons/names), Workshop preview stage, bench/tray contents, station cards (cost, unlock chapter, effect, owned tier), Lucky Shelf (locked reason or cost), Work Board statuses (locked/available/completed/Golden Bolt/new robot), action count and Golden Bolt target in Pause/Bench footer, ability palette (unlocked/selected/locked, robot names, icons, patterns), node required ability icon/robot name prompt, Echo Hint text.
- **Hidden state:** none that affects outcomes. Internal `grantedKeys`, `pendingEnding` and undo snapshots are not shown but are reflected in visible values (GR, orders, epilogue resume).
- **Cancel/back:** any bench drag can be cancelled; any popup closes via Back; Pause/Esc always opens pause on bench and in runs; no command executes during transition.

## 8. Tuning parameters and calibration

| Parameter | Starting value | Calibration method | Owner |
|---|---|---|---|
| Bench size / tray slots | 5×6 (30 cells); 3 → 6 | Prototype playtest full-bench/return frequency; `ASM-013` | Game designer |
| Lineages per chapter / tiers | 3 (Frame/Parts/Core) / 6 | Content validator + playtest fatigue; `DEC-004` | Game designer |
| Order component mix | 2-3 components per order; 3/5/6 orders | Playtest bench-phase time (≤15 min target for CH-02); `ASM-005`, `ASM-022` | Game designer |
| Golden Bolt factor | 1.35× canonical, rounded to 5 | Prototype badge rate; target 25-45% of testers earn it on CH-02 without retry; `ASM-006` | Game designer |
| GR amounts | +2 order, 8/10/14 wrap, +5 Golden Bolt | Simulator + playtest station purchase timing; `ASM-014` | Economy designer |
| Station costs | 196 GR total | Simulator zero softlock + all stations done by finale; `economy.md` | Economy designer |
| Keepsake cost / timing | 6 GR, after all stations T3 | Simulator + playtest desire; `economy.json` | Economy designer |
| Ability palette | 4 visible slots + More; 10 total | Playtest: ability found ≤3 s on touch and ≤2 actions on gamepad; adjust slots if crowded | UI/UX designer |
| Repair Node idle hint | 5 s | Prototype observation: stuck time before hint; `RSK-012` | Game designer |
| Hopper spawn animation | ≤250 ms to component ready | Device performance + playtest feel; `animation-audio.md` | Tech/UX |
| Hint latency | ≤16 ms target; 250 ms UI cap | Microbenchmark; `ASM-020` | Technical lead |

## 9. Save/load and simulation continuation

- **Saved state:** full `SIM-WORKSHOP` (GR, stations, keepsakes, abilities, robot cards, fragments, granted keys, ending flags, tutorial), every unlocked/in-progress/completed `SIM-CHAPTER` (bench/tray components by instance, assembled orders, nodes, actionCount, bestGoldenBolt, runEntered, selectedAbility, pendingEnding), settings and tutorial flags. Completed chapters need only a compact summary plus bestGoldenBolt; bench/tray need not persist after completion.
- **When saved:** after every assembled Build Order, Repair Node completion, station purchase, keepsake purchase, chapter completion, ending choice, setting change; on Pause and app background/focus loss; debounce 250 ms for setting changes.
- **Format and version:** JSON with `schemaVersion: "ram-save/1"`; atomic write with a temporary file then replace; keep one backup (`save.bak`); on load validate version, migration chain, and invariants. Invalid values (negative GR, unknown ID, duplicate grant keys, node solved with locked ability, order marked assembled without consuming parts) are clamped/repaired from backup and logged without PII.
- **Interruption cases:** mid-animation → last committed command persists; mid-drag → drag cancels and component stays at origin; mid-transition to run → `runEntered` saved at Start Run commit so resume is at first pending node; mid-node world change → node and world state saved together; mid-epilogue → `pendingEnding` resumes epilogue start. There are no mid-tick values because there are no ticks or offline time.
- **Reinstall/offline:** local-only; uninstalling removes save; platform automatic backup may restore it depending on OS settings (`OQ-013`). No account, cloud sync or server exists.

## 10. Validation scenarios

| Scenario ID | Scenario | Input / setup | Expected range / result | Failure signal | Evidence |
|---|---|---|---|---|---|
| `SIM-SCN-01` | Baseline ledger, no Golden Bolt | Simulate 10,000 sessions across 4 cohorts; stations-first policy | 0 negative, 0 softlocks, 0 duplicates; all 15 station tiers owned in 10,000/10,000; max leftover 24 GR | Any negative, unfinished station set, duplicate key | `simulate_economy.py` PASS (seed 20261231) |
| `SIM-SCN-02` | Canonical chapter completion replay | Depth-first plan for all 10 chapters, 49 Build Orders / 116 component requirements | Replay actions = canonical min (2,028 total); 0 leftover components; max bench occupancy 6 ≤ 30; ability tags valid and unlocked | Action mismatch, leftover component, bench >30, locked ability used, component mismatch | `verify_content.py` PASS |
| `SIM-SCN-03` | Ability-gate correctness | For each of 40 Repair Nodes: use every other unlocked ability (wrong) then required ability | Wrong ability never completes node; required ability always completes; node order enforced; chapter's new ability used in its own run | Node completes with wrong ability; node stuck with correct ability; locked ability accepted | `TC-ABL-002/003` (to execute on build) |
| `SIM-SCN-04` | Order assembly and interruption | Assemble CH-02 order with exact parts; attempt with one missing part; save mid-chapter, kill app after order assembly, during run and after CH-10 choice | Missing part rejected with list, nothing consumed; exact assembly consumes only required parts and grants +2 GR once; resume restores bench/orders/nodes; epilogue resumes without re-choice | Wrong part consumed, partial assembly, repeated +2 GR, re-choice required, progress reset | `TC-GP-007/017`, `TC-SAV-001..005` (to execute on build) |
| `SIM-SCN-05` | Edge/lock states | Fill 30 cells; fill tray; attempt spawn/tray-store; return one component; attempt buy without GR; attempt keepsake before stations T3; tampered/clock-shifted save | Spawn/tray-store rejected gently; return frees cell; no negative GR; shelf stays locked; hint returns legal step; tamper clamped; clock ±30 days changes nothing | Soft-lock, negative GR, hint pointing at missing part, wrongly enabled purchase, clock effect | `TC-GP-004`, `TC-GP-015`, `TC-PRG-006`, `TC-SAV-006/007` (to execute on build) |

## 11. Acceptance criteria

- [x] System boundary, entities, state and units are defined (§1-2).
- [x] Time model and update order are explicit and deterministic (§4).
- [x] Every input, output, constraint and invariant is recorded (§3).
- [x] Failure behaviour is specified for missing parts, wrong ability, out-of-order node, save, content, solver, memory, purchase and interruption (§6).
- [x] Tuning parameters have starting values and calibration plans (§8).
- [x] Save/load and continuation are defined across interruption (§9).
- [x] At least 3 validation scenarios exist with expected ranges; simulator and replay `SIM-SCN-01/02` are real PASS; ability-gate and build scenarios (`SIM-SCN-03/04/05`) are specified and marked to execute.

## Compliance note
This file satisfies `modules/simulation-and-systems.md` for a light deterministic assembly/order/ability-gate model. `SIM-SCN-01` and `SIM-SCN-02` are real executed design-data checks reported by the Python tools; `SIM-SCN-03..05` require a Unity build and are not claimed as passed. No agent AI, real-time simulation, timers, offline earnings, robot neglect or hidden state was added merely to simulate an "assembly factory".
