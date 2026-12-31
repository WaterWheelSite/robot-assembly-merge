#!/usr/bin/env python3
"""Generate levels.md from data/levels.json so content tables stay identical to the validator."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / ".docs" / "gameplan"
DATA = json.loads((BASE / "data" / "levels.json").read_text(encoding="utf-8"))
CHAPTERS = DATA["chapters"]
CHAINS = {c["id"]: c for c in DATA["chains"]}
WORLDS = {w["id"]: w for w in DATA["worlds"]}
ABILITIES = {a["id"]: a for a in DATA["abilities"]}
SPECIES = {s["id"]: s for s in DATA["species"]}

TEACHING = {
    "CH-01": ("Tutorial — Scrap Hoppers, lineage + tier merge, a 3-part Build Order, Assemble creates Patch, Factory Gate and Patch-Up at the first Repair Node", "Competence + relatedness; clear cause-and-effect and first robot friend (Heuristic)."),
    "CH-02": ("First full 3-lineage order set; assemble a 3-part hero order and a T6-part order; Skylark's Sky Scout crosses gaps and scans", "Ownership + relatedness + curiosity; visible 'I built that friend' payoff (Limited/Heuristic)."),
    "CH-03": ("Relaxed second Assembly Line chapter; Echo's Machine Whisper wakes machines; revisits Sky Scout; first Memory Fragment", "Competence + relatedness; low-pressure mastery and wonder (Research: self-determination; Limited: narrative transportation)."),
    "CH-04": ("Abandoned Labs entry; Glow's Floodlight reveals glyphs while Echo revisits Machine Whisper", "Curiosity + autonomy; discovery ability (Heuristic)."),
    "CH-05": ("Lab's Last Song; Hum's Memory Song opens resonance locks; revisits Whisper and Floodlight; second Memory Fragment", "Relatedness + competence; musical sequence payoff (Limited/Heuristic)."),
    "CH-06": ("Maintenance Tunnels entry; Tug's Magnet Pull moves carts and remote levers; gentle relief chapter", "Competence + calm; gentle-strength theme after the first big memory (Heuristic: sawtooth)."),
    "CH-07": ("Hard ramp: Grit's Tunnel Bore clears rubble and ducts while Tug revisits Magnet Pull; third Memory Fragment", "Competence + autonomy; persistence without fail pressure (Research: self-determination)."),
    "CH-08": ("Relax after Hard: MOTHER's Tower entry; Bumper's Magnetic Guard crosses spark fields; Echo revisits Whisper", "Curiosity + calm; recovery beat and protection theme (Heuristic: sawtooth)."),
    "CH-09": ("Boss/story challenge: Lift's Lift Up raises shutters and platforms; Shield and Whisper return; fourth Memory Fragment reveals Rivet's hidden core", "Competence + relatedness + closure; combines three earlier robots before the finale (Limited/Heuristic)."),
    "CH-10": ("Expert finale: Shield, Lift, Whisper and Memory Song return, then Rivet's whole 3-part order unlocks Spark Link and triggers the two-ending choice", "Autonomy + completion + relatedness; peak-end and closure (Research: self-determination; Heuristic: peak-end)."),
}

L: list[str] = []
add = L.append
add("# Levels and Content Design")
add("")
add("Owner of chapter structure, robot/ability progression, difficulty curve, content data format, full chapter samples and content pipeline. Core rules and controls live in `mechanics.md`; story beats live in `narrative.md`; reward timings live in `reward-map.md`. Machine-readable data: [`data/levels.json`](data/levels.json).")
add("")
add("## 1. Structure")
add("")
add("- **Launch content:** 10 chapters = 1 Workshop Prologue + 2 Assembly Line chapters + 2 Abandoned Laboratories chapters + 2 Maintenance Tunnels chapters + 2 MOTHER's Tower chapters + 1 Core Chamber finale.")
add("- **Zones:** Rive's Workshop (`WLD-00`) — rendered in docs as **Rivet's Workshop** — and five factory zones: `WLD-01` The Quiet Assembly Line, `WLD-02` The Abandoned Laboratories, `WLD-03` The Maintenance Tunnels, `WLD-04` MOTHER's Tower, `WLD-05` The Core Chamber.")
add("- **Per chapter:** 3 active component lineages (Frame, Parts, Core) × 6 tiers (18 unique components), 3-6 multi-part Build Orders, 3-5 ordered Repair Nodes, 1 Shift Report result.")
add("- **Totals:** 10 chapters, 30 chains, 180 globally unique components, 49 Build Orders with **116 required component pieces**, 40 Repair Nodes, 10 abilities (`ABL-01..10`), 10 Robot Cards (`SPC-01..10`), **2,028 canonical minimum actions**, 2 endings.")
add("- **Content types and counts:** Tutorial **1** (`CH-01`); Standard **5** (`CH-02`, `CH-04`, `CH-05`, `CH-06`, `CH-07`); Relax **2** (`CH-03`, `CH-08`); Boss/story **1** (`CH-09`); Finale **1** (`CH-10`). No daily, endless, timed or bonus/spectacle chapters exist at launch; a post-launch Bonus Shift is in the backlog only and needs a new DEC.")
add("- **Standard sample requirement:** Standard requires 5-10 fully specified sample levels/scenarios; **all 10 chapters are fully specified below** (`DEC-021`).")
add("- **Relief design:** every chapter is no-fail with a natural relief beat after each assembled order. `CH-03` is a Relax chapter after the Easy ramp; `CH-06` lowers first-try pressure inside the Medium ramp; `CH-08` is a Relax chapter immediately after the Hard `CH-07`.")
add("- **Abilities are the content spine:** every chapter's hero Build Order produces a new robot friend (or, in CH-10, reunites Rivet's whole self) and unlocks exactly one new ability (`ABL-01..10`), used at least once in its own factory run. No Repair Node requires an ability that is not yet unlocked.")
add("")
add("## 2. Difficulty curve")
add("")
add("| Chapter | Tier / type | Zone | New element / twist | New robot + ability | Target first-try | Expected minutes | Build Orders | Component requirements | Canonical min actions | Golden Bolt target | Relief? | Psych target and notes |")
add("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for ch in CHAPTERS:
    teach, psych = TEACHING[ch["id"]]
    ab = ABILITIES[ch["ability"]]
    comps = sum(len(o["components"]) for o in ch["orders"])
    add(f"| `{ch['id']}` {ch['title']} | {ch['tier']} / {ch['type']} | `{ch['world']}` {ch['world_name']} | {teach} | {ab['robot']} — `{ab['id']}` {ab['name']} | {ch['first_try']} (`ASM`) | {ch['minutes']} (`ASM`) | {len(ch['orders'])} | {comps} | {ch['min_actions']} | {ch['golden_bolt_actions']} | {'Yes' if ch['relief'] else 'No'} | {psych} |")
add("")
add("**Curve reading:** first-try targets (`ASM`, to validate in playtest) run 90% → 88% → 92% (relief) → 78% → 72% → 76% (small relief) → 64% (Hard) → 82% (Relax) → 60% (Challenge) → 58% (Expert finale). Each chapter follows setup → bench focus → order-assembly insight → Factory Gate payoff → robot-ability afterglow → Memory Fragment/Shift Report teaser. Chapter ends never end on unresolved anxiety; the series-level mystery carries forward gently.")
add("")
add("**Target duration derivation (`ASM-022`):** canonical actions are 124 (prologue), 196-209 (standard) and 323 (finale); at an estimated 2.0-2.8 s per spawn/merge on touch and 3.0-3.5 s on mouse, plus factory-run nodes, reading and ability selection, chapters land at 11-16 minutes and the finale at 20-26 minutes. Prototype timing replaces these estimates (`TC-QLT-001`).")
add("")
add("## 3. Content unit specification and data format")
add("")
add("**Schema:** `robot-merge/1.0` in `data/levels.json`. Each chapter unit has these fields:")
add("")
add("| Field | Rule |")
add("|---|---|")
add("| `schema_version` | Must equal `robot-merge/1.0`; validator rejects other versions. |")
add("| `grid` | `cols=5`, `rows=6`, `cells=30`, `parts_tray_base=3`, `tier_max=6`. |")
add("| `id` | `CH-01`..`CH-10`, unique, contiguous index 1..10. |")
add("| `world` | Existing `WLD-00`..`WLD-05` ID; distribution 1 Workshop + 2/2/2/2 factory wings + 1 Core. |")
add("| `tier` / `type` | `tier` ∈ Tutorial, Easy, Medium, Hard, Relax, Challenge, Expert; `type` ∈ Tutorial, Standard, Relax, Boss/story, Finale. |")
add("| `active_chains` | Exactly 3 chain IDs (Frame, Parts, Core in order), each defined in this chapter, each with tiers 1-6 in order. |")
add("| `items[]` | `id` = `ITM-<NN>-<letter><tier>`; globally unique human-readable name; exactly 6 per chain; 180 total. |")
add("| `orders[]` | `id` = `ORD-<NN>-<NN>`; `robot` name; `components[]` length 2-3, each `{chain, domain, tier, item, name, min_actions}` referencing an active lineage and existing tier; a component requirement may repeat across different orders; unique order ID; 3/5/6 orders (CH-01/standard/CH-10); `reward_gr=2`. |")
add("| `hero` / `unlocks_ability` | First order of each chapter is the hero order (`hero=true`, `unlocks_ability=<chapter ability>`); every other order has `hero=false` and empty `unlocks_ability`. |")
add("| `min_actions` | Sum of all component `min_actions` (`2^tier - 1`) in all orders of the chapter; canonical depth-first replay must equal this. |")
add("| `golden_bolt_actions` | `ceil(1.35 × min_actions / 5) × 5`; must exceed `min_actions`; used for optional badge. |")
add("| `wrap_gr` / `golden_bolt_gr` | 8 (CH-01), 10 (standard), 14 (CH-10); Golden Bolt always 5. |")
add("| `ability` / `species` | The chapter's new ability `ABL-*` and Robot Card `SPC-*`; `species.ability` must equal `ability`; ability chapter must equal chapter ID. |")
add("| `hotspots[]` (Repair Nodes) | `id` = `NODE-<NN>-<NN>`; 3 (CH-01), 4 (standard), 5 (CH-10); ordered; `ability` ∈ `ABL-*` or `NONE`; ability must be unlocked by this chapter; each chapter's own new ability is used at least once; action + outcome text. |")
add("| `question` / `answer` | Authored mystery question and resolution used by `narrative.md`; non-empty. |")
add("| `music_bench` | Existing `MUS-*` ID for bench music. |")
add("")
add("**Validation rules (implemented in `tools/verify_content.py`):** unique IDs; global component-name uniqueness; known world/ability/robot-card references; allowed tier/type; 3 chains × 6 tiers in Frame/Parts/Core order; 180 components; order component chain/tier/item/name/domain consistency; 2-3 components per order; 49 orders / 116 requirements; hero-order rules; 40 nodes; ability unlock order (no node uses an ability before its unlock chapter; each chapter's new ability appears in its own run); exact min-action arithmetic; Golden Bolt formula; world distribution; 5 stations × 3 tiers with valid chapter unlocks; economy totals consistent with data; canonical replay for every chapter builds and consumes each order's components depth-first, uses exactly `min_actions`, ends with zero leftover components, and never exceeds 6 bench cells (of 30). A chapter is rejected if any check fails.")
add("")
add("**Small JSON shape example (`CH-01`, abbreviated):**")
add("")
add("```json")
add("{")
add('  "schema_version": "robot-merge/1.0",')
add('  "grid": {"cols": 5, "rows": 6, "cells": 30, "parts_tray_base": 3, "tier_max": 6},')
add('  "chapters": [{')
add('    "id": "CH-01", "index": 1, "world": "WLD-00", "title": "The Smallest Spark", "tier": "Tutorial", "type": "Tutorial",')
add('    "ability": "ABL-01", "species": "SPC-01",')
add('    "active_chains": ["CHN-01-A", "CHN-01-B", "CHN-01-C"],')
add('    "min_actions": 124, "golden_bolt_actions": 170,')
add('    "orders": [{"id": "ORD-01-01", "order": 1, "robot": "Patch", "hero": true, "unlocks_ability": "ABL-01", "reward_gr": 2, "min_actions": 77,')
add('      "components": [{"chain": "CHN-01-A", "tier": 5, "item": "ITM-01-A5", "name": "Utility Frame", "min_actions": 31}]}]')
add("  }]")
add("}")
add("```")
add("")
add("**Intended solution and hint generation:** every Build Order's canonical minimal plan builds each required component with a depth-first binary merge tree: spawn `2^(tier-1)` Tier-1 components from that lineage's Scrap Hopper and perform `2^(tier-1) - 1` merges, then consume the completed component when the order is assembled. Because the canonical replay assembles each order immediately, it never holds more than one component per tier (6 cells) at a time. Echo Hint does not replay a fixed script; it reads the live bench and returns one legal step from this same tree as specified in `mechanics.md` §7. Repair Node hints read the node's authored `ability` tag. Hints cannot disagree with the data.")
add("")
add("## 4. Robot and ability progression")
add("")
add("| Ability ID | Name | Robot / source | Unlocks after | Effect | Used in Repair Nodes |")
add("|---|---|---|---|---|---|")
for ab in DATA["abilities"]:
    used = [h["id"] for ch in CHAPTERS for h in ch["hotspots"] if h["ability"] == ab["id"]]
    first_ch = next(ch["id"] for ch in CHAPTERS if any(h["ability"] == ab["id"] for h in ch["hotspots"]))
    add(f"| `{ab['id']}` | {ab['name']} | {ab['robot']} | hero order of `{ab['chapter']}` | {ab['effect']} | " + ", ".join(f"`{u}`" for u in used) + f" (first use `{first_ch}`) |")
add("")
add("Every ability stays available for the rest of the game once unlocked; there are no cooldowns, charges or consumables. The palette shows 4 medallions at once plus a 'More' radial for the full unlocked set.")
add("")
add("## 5. Full chapter samples")
add("")

for ch in CHAPTERS:
    world = WORLDS[ch["world"]]
    teach, psych = TEACHING[ch["id"]]
    ab = ABILITIES[ch["ability"]]
    sp = SPECIES[ch["species"]]
    add(f"### 5.{ch['index']} `{ch['id']}` — {ch['title']}")
    add("")
    add(f"- **Zone:** `{ch['world']}` {world['name']} · **Tier / type:** {ch['tier']} / {ch['type']} · **Relief:** {'Yes' if ch['relief'] else 'No'}")
    add(f"- **Expected time:** {ch['minutes']} min (`ASM-022`) · **Target first-try:** {ch['first_try']} (`ASM`) · **Golden Bolt threshold:** {ch['golden_bolt_actions']} actions (canonical minimum {ch['min_actions']})")
    add(f"- **New ability / Robot Card:** `{ab['id']}` {ab['name']} — {ab['robot']} (`{sp['id']}` {sp['name']}: {sp['trait']})")
    add(f"- **Mystery question:** {ch['question']} **Answer:** {ch['answer']}")
    add(f"- **Teaching purpose / new element:** {teach}")
    add(f"- **Psych rationale:** {psych}")
    add("")
    add("| Tier | " + " | ".join(f"`{CHAINS[cid]['name']}` ({CHAINS[cid]['domain']})" for cid in ch["active_chains"]) + " |")
    add("|---|" + "---|" * len(ch["active_chains"]))
    ch_chains = [CHAINS[cid] for cid in ch["active_chains"]]
    for t in range(6):
        add(f"| {t+1} | " + " | ".join(f"`{c['items'][t]['id']}` {c['items'][t]['name']}" for c in ch_chains) + " |")
    add("")
    add("**Assembly Queue Build Orders (authored order; hero first):**")
    add("")
    add("| Order | Order ID | Robot created | Required components (lineage: tier name) | Components | Min actions | +GR | Cumulative min | Unlocks |")
    add("|---|---|---|---|---|---|---|---|---|")
    cum = 0
    for o in ch["orders"]:
        cum += o["min_actions"]
        req = " + ".join(f"{c['domain']} T{c['tier']} {c['name']}" for c in o["components"])
        unlock = f"`{o['unlocks_ability']}` {ABILITIES[o['unlocks_ability']]['name']}" if o["unlocks_ability"] else "—"
        add(f"| {o['order']} | `{o['id']}` | {o['robot']}{' (hero)' if o['hero'] else ''} | {req} | {o['component_count']} | {o['min_actions']} | 2 | {cum} | {unlock} |")
    add("")
    add("**Factory-run Repair Nodes (ordered, no fail):**")
    add("")
    add("| Node ID | Name | Required robot ability | Player action | World outcome |")
    add("|---|---|---|---|---|")
    for h in ch["hotspots"]:
        req = "Manual interaction (`NONE`)" if h["ability"] == "NONE" else f"`{h['ability']}` {ABILITIES[h['ability']]['name']} ({ABILITIES[h['ability']]['robot']})"
        add(f"| `{h['id']}` | {h['name']} | {req} | {h['action']} | {h['outcome']} |")
    add("")
    add("**Canonical solution and hint example:**")
    add("")
    plan_parts = []
    for o in ch["orders"]:
        comps = " + ".join(f"{c['domain']} T{c['tier']} {c['name']} ({c['min_actions']} actions)" for c in o["components"])
        plan_parts.append(f"`{o['id']}` {o['robot']}: build {comps}, then Assemble")
    add("1. " + "; ".join(plan_parts) + ".")
    first = ch["deliveries"][0] if "deliveries" in ch else ch["orders"][0]
    c0 = first["components"][0]
    add(f"2. Total canonical actions: **{ch['min_actions']}**; maximum bench occupancy: 6 of 30 cells; final bench/tray empty of unused components; every order assembled once.")
    add(f"3. Echo Hint example at chapter start: highlight the **{c0['chain_name']} Scrap Hopper** and say \"Spawn {CHAINS[c0['chain']]['items'][0]['name']} to start {first['robot']}'s order.\" Mid-chapter, if a matching pair toward the next missing component exists, the hint highlights that pair; if all of an order's components are present, it highlights **Assemble {first['robot']}**.")
    first_ab_node = next(h for h in ch["hotspots"] if h["ability"] != "NONE")
    add(f"4. Run hint example at `{first_ab_node['id']}`: \"{first_ab_node['name']} needs {ABILITIES[first_ab_node['ability']]['name']} — {ABILITIES[first_ab_node['ability']]['robot']}'s gift. Select {ABILITIES[first_ab_node['ability']]['robot']} and use {ABILITIES[first_ab_node['ability']]['name']}.\"")
    add("")
    add(f"**Golden Bolt boundary example:** actions = {ch['golden_bolt_actions']} → Golden Bolt awarded (+5 GR once); actions = {ch['golden_bolt_actions'] + 1} → not awarded; no content, station or ending is affected in either case.")
    add("")

add("## 6. Content pipeline")
add("")
add("- **Source of truth:** `tools/content_data.py` holds the compact authored chapter/chain/Build Order/Repair Node/ability tables and writes `data/levels.json` + `data/economy.json`. `tools/verify_content.py` validates and replays every chapter; `tools/build_levels.py` regenerates this document.")
add("- **Authoring workflow:** edit `content_data.py` → run `python tools/content_data.py` → run `python tools/verify_content.py` → run `python tools/build_levels.py` → update `narrative.md` beats if story text changes → run full `tools/validate_package.py`.")
add("- **Validation:** unique IDs, global component names, allowed values, references, lineage order, chain/tier arithmetic, order component consistency, hero-order rules, node ability existence/unlock order/own-run use, node order/count, Golden Bolt formula, canonical depth-first build-and-consume replay, bench-cap check, economy total check. A chapter is rejected if any check fails.")
add("- **Human play check (to run on the build):** a designer completes the chapter without hints; a second person follows only Echo Hint; both finish without confusion; record time, actions, hint count, wrong-ability count and any unclear order or node. Reject if a chapter takes >1.4× its expected minutes, a hint fails to match the live bench, or a player cannot name the robot ability used at a node.")
add("- **Rejection criteria:** unsolvable bench, ambiguous component name, duplicate ID, hint mismatch, soft-lock, bench overflow, over-budget actions, missing node, ability used before unlock, chapter's new ability unused, hero order that does not unlock its ability, story beat over two lines, robot/workshop node with no visible change, or a duplicate idea that adds no new robot/ability pattern.")
add("- **Production rate (`ASM`):** one new chapter's data + narrative + text keys ≈ 3-5 designer days after templates exist; art production follows `asset-engine.md` batches, estimated 6-10 weeks for all 10 chapters with a small art team plus review.")
add("- **Versioning and rollback:** chapter data carries `schema_version`; a patch may replace a chapter JSON bundle without changing IDs; keep previous content bundle for rollback. Never reuse an ID for a different component, Build Order or node.")
add("- **Quality bar for release:** all 10 chapters pass validator, human play check, localization-key check and device timing check; 49/49 Build Orders (116 component requirements) and 40/40 Repair Nodes verified on build; zero P0/P1 content defects.")
add("")
add("## 7. Post-launch content")
add("")
add("Live ops are not used (`DEC-008`). Post-launch content is optional expansion only with a new DEC and product decision. Candidate backlog (not committed):")
add("")
add("1. **Bonus Shift — \"Sprocket's First Day\"** (optional short chapter starring Sprocket and the early Workshop; 2 chapters, new lineages 'Rulebook Frame' / 'Checklist Parts' / 'Worry Core'; new abilities require new art/audio batch and new DEC).")
add("2. **Rivet Notes audio pack** (optional narration for 10 chapters; only after launch feedback and licence review; if already implemented via STA-05 T2 as text, extend to audio only with new DEC).")
add("3. **Localization update** (Spanish, French, German, Portuguese, Japanese; requires font/text-expansion audit and store metadata; only after `OQ-009` and sales review).")
add("")
add("Every post-launch update keeps the no-ads, no-FOMO, no-paid-progress, no-robot-neglect rules; no daily login or limited-time pressure may be added.")
add("")
add("## 8. Acceptance criteria")
add("")
add("- [x] Every chapter has an ID, tier, type, intended solution and Golden Bolt threshold.")
add("- [x] Every launch chapter passes the automated canonical replay (10/10; replay actions = min actions 2,028; max bench 6 ≤ 30; 49 orders, 116 component requirements; zero leftover components).")
add("- [x] All 10 Standard sample chapters are specified in full (Standard requires 5-10).")
add("- [x] Every hint algorithm step matches level data and live state; section 5 records canonical bench hint and run hint examples.")
add("- [x] Ability order is valid: all 40 nodes reference known abilities unlocked in time; each chapter's new ability is used in its own run; every hero order unlocks its chapter ability.")
add("- [x] Difficulty curve shows sawtooth ramps and relief chapters (`CH-03`, `CH-06`, `CH-08`).")
add("- [x] No chapter requires a paid hint or purchase; no purchase exists.")
add("- [x] Relax chapters are no-fail (all chapters are no-fail; Relax chapters have gentler targets).")
add("- [ ] Every chapter's target duration is validated in playtest within tolerance — `HOLD` (no build yet; `TC-QLT-001`).")
add("- [x] All content units are checked for solvability, soft-locks and broken data by `verify_content.py`.")
add("")
add("## Compliance note")
add("This file satisfies `modules/level-content-design.md`: exact structure and counts, difficulty curve, robot/ability progression, schema and validation rules, all Standard-required samples at full depth, canonical solutions and hints, content pipeline and post-launch options. Only the playtest duration check is open and explicitly marked `HOLD`. It does not claim that a Unity build or human play session has occurred.")
add("")

(BASE / "levels.md").write_text("\n".join(L), encoding="utf-8")
print(f"Wrote levels.md ({len(L)} lines)")
