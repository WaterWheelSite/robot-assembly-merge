#!/usr/bin/env python3
"""Generate id-registry.md and deliverable-manifest.md from data and traceability."""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / ".docs" / "gameplan"

OWNER = {
    "requirement": "`registers/requirements.md`", "screen": "`screens-and-ui.md`",
    "chapter": "`data/levels.json`; `levels.md`", "chain": "`data/levels.json`; `levels.md`",
    "item": "`data/levels.json`; `levels.md`", "build_order": "`data/levels.json`; `levels.md`",
    "run_node": "`data/levels.json`; `levels.md`", "ability": "`data/levels.json`; `levels.md`",
    "robot_card": "`data/levels.json`; `levels.md`", "resource": "`data/economy.json`; `economy.md`",
    "economy_source": "`data/economy.json`; `economy.md`", "economy_sink": "`data/economy.json`; `economy.md`",
    "station_upgrade": "`data/economy.json`; `economy.md`", "keepsake": "`data/economy.json`; `economy.md`",
    "story_beat": "`narrative.md`", "animation": "`animation-audio.md`; `data/spec.json`",
    "sfx": "`animation-audio.md`; `data/spec.json`", "music": "`animation-audio.md`; `data/spec.json`",
    "haptic": "`animation-audio.md`; `data/spec.json`", "asset": "`data/asset-register.csv`; `asset-engine.md`",
    "accessibility_feature": "`accessibility-localization.md`", "policy": "`registers/policy-register.md`",
    "excluded_system": "`module-activation.md`", "test_case": "`test-notes.md`",
}


