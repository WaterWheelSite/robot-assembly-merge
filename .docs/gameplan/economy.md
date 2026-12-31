# Progression and Economy

Owner of currencies, sources, sinks, balance, unlock schedule, Workshop restoration tree, anti-exploit rules and simulator results. Data: [`data/economy.json`](data/economy.json). Stations and keepsake costs also appear in `data/levels.json`.

## 1. Progression goals and player choices

- **Main progression:** finish 10 chapters → wake the four factory wings → reach MOTHER's Core → use Spark Link → choose one of two endings (`ENDING-FREE` or `ENDING-OFF`). All 10 chapters are free and earned only by play.
- **Chapter order:** chapters unlock in authored order (1 → 10) so robot abilities unlock before the nodes that need them and the story builds correctly; there is no chapter paywall or timer.
- **Station restoration order:** Gears can be spent on any unlocked Workshop station tier in any order. Stations grant optional quality-of-life and archive effects, visible Workshop restoration and ownership; none is required to finish the story. With baseline income, all 15 station tiers cost 196 GR against 200 GR baseline income.
- **How to play the Assembly Bench:** pre-build components for future Build Orders, use the Parts Tray, use free Undo/Echo Hint, or chase the optional Golden Bolt badge (+5 GR). No choice locks out story, abilities or endings.
- **Ending:** `ENDING-FREE` or `ENDING-OFF`, both complete; either can be replayed after first completion.
- **No other currencies, energy, robot maintenance, lives, boosters, tickets, gems, chests, gacha, battle pass, ads or purchases exist.**

## 2. Currencies and resources

| Resource ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CUR-01` | **Gears (GR)** | Spendable Workshop-restoration currency | +2 per first-time Build Order assembly (49 → 98 lifetime); chapter wrap +8/10/14 (102 lifetime); Golden Bolt +5 once per chapter (50 lifetime) | 15 station tiers (196 GR); 5 keepsakes (6 GR each, 30 GR; Lucky Shelf opens only after all 5 stations reach Tier 3) | 0 | 999 | Ownership and completion: earned by assembling and finishing, never bought or gambled (Research: self-determination; Heuristic: ownership). |
| `CUR-02` | **Robot Cards** | Non-spendable chapter-completion key and archive token | +1 per chapter completion (10 total; `SPC-10` is "Rivet, Whole") | None; unlocks next Work Board card, displays on the Workshop card shelf and Archives | 0 | 10 | Progress made visible; each new friend is a card (Heuristic: goal gradient/closure). |
| `COL-01` | **Memory Fragments** (`MEM-01..05`) | Collectible story records; non-spendable | Complete the relevant chapter's run (CH-03, 05, 07, 09, 10) | None; replayable in Archives after STA-01 T1 | 0 | 5 | Curiosity and relatedness; each Fragment answers the wing's mystery (Limited/Heuristic: narrative transportation). |

**Single-currency rule:** only `CUR-01` is spendable. No resource can be purchased with money; no resource regenerates on a timer. `CUR-02` and `COL-01` are progression/collection records, not a second economy.

## 3. Full-game balance

### 3.1 All sources

| Source ID | Trigger | Amount | Lifetime count | Lifetime GR | Idempotency key |
|---|---|---|---|---|---|
| `SRC-01` | Assemble an unassembled Build Order | +2 GR | 49 (3 + 8×5 + 6) | 98 | `order:<ORD-ID>` |
| `SRC-02` | Complete a chapter's final Repair Node (wrap bonus) | +8 CH-01; +10 CH-02..09; +14 CH-10 | 10 | 102 | `wrap:<CH-ID>` |
| `SRC-03` | Earn Golden Bolt at chapter close (`actions <= golden_bolt_actions`) | +5 GR | 10 | 50 | `goldenbolt:<CH-ID>` |
| **Total** | | | **69 grants** | **250 max lifetime** | |

- **Baseline lifetime** (no Golden Bolt): 98 + 102 = **200 GR**.
- **All-Golden-Bolt lifetime:** **250 GR**.
- **Currency cap:** 999 GR; lifetime maximum 250 means the cap is never reachable by legitimate play; it exists only to bound corrupted/edited saves.

### 3.2 All sinks

| Sink ID | Item | Cost | Count | Total | Prerequisite |
|---|---|---|---|---|---|
| `SNK-01` | Workshop station tiers (`STA-01..05`, tiers 1-3) | 4-24 GR each (table in §5) | 15 | **196 GR** | Previous tier of same station + unlock chapter |
| `SNK-02` | Keepsakes (`KEEP-01..05`) | 6 GR each | 5 | **30 GR** | All 5 stations at Tier 3 |
| **Total** | | | **20** | **226 GR** | |

- **Free-player completion:** baseline 200 GR covers all stations (196 GR) with 4 GR left over; story completion never requires any station or keepsake. Keepsakes are optional; at least six Golden Bolt bonuses are required to buy all five with zero other surplus (simulator: 3,914 / 10,000 sessions across cohort rates bought all 5).
- **No paid path:** no item in the game can be bought with real money; there is no shop, ad or IAP.

### 3.3 Per-chapter ledger (baseline, no Golden Bolt; stations-first purchase policy)

"Stations-first" means: after each chapter, buy every unlocked station tier that is affordable, cheapest first, repeating until none is affordable; keepsakes are bought only after all stations reach Tier 3. This is the conservative free-player path.

| After chapter | Build Orders | Wrap GR | Chapter income | Cumulative income | Cumulative station spend | GR balance | Station tiers owned | Cumulative cost of unlocked station tiers |
|---|---|---|---|---|---|---|---|---|
| `CH-01` The Smallest Spark | 3 | 8 | 14 | 14 | 4 | 10 | 1 / 15 | 4 |
| `CH-02` The Quiet Assembly Line | 5 | 10 | 20 | 34 | 10 | 24 | 2 / 15 | 10 |
| `CH-03` The Conveyor's Song | 5 | 10 | 20 | 54 | 26 | 28 | 4 / 15 | 26 |
| `CH-04` Light in the Lab | 5 | 10 | 20 | 74 | 34 | 40 | 5 / 15 | 34 |
| `CH-05` The Lab's Last Song | 5 | 10 | 20 | 94 | 54 | 40 | 7 / 15 | 54 |
| `CH-06` Tug of the Tunnels | 5 | 10 | 20 | 114 | 78 | 36 | 9 / 15 | 78 |
| `CH-07` The Clogged Heart | 5 | 10 | 20 | 134 | 110 | 24 | 11 / 15 | 110 |
| `CH-08` The Tower's Spark | 5 | 10 | 20 | 154 | 148 | 6 | 13 / 15 | 148 |
| `CH-09` The Tower's Lift | 5 | 10 | 20 | 174 | 172 | 2 | 14 / 15 | 196 |
| `CH-10` The Core of MOTHER | 6 | 14 | 26 | 200 | 196 | 4 | 15 / 15 | 196 |

**Pacing checks:**
- No negative balance at any chapter; lowest baseline balance is 2 GR after CH-09 and 4 GR at the end.
- No forced grind: every chapter's baseline income is fixed by authored Build Orders; no repeating or farming exists.
- No dead end: the final 24 GR Test Floor tier becomes affordable after CH-10's +26 GR (balance 2 + 26 = 28 → spend 24 → 4 left).
- A player who earns Golden Bolt bonuses can finish stations earlier (44.35% of simulated sessions buy the last station tier at CH-09, 55.65% at CH-10) and can buy keepsakes after all stations; no one loses access to a station.
- Choosing to delay stations has no effect on story; choosing a different station order never blocks any other station (all costs deterministic; a station tier never changes costs, orders or ability power).

### 3.4 Insufficient-balance and cap behavior

- Spending is atomic: check balance ≥ cost, then subtract, then apply effect, then grant key; a crash before save cannot leave a negative balance because save is written from the last committed state.
- All grants are capped at 999; with lifetime max 250, legitimate play never touches the cap.
- Costs are integers; no rounding, bonus percentages, taxes, interest, inflation or time-based changes exist.

## 4. Unlock schedule

Because the game has **no daily system**, "Day 1 / Day 7 / Day 30" below are player-progress equivalents, not calendar gates. Returning after a week changes nothing; nothing expires.

| Unlock ID | Feature / wing / mode | Unlock condition | Exact cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-01` | Chapter `CH-01` + Workshop | New Game | 0 | "Wake up, Rivet — start in the Workshop" | Clear first goal |
| `UNL-02` | `STA-01` Memory Alcove T1 (Memory Screen replay) | `CH-01` complete | 4 GR | Station card: "4 GR — Replay seen Memory Fragments" | Quick first ownership win (Day 1 equivalent: first 10-15 min) |
| `UNL-03` | `CH-02` The Quiet Assembly Line (Assembly Line wing) | `CH-01` complete | 0 | Work Board card preview with 3 lineages and new robot/ability | Curiosity about the first factory wing |
| `UNL-04` | `STA-02` Parts Bin T1 (Parts Tray +1 slot) | `CH-02` complete | 6 GR | Station card shows tray slot | Convenience; visible Workshop change |
| `UNL-05` | `STA-01` T2 (Scrap Journal) + `STA-04` Control Room T1 (Echo Hint upgrade) | `CH-03` complete | 6 GR; 10 GR | Cards show cost + effect | Ownership; hint enhancement |
| `UNL-06` | `CH-04` Abandoned Laboratories + `STA-03` Repair Bay T1 (Blueprint Codex) | `CH-03` complete | 8 GR for station | Next Work Board preview; codex card | Wing 2 pattern; clarity for 180 component names |
| `UNL-07` | `STA-01` T3 (Ending Selector) + `STA-02` T2 (Parts Tray +1) | `CH-05` complete | 10 GR; 10 GR | Cards show effect | Mid-game utility; archive depth |
| `UNL-08` | `STA-05` Test Floor T1 (Free Roam) + `STA-03` T2 (Robot Portraits) | `CH-06` complete | 10 GR; 14 GR | Station cards + replay icon on completed chapters | Replay value; Workshop as a place to linger (Day 7 equivalent: ~halfway, 90-120 min in) |
| `UNL-09` | `CH-08` MOTHER's Tower + `STA-02` T3 (Parts Tray +1) + `STA-04` T2 (Bench Tidy) | `CH-07` complete | 14 GR; 18 GR | Next Work Board preview; station cards; one free tidy at chapter start | Recovery beat; convenience |
| `UNL-10` | `STA-03` T3 (Robot Gallery) + `STA-05` T2 (Rivet Notes) | `CH-08` complete | 20 GR; 18 GR | Station cards | Character attachment; optional depth |
| `UNL-11` | `CH-10` The Core of MOTHER + `STA-04` T3 (Wing Select) + `STA-05` T3 (Factory Gallery) | `CH-09` complete | 24 GR; 24 GR | Finale Work Board preview; station cards | Anticipation; full Workshop |
| `UNL-12` | Lucky Shelf (`KEEP-01..05`) | All 5 stations Tier 3 | 6 GR each | Locked shelf says "Restore all five Workshop stations" | Post-station completion; keepsakes with short vignettes (Day 30 equivalent: completionist path, 8-12 h in) |
| `UNL-13` | `ENDING-FREE` and `ENDING-OFF` | `CH-10` complete | 0 | Final choice cards with equal prominence | Autonomy; closure |
| `UNL-14` | Replay CH-10 + Endings archive | `CH-10` first completion; Archives tab also needs `STA-01` T3 | 0 | Post-ending prompt: "Replay The Core of MOTHER to see the other ending" | No-content-missed promise |