def build() -> None:
    rows = list(csv.DictReader((BASE / "registers" / "traceability.csv").open(encoding="utf-8", newline="")))
    seen: set[tuple[str, str]] = set()
    order: list[tuple[str, str]] = []
    for r in rows:
        key = (r["entity_type"], r["entity_id"])
        if key not in seen:
            seen.add(key)
            order.append(key)
    by_type = Counter(t for t, _ in order)
    L: list[str] = []
    add = L.append
    add("# ID Registry")
    add("")
    add("Every entity ID used in the package, its owning file and status. Status `Specified` means designed and recorded; no Unity build or runtime test has verified these IDs. Generated output IDs (e.g. `AST-UI-002-pressed`, `ANM-CHAR-010-sheet`, `SFX-BENCH-009-v1`) follow the base-ID + variant pattern and are listed in `data/spec.json` and `asset-engine.md`; base IDs appear below.")
    add("")
    add("| Family | Count | IDs (range / pattern) |")
    add("|---|---|---|")
    for t, n in sorted(by_type.items(), key=lambda x: (-x[1], x[0])):
        ids = [eid for tt, eid in order if tt == t]
        if len(ids) <= 8:
            shown = ", ".join(f"`{i}`" for i in ids)
        elif len(ids) > 100:
            shown = f"`{ids[0]}` … `{ids[-1]}` ({n} IDs, enumerated in owning file)"
        else:
            shown = f"`{ids[0]}` … `{ids[-1]}` ({n} IDs)"
        add(f"| {t} | {n} | {shown} |")
    add("")
    add("## Full ID table")
    add("")
    add("| Entity type | ID | Owning file | Status |")
    add("|---|---|---|---|")
    for t, eid in order:
        add(f"| {t} | `{eid}` | {OWNER.get(t, 'design package')} | Specified |")
    add("")
    add("## Notes")
    add("- Every `REQ`, `SCR`, `TC`, `STB`, `NODE`, `OBJ`, `ITM`, `CHN`, `ORD`, `ABL`, `SPC`, `CUR`, `SRC`, `SNK`, `STA`, `KEEP`, `MEM`, `ANM`, `SFX`, `MUS`, `HAP`, `AST`, `FONT`, `POL`, `ASM`, `DEC`, `OQ`, `RSK` and `ETH` ID resolves in its owning file; `tools/validate_package.py` checks uniqueness and cross-file references.")
    add("- `CH-xx` refers to chapters; characters use `CHAR-01..12`; zones/factory wings use `WLD-00..05`; Memory Fragments use `MEM-01..05`; endings are `ENDING-FREE` / `ENDING-OFF`; Robot Cards use `SPC-01..10`; Assembly Bench components use `ITM-01-A1..ITM-10-C6`.")
    add("- No unresolved placeholder IDs are used anywhere in the package.")
    add("")
    (BASE / "registers" / "id-registry.md").write_text("\n".join(L), encoding="utf-8")
    print(f"Wrote registers/id-registry.md ({len(order)} IDs)")

    deliv = [
        ("DEL-001", "GAME-DESIGN.md", "Complete master document rebuilt after all steps", "SKILL", "Written", "All", "Product/design", "All owner files + registers", "Complete summary, registers snapshot, traceability, self-check"),
        ("DEL-002", "PROGRESS.md", "Gate/batch checklist, next action, open counts", "SKILL", "Written", "All", "Producer", "All files", "Current; counts match registers"),
        ("DEL-003", "profile.md", "Game Profile, hypothesis, classification, smallest prototype", "Profile", "Written", "All", "Product/design", "User brief; `DEC-001..003`", "Gate 1 passes"),
        ("DEL-004", "module-activation.md", "Module Activation Report — every module status + reason", "Routing", "Written", "All", "Design lead", "`profile.md`", "19 ACTIVE / 4 N/A / 0 BLOCKED; every catalog module present"),
        ("DEL-005", "reuse-register.csv", "Gate 2 reuse audit — 31 candidates", "Reuse", "Written", "All", "Technical lead", "Workspace/portfolio inspection", "Decisions valid; NEW rows explain reuse failure"),
        ("DEL-006", "mechanics.md", "Core loop, controls, rules, objects, abilities, tutorial, hints, recovery", "Mechanics", "Written", "All", "Game designer", "`levels.json`", "All mechanics criteria met; no-fail rule consistent"),
        ("DEL-007", "reward-map.md", "Six-step colour combo + 30 DM reward/comfort rows", "Game feel", "Written", "All", "UX/audio lead", "`animation-audio.md` IDs", "Every row complete; reduced-motion and colour step present"),
        ("DEL-008", "ethics-audit.md", "Full ethics audit ETH-001..042 covering EQ-01..21", "Ethics", "Written", "All", "Release/legal owner", "All feature files", "42 PASS, 0 FIX; Thank You Test included; build re-audit pending"),
        ("DEL-009", "test-notes.md", "110 test cases, simulators, playtest and Gate 4/6 outcomes", "QA", "Written", "All", "QA lead", "Requirements, risks, content", "Coverage per Standard; HOLD statuses honest"),
        ("DEL-010", "screens-and-ui.md", "22 screens, flow, tokens, components, prefab plan", "UI", "Written", "Standard/Full", "UI lead", "`mechanics.md`, art tokens", "UI criteria met; layout build tests pending"),
        ("DEL-011", "levels.md", "10 fully specified chapters, ability progression, curve, pipeline", "Level design", "Written", "Standard/Full", "Game designer", "`data/levels.json`", "10 samples (top of Standard 5-10); validator PASS"),
        ("DEL-012", "narrative.md", "Premise, cast, arcs, mystery boxes, 40 beats, Memory Fragments, endings", "Narrative", "Written", "Standard/Full", "Narrative lead", "User brief; `levels.json`", "Every beat ≤2 lines; Fragments and endings complete; sensitivity review pending"),
        ("DEL-013", "economy.md", "Gears, balance, unlocks, station tree, simulator results", "Economy", "Written", "Standard/Full", "Economy designer", "`data/economy.json`", "10,000-run simulator PASS; free completion; no softlock"),
        ("DEL-014", "simulation.md", "Deterministic Workshop/ability-gate model, invariants, scenarios", "Simulation", "Written", "Standard/Full", "Technical lead + designer", "`mechanics.md`, `economy.md`", "Entities/update order/invariants/5 scenarios; 2 real PASS, 3 build-pending"),
        ("DEL-015", "ai-procedural.md", "AI/procedural systems", "AI/procedural", "N/A — reason: module NOT APPLICABLE; all content hand-authored, hints deterministic, node ability tags authored, no generation/adaptive AI", "Standard/Full if active", "Design lead", "`module-activation.md`", "N/A — reason recorded"),
        ("DEL-016", "art-assets.md", "Art direction, 2.5D look, contract, budgets, placeholder policy", "Art", "Written", "Standard/Full", "Art director", "`data/asset-register.csv`", "All art criteria met; production/review pending"),
        ("DEL-017", "animation-audio.md", "240 ANMs, 65 SFX bases/126 variants, 27 music, 6 haptics", "Animation/audio", "Written", "Standard/Full", "Audio/UX lead", "`spec_data.py`", "All categories covered; prompts zero missing"),
        ("DEL-018", "monetization.md", "Ads, IAP, live ops", "Monetization", "N/A — reason: module NOT APPLICABLE; premium one-time purchase, no ads/IAP/subscriptions/live ops (`DEC-008`)", "Standard/Full if active", "Product owner", "`module-activation.md`", "N/A — reason recorded"),
        ("DEL-019", "retention.md", "Daily return, streaks, events, notifications, robot maintenance", "Retention", "N/A — reason: module NOT APPLICABLE; no daily rewards, streaks, events, robot-maintenance or notifications (`DEC-009`)", "Standard/Full if active", "Product owner", "`module-activation.md`", "N/A — reason recorded"),
        ("DEL-020", "technical-plan.md", "Unity baseline, 23 systems, save, determinism, budgets, CI, debug strip", "Technical", "Written", "Standard/Full", "Technical lead", "`unity-engineering.md`", "Technical criteria met at design level; build evidence pending"),
        ("DEL-021", "accessibility-localization.md", "Measurable accessibility + English localization plan", "Accessibility", "Written", "Standard/Full", "Accessibility lead", "`screens-and-ui.md` tokens", "All criteria specified; computed contrast; build checks pending"),
        ("DEL-022", "analytics-privacy.md", "Analytics, KPI, consent", "Analytics/privacy", "N/A — reason: module NOT APPLICABLE; no runtime telemetry, accounts or consent-gated data flow; privacy/data inventory in `release-legal.md` §5.3 (`ASM-023`)", "Standard/Full if active", "Release/legal owner", "`module-activation.md`", "N/A — reason recorded"),
        ("DEL-023", "release-legal.md", "Policy summary, store, legal, privacy, licences, production, 90-day plan", "Release/legal", "Written", "Standard/Full", "Producer + legal reviewer", "`registers/policy-register.md`", "Standard checklist complete; trademark/rating/legal sign-off pending"),
        ("DEL-024", "asset-engine.md", "Complete generation prompt pack — 676 generated outputs, zero missing", "Asset prompts", "Written", "All", "Art/audio lead", "`spec_assets.py`, `spec_audio.py`", "Coverage audit PASS; zero missing; zero TEMP-ASSET"),
        ("DEL-025", "registers/*", "Requirements, IDs, assumptions, decisions, open questions, risks, policy, traceability", "SKILL", "Written", "All", "Producer", "All owner files", "Current; 33 REQ, 24 ASM, 22 DEC, 15 OQ, 18 RSK, 16 POL, all 110 tests traced, 1,276 trace rows"),
        ("DEL-026", "data/levels.json", "Machine-readable 10 chapters, 30 chains, 180 components, 49 Build Orders, 40 Repair Nodes, 10 abilities, 10 Robot Cards", "Content", "Written", "Standard/Full", "Game designer", "`content_data.py`", "Schema `robot-merge/1.0`; validator PASS"),
        ("DEL-027", "data/economy.json", "Currencies, sources, stations, keepsakes, totals", "Economy", "Written", "Standard/Full", "Economy designer", "`content_data.py`", "Totals consistent; simulator PASS"),
        ("DEL-028", "data/asset-register.csv", "342 base asset contract rows", "Art", "Written", "Standard/Full", "Art director", "`spec_assets.py`", "All contract fields present; 415 outputs expanded in spec"),
        ("DEL-029", "data/spec.json", "Machine-readable counts and ID lists for assets/anims/audio", "Art/audio", "Written", "Standard/Full", "Tools", "`build_assets.py`", "Counts match owner files and validator (240 ANMs, 108 sheets, 65 SFX bases, 126 variants, 27 music)"),
        ("DEL-030", "tools/*", "Reproducible generators and validators (Python stdlib)", "QA/tools", "Written", "Standard/Full", "Tools/production", "Data files", "content/economy/package validation run PASS"),
        ("DEL-031", "README.md", "Repository entry point, contents, validation commands, status", "SKILL", "Written", "All", "Producer", "All files", "Links valid; status honest"),
        ("DEL-032", "deliverable-manifest.md", "This manifest", "SKILL", "Written", "All", "Producer", "All files", "Every deliverable Written or N/A — reason"),
    ]
    M: list[str] = []
    a = M.append
    a("# Deliverable Manifest")
    a("")
    a("Preset: **Standard**. Every deliverable is `Written` or `N/A — reason`; no blank or planned placeholder rows remain. `N/A` files are not created empty.")
    a("")
    a("| ID | File | Purpose | Module | Status | Preset required | Owner | Dependencies | Acceptance criteria |")
    a("|---|---|---|---|---|---|---|---|---|")
    for row in deliv:
        a("| `" + row[0] + "` | `" + row[1] + "` | " + " | ".join(row[2:]) + " |")
    a("")
    a("**Count:** 32 deliverables — **28 Written**, **4 N/A — reason** (DEL-015 AI/procedural, DEL-018 monetization, DEL-019 retention, DEL-022 analytics/privacy), 0 planned and 0 blocked.")
    a("")
    a("**Additional generated data referenced by active modules:** `data/levels.json`, `data/economy.json`, `data/asset-register.csv`, `data/spec.json`, `tools/*.py`, `README.md`. `deliverable-manifest.md` and `registers/id-registry.md` are supporting outputs generated by `tools/build_registers.py`.")
    a("")
    (BASE / "deliverable-manifest.md").write_text("\n".join(M), encoding="utf-8")
    print("Wrote deliverable-manifest.md (32 rows, 4 N/A)")


if __name__ == "__main__":
    build()