**Day 1 / Day 7 / Day 30 view:** *Day 1 equivalent (first 25-60 min):* CH-01 + CH-02 complete, Memory Alcove T1 and Parts Bin T1 affordable, Patch and Skylark assembled. *Day 7 equivalent (around 2-4 h):* roughly CH-05-CH-07, 2-3 stations partly restored, 2-3 Memory Fragments, first Free Roam unlock. *Day 30 equivalent (finish or completionist):* all 10 chapters, all 15 station tiers, 10 Robot Cards, 5 Memory Fragments, both endings, optionally all 5 keepsakes. No calendar pressure or streak exists.

## 5. Workshop station restoration tree

Stations are listed in Workshop order. Every tier requires the previous tier of the same station and the listed chapter completion. Every effect is optional and non-blocking; a fresh save with zero stations can complete all story content.

| Upgrade ID | Station / tier | Cost (GR) | Unlock after | Effect | Visible world change | Time to earn for a free player (baseline, `ASM`) |
|---|---|---|---|---|---|---|
| `STA-01-T1` | Memory Alcove T1 | 4 | `CH-01` | Memory Screen: replay any seen Memory Fragment | Alcove cleared; small curved memory screen, cable-spool stool and warm lamp | Immediately after CH-01 (balance 14) |
| `STA-01-T2` | Memory Alcove T2 | 6 | `CH-03` | Scrap Journal: Rivet's notes for each restored wing | Scrap journal shelf, pinned notes and glowing screen | After CH-03 (cumulative income 54) |
| `STA-01-T3` | Memory Alcove T3 | 10 | `CH-05` | Ending Selector: replay either ending from Archives after first completion | Two warm replay reels and drifting golden motes | After CH-05 (cumulative 94) |
| `STA-02-T1` | Parts Bin T1 | 6 | `CH-02` | Parts Tray +1 slot (4 total) | One clear tray shelf, labelled bins and a polished rack | After CH-02 (balance 24) |
| `STA-02-T2` | Parts Bin T2 | 10 | `CH-05` | Parts Tray +1 slot (5 total) | Two clear tray shelves, sorted gears and coil racks | After CH-05 |
| `STA-02-T3` | Parts Bin T3 | 14 | `CH-07` | Parts Tray +1 slot (6 total) | Three clear tray shelves, rolling ladder and warm task lamps | After CH-07 |
| `STA-03-T1` | Repair Bay T1 | 8 | `CH-04` | Blueprint Codex: full tier names and traits visible for every chain | Clean repair bay with small lift, blueprint board and tool wall | After CH-04 (cumulative 74) |
| `STA-03-T2` | Repair Bay T2 | 14 | `CH-06` | Robot Portraits: show portrait emotions during dialogue | Robot portrait frames, soft work lamps and spare arms | After CH-06 |
| `STA-03-T3` | Repair Bay T3 | 20 | `CH-08` | Robot Gallery: inspect every assembled robot card | Display shelf of friendly robot figurines, string lights and proud workbench | After CH-08 |
| `STA-04-T1` | Control Room T1 | 10 | `CH-03` | Echo Hint upgrade: Echo Hint also highlights the next useful merge pair | Compact control room, monitor wall and one glowing console | After CH-03 (cumulative 54) |
| `STA-04-T2` | Control Room T2 | 18 | `CH-07` | Bench Tidy: one free chain-sort at the start of each chapter | Sorted diagnostic screens, tidy cable rack and curved desk | After CH-07 |
| `STA-04-T3` | Control Room T3 | 24 | `CH-09` | Wing Select: jump to any completed factory wing from the Workshop | Master control room with glowing map of all five wings | At `CH-09` baseline (cumulative income 174; 172 GR spent; 2 GR left) |
| `STA-05-T1` | Test Floor T1 | 10 | `CH-06` | Free Roam: replay a finished factory wing without Build Orders or rewards | Cleared test floor, fresh markings, neat ramp and practice cones | After CH-06 (cumulative 114) |
| `STA-05-T2` | Test Floor T2 | 18 | `CH-08` | Rivet Notes: optional narration notes on completed chapters | Small conveyor loop, soft work lights and spare-parts bench | After CH-08 |
| `STA-05-T3` | Test Floor T3 | 24 | `CH-09` | Factory Gallery: view unlocked concept boards | Miniature factory diorama, little crane and glowing warm lamps | After `CH-10` baseline (balance 2 GR at CH-09, short 22 GR; CH-10 adds 26 GR, buys for 24, leaves 4 GR) |

**Trade-off / autonomy:** each purchase is a permanent visible Workshop upgrade with an optional effect. Spending on earlier stations never reduces total lifetime income and never prevents later stations; at baseline all 15 tiers are affordable by the end. The only real choice is order and timing, plus whether to spend surplus Golden Bolt GR on keepsakes. No station tier changes merge rules, robot ability powers, difficulty, rewards or story access.

### 5.1 Lucky Shelf (post-station collectibles)

| Keepsake ID | Name | Cost | Prerequisite | Vignette (optional, skippable, ≤2 lines) | Effect |
|---|---|---|---|---|---|
| `KEEP-01` | Rivet's First Bolt | 6 GR | All 5 stations Tier 3 | A tiny over-polished bolt Rivet tightened on its very first repair. | Cosmetic shelf item + vignette; no gameplay effect |
| `KEEP-02` | Patch's Wobbly Nail | 6 GR | All 5 stations Tier 3 | A slightly bent nail from Patch's first crooked, perfect catwalk. | Cosmetic shelf item + vignette |
| `KEEP-03` | Skylark's Wing-Nut | 6 GR | All 5 stations Tier 3 | A spare wing-nut Skylark keeps for luck and squeezes whenever it looks down. | Cosmetic shelf item + vignette |
| `KEEP-04` | Hum's Tuning Fork | 6 GR | All 5 stations Tier 3 | A little brass fork that still rings with the first note Hum ever remembered. | Cosmetic shelf item + vignette |
| `KEEP-05` | Bumper's Soft Rag | 6 GR | All 5 stations Tier 3 | A clean rag Bumper uses to polish friends' scratched paint when they feel low. | Cosmetic shelf item + vignette |

## 6. Anti-exploit and integrity

- **Idempotent grants:** every Build Order/wrap/Golden Bolt grant uses its stable key (`order:ORD-*`, `wrap:CH-*`, `goldenbolt:CH-*`); the ledger rejects a duplicate key. Assembled orders and wrap/Golden Bolt flags persist with the same atomic save. Simulator duplicate check: 0 duplicates in 10,000 sessions.
- **No timed systems:** there are no daily rewards, offline earnings, cooldowns, energy, event windows, robot maintenance/decay or clock-dependent values. Changing the device clock forward or backward changes nothing. `TC-SAV-006` verifies this.
- **No double claim:** reward UI is local and synchronous; Build Order assembly/station purchase/keepsake purchase execute as one command (validate → mutate → persist → animate). Debounce 300 ms on all buttons; repeated input after the first is ignored by idempotency key.
- **Negative balance prevention:** `TrySpend` checks `balance >= cost`; integer arithmetic; cap 999 on `Grant`; NaN/negative sanitised at load to 0 and logged once. `TC-SAV-007` edits a save to negative and NaN values and expects safe clamping.
- **Save tamper:** no anti-cheat or DRM; tampering with a local single-player save is not a security issue. The game still rejects impossible state (negative GR, duplicate grant keys, station tier > 3, order flags referencing unknown IDs) at load and repairs to the last consistent snapshot (`RAM-CONTENT` validation).
- **No dominant strategy:** stations do not affect income, abilities or difficulty, so there is no "optimal" build; chapter order is authored. Golden Bolt adds only optional GR; a player cannot lose GR by playing normally.
- **No inflation / grind:** lifetime GR is bounded at 250; sinks total 226; leftover max 24. No repeatable grind source exists.
- **Interrupted claim:** station purchase and keepsake purchase write save before the celebration animation; killing the app mid-animation resumes with the purchase owned and no double charge. Bench Tidy never returns GR or resets assembled orders, preventing reward farming.

## 7. Simulator results

`python tools/simulate_economy.py` — **PASS**. Seed `20261231`; 10,000 full playthroughs across four Golden-Bolt-rate cohorts (2,500 each). All four complete all 10 chapters, buying available stations cheapest-first after each chapter, then keepsakes if all stations are Tier 3.

| Metric | Result | Pass criterion | Status |
|---|---|---|---|
| Sessions simulated | 10,000 | exactly 10,000 | PASS |
| Negative balances | 0 | 0 | PASS |
| Soft locks (stations incomplete after finale) | 0 | 0 | PASS |
| Duplicate grants | 0 | 0 | PASS |
| Sessions with all 15 station tiers restored | 10,000 / 10,000 | 10,000 | PASS |
| Last station tier bought at CH-10 / CH-09 | 5,565 / 4,435 | Any chapter ≤10 | PASS |
| Max leftover GR after all chapters | 24 | ≤ 999 cap; ≤ 50 expected | PASS |
| Keepsake histogram (0/1/2/3/4/5 kept) | 2,528 / 184 / 522 / 779 / 2,073 / 3,914 | Keepsakes only after all stations; no negative balance | PASS |

| Cohort | Golden Bolt rate | Avg final station tiers | Sessions buying ≥1 keepsake | Min GR after any chapter | Max GR after any chapter | Avg leftover GR |
|---|---|---|---|---|---|---|
| `no_golden_bolt` | 0.00 | 15.0 | 0 / 2,500 | 2 | 40 | 4.00 |
| `low_golden_bolt` | 0.35 | 15.0 | 2,472 / 2,500 | 0 | 66 | 2.17 |
| `mid_golden_bolt` | 0.55 | 15.0 | 2,500 / 2,500 | 0 | 66 | 5.20 |
| `high_golden_bolt` | 0.80 | 15.0 | 2,500 / 2,500 | 0 | 66 | 14.21 |

**Interpretation and limitations.** This is a deterministic ledger simulation over authored costs and grant rules, not a player-behaviour model. It proves arithmetic consistency, zero soft locks and free-player completion under conservative assumptions; it does not prove that players will find station costs motivating or that they will want keepsakes. Those questions belong to playtest (`OQ-004`) and may adjust costs only through a new DEC and re-run of the simulator.

## 8. Psych rationale and acceptance criteria

| Progression element | Need served | Principle | Evidence strength |
|---|---|---|---|
| Gears from Build Orders/wrap | Competence, ownership | Self-determination; visible progress | Research (autonomy/competence); Limited for token motivation |
| Optional Golden Bolt GR | Competence | Mastery goal; no punishment | Heuristic |
| 5 stations × 3 tiers, visible Workshop awakening | Ownership, autonomy, completion | Ownership; goal gradient; IKEA effect heuristic | Heuristic |
| Cost-choice order without blocking | Autonomy | Self-determination | Research |
| Keepsakes after all stations | Completion, relatedness | Collection; narrative keepsake | Heuristic |
| No daily/streak/expiry/robot decay | Calm, autonomy | No-pressure engagement; ethics rules 6-8 | Heuristic (value-based) |

**Acceptance criteria**
- [x] Every currency/resource, source and sink has an ID and a test case (`CUR-01..02`, `COL-01`, `SRC-01..03`, `SNK-01..02`; `TC-PRG-*`, `TC-ECN-001`).
- [x] Whole-game balance table is complete through launch end (§3).
- [x] Free-player completion is verified: baseline 200 GR ≥ 196 GR station sink; simulator 10,000/10,000.
- [x] Negative balances, double claims, clock changes and interrupted claims are handled (§6).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 equivalents (§4).
- [x] Simulator run count and pass criteria meet the Standard requirement for an economy: 10,000 runs, PASS.
- [x] Every progression mechanic has a Psych Rationale and evidence strength (§8).
- [x] No progression rule violates `ethics.md` hard rules 1-5: no paid randomness, no gambling look-alike, no fake urgency, no pay-to-win, no paywalled completion.

## Compliance note
This file satisfies `modules/progression-and-economy.md`: resources, full-game balance, unlock schedule, restoration tree, anti-exploit rules, simulator evidence and Psych Rationale. All economy values are `ASM` starting values validated for arithmetic by the simulator; player motivation and pacing still require prototype and vertical-slice playtesting. No paid product, ad, timer or random reward exists.
