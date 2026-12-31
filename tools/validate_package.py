#!/usr/bin/env python3
"""Validate the complete Robot Assembly Merge design package (standard library only)."""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(HERE))
import verify_content  # noqa: E402
import simulate_economy  # noqa: E402
import build_test_notes as BT  # noqa: E402
import spec_data as S  # noqa: E402

ERRORS: list[str] = []
CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


def data(rel: str):
    return json.loads(read(rel))


def rows_md(text: str, prefix: str) -> list[str]:
    return [line for line in text.splitlines() if re.match(rf"^\| `?{re.escape(prefix)}-\d", line)]


def first_col(line: str) -> str | None:
    m = re.match(r"^\| `([^`]+)` \|", line)
    return m.group(1) if m else None


def expand_reqs(text: str) -> set[str]:
    found: set[str] = set()
    for part in re.split(r"[;,]", text):
        part = part.strip().replace("`", "")
        m = re.fullmatch(r"REQ-(\d{3})\.\.(?:REQ-)?(\d{3})", part)
        if m:
            found.update(f"REQ-{n:03d}" for n in range(int(m.group(1)), int(m.group(2)) + 1))
        elif re.fullmatch(r"REQ-\d{3}", part):
            found.add(part)
    return found


# ---------------------------------------------------------------------------
# Files
# ---------------------------------------------------------------------------
REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv", "mechanics.md",
    "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md", "narrative.md", "economy.md",
    "simulation.md", "art-assets.md", "animation-audio.md", "technical-plan.md", "accessibility-localization.md",
    "release-legal.md", "asset-engine.md", "deliverable-manifest.md", "data/levels.json", "data/economy.json",
    "data/asset-register.csv", "data/spec.json", "registers/requirements.md", "registers/id-registry.md",
    "registers/assumptions.md", "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv",
]
for rel in REQUIRED:
    p = BASE / rel
    ok(p.is_file() and p.stat().st_size > 0, f"missing or empty required file: {rel}")
for rel in ["README.md", "tools/content_data.py", "tools/verify_content.py", "tools/simulate_economy.py", "tools/build_assets.py",
            "tools/build_levels.py", "tools/build_screens.py", "tools/build_test_notes.py", "tools/build_traceability.py",
            "tools/build_registers.py", "tools/build_master.py", "tools/build_reuse.py", "tools/spec_assets.py", "tools/spec_audio.py",
            "tools/spec_data.py", "tools/validate_package.py"]:
    ok((ROOT / rel).is_file() and (ROOT / rel).stat().st_size > 0, f"missing or empty root file: {rel}")

NA_FILES = ["ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]
for rel in NA_FILES:
    ok(not (BASE / rel).exists(), f"N/A deliverable should not exist: {rel}")

# ---------------------------------------------------------------------------
# Registers and counts
# ---------------------------------------------------------------------------
counts_expected = {"REQ": 33, "ASM": 24, "DEC": 22, "OQ": 15, "RSK": 18, "POL": 16, "ETH": 42, "DM": 30, "DEL": 32}
reg_texts = {
    "REQ": read("registers/requirements.md"), "ASM": read("registers/assumptions.md"),
    "DEC": read("registers/decision-log.md"), "OQ": read("registers/open-questions.md"),
    "RSK": read("registers/risk-register.md"), "POL": read("registers/policy-register.md"),
    "ETH": read("ethics-audit.md"), "DM": read("reward-map.md"), "DEL": read("deliverable-manifest.md"),
}
for prefix, expected in counts_expected.items():
    got = len(rows_md(reg_texts[prefix], prefix))
    ok(got == expected, f"{prefix} count expected {expected}, got {got}")
    if prefix != "DEL":
        ids = [first_col(line) for line in rows_md(reg_texts[prefix], prefix)]
        ok(all(ids), f"{prefix}: some rows lack backticked ID in first column")
        ok(len(ids) == len(set(ids)), f"duplicate IDs in {prefix} register")
        ok(all(i.startswith(prefix + "-") for i in ids), f"{prefix} register contains wrong prefix IDs")

eth_rows = rows_md(reg_texts["ETH"], "ETH")
ok(all("| PASS" in line for line in eth_rows), "some ETH row is not PASS")
eq_seen = set(re.findall(r"EQ-(\d{2})", "\n".join(eth_rows)))
ok({f"{i:02d}" for i in range(1, 22)} <= eq_seen, f"ethics audit EQ coverage mismatch: missing {sorted({f'{i:02d}' for i in range(1,22)} - eq_seen)}")
ok("0 open FIX" in reg_texts["ETH"], "ethics audit must state 0 open FIX")
ok("Thank You Test" in reg_texts["ETH"], "ethics audit missing Thank You Test")
ok("PASS (design)" in reg_texts["ETH"], "ethics audit should separate design-PASS rows where build checks pending")

manifest_rows = rows_md(reg_texts["DEL"], "DEL")
ok(len(manifest_rows) == 32, f"manifest rows expected 32, got {len(manifest_rows)}")
ok(sum(1 for line in manifest_rows if "| N/A — " in line) == 4, "manifest must have 4 N/A rows")
ok(all("| Written |" in line or "| N/A — " in line for line in manifest_rows), "manifest has non-Written/non-N/A row")
ok("no blank or planned placeholder rows remain" in reg_texts["DEL"].lower(), "manifest placeholder statement missing")
for line in manifest_rows:
    cells = [c.strip() for c in line.strip("|").split("|")]
    ok(len(cells) == 9, f"manifest row malformed: {cells[0]}")
    ok(all(cells), f"manifest row has empty cell: {cells[0]}")

reuse_rows = list(csv.DictReader((BASE / "reuse-register.csv").open(encoding="utf-8", newline="")))
ok(len(reuse_rows) == 31, f"reuse rows expected 31, got {len(reuse_rows)}")
ok(all(r["decision"] in {"REUSE", "CONFIGURE", "COMPOSE", "EXTEND", "NEW", "REBUILD"} for r in reuse_rows), "invalid reuse decision value")
COMPONENTS = {r["component_id"] for r in reuse_rows}
ok(len(COMPONENTS) == 31, "duplicate reuse component IDs")
ok(all(r["evidence"].strip() for r in reuse_rows), "reuse row missing evidence")
ok(all("reuse failure" in r["rationale"].lower() for r in reuse_rows if r["decision"] in {"NEW", "REBUILD", "EXTEND"}), "NEW/REBUILD/EXTEND rows missing reuse-failure explanation")
ok(all(r["tests"].strip() and r["limitations"].strip() for r in reuse_rows), "reuse row missing tests/limitations")

# ---------------------------------------------------------------------------
# Content + economy + spec
# ---------------------------------------------------------------------------
try:
    content = verify_content.verify()
    ok(not content["errors"], f"content validator errors: {content['errors'][:3]}")
    ok(content["chapters"] == 10 and content["chains"] == 30 and content["items"] == 180 and content["orders"] == 49 and content["components"] == 116 and content["nodes"] == 40, "content validator headline counts mismatch")
    ok(content["total_min_actions"] == 2028, f"canonical total expected 2028, got {content['total_min_actions']}")
except Exception as exc:  # noqa: BLE001
    ok(False, f"verify_content failed: {exc}")
    content = None

sim = simulate_economy.simulate()
ok(sim["negative"] == 0 and sim["softlocks"] == 0 and sim["duplicates"] == 0 and not sim["failures"], f"economy simulator failed: {sim['failures'][:2]}")
ok(sim["runs"] == 10_000 and sim["all_rooms_restored_runs"] == 10_000 and sim["max_leftover_gr"] == 24, "economy simulator headline mismatch")

spec = data("data/spec.json")
sc = spec["counts"]
ok(sc == S.counts(), f"spec.json counts stale: {sc} vs {S.counts()}")
ok(sc["assets"] == 342 and sc["generated_visual"] == 415 and sc["anim_sheets"] == 108 and sc["anims_total"] == 240, "spec counts headline mismatch (assets/visual/sheets/anims)")
ok(sc["sfx_bases"] == 65 and sc["sfx_outputs"] == 126 and sc["music"] == 27 and sc["haptics"] == 6, "spec counts headline mismatch (sfx/music/haptics)")
ok(sc["procedural_anims"] == 132 and sc["source_only"] == 11 and sc["generated_prompt_outputs"] == 676, "spec counts headline mismatch (procedural/source/prompts)")

asset_rows = list(csv.DictReader((BASE / "data" / "asset-register.csv").open(encoding="utf-8", newline="")))
ok(len(asset_rows) == 342, f"asset register rows expected 342, got {len(asset_rows)}")
ok(len({r["asset_id"] for r in asset_rows}) == 342, "duplicate asset IDs")
contract_fields = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
                   "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check"]
ok(all(r[f].strip() for r in asset_rows for f in contract_fields), "asset register row missing contract field")
ok({r["asset_id"] for r in asset_rows} == set(spec["asset_ids"]), "asset register IDs differ from spec.json")
ok(sum(len(r["variants"].split("; ")) for r in asset_rows) == sc["generated_visual"], "asset variant count != generated visual count")
ok(all("asset-engine.md" in r["generation_prompt"] for r in asset_rows), "asset register generation_prompt should point to asset-engine.md")
ok(sum(1 for r in asset_rows if r["asset_id"].startswith("AST-UI-")) == 54, "UI base asset count mismatch")
ok(sum(1 for r in asset_rows if r["asset_id"].startswith("AST-GP-")) == 183, "GP component/hopper asset count mismatch")
ok(sum(1 for r in asset_rows if r["asset_id"].startswith("AST-GP-") and r["category"].startswith("Component /")) == 180, "Assembly Bench component asset count mismatch")
ok(all("pixelation" not in r["name"].lower() and "placeholder" not in r["name"].lower() for r in asset_rows), "unexpected asset names")

# ---------------------------------------------------------------------------
# Prompt coverage and quality
# ---------------------------------------------------------------------------
engine = read("asset-engine.md")
engine_rows: dict[str, list[str]] = {}
first_cells = {}
for line in engine.splitlines():
    m = re.match(r"^\| `([^`]+)` \|", line)
    if m:
        rid = m.group(1)
        first_cells[rid] = first_cells.get(rid, 0) + 1
        engine_rows.setdefault(rid, []).append(line)
expected_prompt_ids = spec["generated_visual_ids"] + spec["sheet_anim_ids"] + spec["sfx_output_ids"] + spec["music_ids"]
ok(len(expected_prompt_ids) == 676, f"expected prompt id list length {len(expected_prompt_ids)} != 676")
missing = [i for i in expected_prompt_ids if first_cells.get(i, 0) == 0]
dupes = [i for i in expected_prompt_ids if first_cells.get(i, 0) > 1]
ok(not missing, f"missing prompts in asset-engine.md: {missing[:5]} ({len(missing)})")
ok(not dupes, f"duplicate prompt rows in asset-engine.md: {dupes[:5]} ({len(dupes)})")
ok("Coverage result: PASS — zero missing prompts." in engine, "asset-engine missing PASS coverage statement")
ok("| Missing assets | 0 |" in engine and "| Prompt check failures | 0 |" in engine, "asset-engine audit table not zero")
ok(all(first_cells.get(i, 0) == 1 for i in spec["font_ids"] + spec["source_only_ids"]), "source-only IDs missing/duplicated in asset-engine")
ok(all(first_cells.get(i, 0) == 1 for i in spec["procedural_anim_ids"]), "procedural ANM rows missing/duplicated in asset-engine")
for i in expected_prompt_ids:
    line = engine_rows.get(i, [""])[0]
    ok(len(line) > 350, f"prompt row too short for {i}")
    if i.startswith("AST-"):
        ok("Style: 2.5D warm workshop-fable style" in line, f"visual prompt missing style anchor: {i}")
        ok("45-degree" in line and "#1B2438" in line, f"visual prompt missing light/outline tokens: {i}")
        ok("Exclude:" in line, f"visual prompt missing negative prompt: {i}")
    elif i.startswith("ANM-CHAR-"):
        ok("6-frame 2D character animation sprite sheet" in line and "3 columns x 2 rows" in line, f"character sheet prompt missing frame/sheet spec: {i}")
    elif i.startswith("SFX-"):
        ok("48 kHz 24-bit WAV" in line and "Exclude:" in line and "LUFS" in line, f"SFX prompt missing format/loudness/exclude: {i}")
    elif i.startswith("MUS-"):
        ok("Compose an original game music track" in line and "BPM" in line and "Exclude:" in line, f"music prompt missing format/exclude: {i}")
ok("TEMP-ASSET" not in "".join(first_cells), "TEMP-ASSET ID appears as a prompt row")
ok("TEMP-ASSET" not in "".join(r["asset_id"] + r["name"] for r in asset_rows), "TEMP-ASSET in asset register")
ok("676" in engine and "415" in engine and "108" in engine and "126" in engine and "27" in engine, "asset-engine summary numbers missing")

aa = read("animation-audio.md")
ok(len(re.findall(r"^\| `ANM-[A-Z]+-\d{3}` \|", aa, re.M)) == 240, f"animation-audio ANM rows != 240: {len(re.findall(r'^\\| `ANM-[A-Z]+-\\d{3}` \\|', aa, re.M))}")
ok(len(re.findall(r"^\| `SFX-[A-Z]+-\d{3}` \|", aa, re.M)) == 65, "animation-audio SFX base rows != 65")
ok(len(re.findall(r"^\| `MUS-\d{3}` \|", aa, re.M)) == 27, "animation-audio MUS rows != 27")
ok(len(re.findall(r"^\| `HAP-\d{3}` \|", aa, re.M)) == 6, "animation-audio HAP rows != 6")
for needle in ["Robot Assembly Merge — The Robots Nobody Wanted", "Reduced-motion mode", "Photosensitivity and motion safety", "Sound-off mode", "Quiet dips", "-16 LUFS", "3 flashes per second", "8 px", "6 px", "SFX-BENCH-005..009"]:
    ok(needle in aa, f"animation-audio missing required section/rule: {needle}")

# ---------------------------------------------------------------------------
# Screens, narrative, requirements and tests
# ---------------------------------------------------------------------------
screens_doc = read("screens-and-ui.md")
screen_ids = re.findall(r"^### (SCR-[A-Z]+-\d{2}) —", screens_doc, re.M)
ok(len(screen_ids) == 22 and len(set(screen_ids)) == 22, f"screens expected 22 unique, got {len(screen_ids)} / {len(set(screen_ids))}")
for sid in screen_ids:
    sec = screens_doc.split(f"### {sid} —")[1].split("### ")[0]
    for field in ["Purpose", "Requirement IDs", "Preconditions", "Layout", "Elements (asset IDs)", "States", "Actions", "Animations in/out", "Sounds", "Back behaviour", "Edge cases", "Accessibility"]:
        ok(f"| {field} |" in sec, f"{sid} missing screen field: {field}")
ok("N/A — no runtime analytics" in screens_doc, "screens doc should state analytics N/A")
for f in ["WCAG", "4.5:1", "3:1", "Reduced Motion", "Sound-off", "48 dp", "150%", "colourblind", "Photosensitivity", "Captions", "Screen reader", "ability"]:
    ok(f.lower() in read("accessibility-localization.md").lower(), f"accessibility doc missing: {f}")

narr = read("narrative.md")
story_section = narr.split("## 5. Story delivery table")[1].split("### 5.1")[0]
stb_rows = rows_md(story_section, "STB")
ok(len(stb_rows) == 40, f"narrative delivery rows expected 40, got {len(stb_rows)}")
stb_ids = {first_col(l) for l in stb_rows}
for line in stb_rows:
    cells = [c.strip() for c in line.strip("|").split("|")]
    ok(len(cells) >= 7, f"malformed story row: {line[:60]}")
    ok(cells[4] == "Yes" or "mandatory choice" in cells[4], f"story beat must be skippable or marked mandatory choice: {cells[0]}")
    if cells[0] != "`STB-040`":
        ok(cells[3].count('" / "') == 1, f"story row should contain two quoted short lines: {cells[0]}")
ok("No — mandatory choice" in story_section, "STB-039 must be marked mandatory choice")
for m in ["MEM-01", "MEM-02", "MEM-03", "MEM-04", "MEM-05", "ENDING-FREE", "ENDING-OFF", "The First Spark", "The Perfection Protocol", "The Empty Line", "The Hidden Core", "The Question", "The Imperfect Dawn", "The Quiet Workshop", "Patch", "Skylark", "Echo", "Glow", "Hum", "Tug", "Grit", "Bumper", "Lift"]:
    ok(m in narr, f"narrative missing required element: {m}")
for ch in ["CHAR-01", "CHAR-02", "CHAR-03", "CHAR-04", "CHAR-05", "CHAR-06", "CHAR-07", "CHAR-08", "CHAR-09", "CHAR-10", "CHAR-11", "CHAR-12"]:
    ok(f"`{ch}`" in narr, f"narrative cast missing {ch}")

req_rows = rows_md(reg_texts["REQ"], "REQ")
req_ids = {first_col(l) for l in req_rows}
ok(len(req_ids) == 33, "REQ id count mismatch")
for line in req_rows:
    cells = [c.strip() for c in line.strip("|").split("|")]
    ok(len(cells) == 9, f"REQ row malformed: {cells[0]}")
    ok(all(cells), f"REQ row empty cell: {cells[0]}")
    ok(cells[3] in {"P0", "P1", "P2", "P3"}, f"REQ invalid priority: {cells[0]} {cells[3]}")

ok(len(BT.CASES) == 110, f"test cases expected 110, got {len(BT.CASES)}")
tc_ids = [c["id"] for c in BT.CASES]
tc_set = set(tc_ids)
ok(len(tc_ids) == len(tc_set), "duplicate TC IDs")
ok(all(c["steps"] and c["expect"] and c["pre"] for c in BT.CASES), "test case missing steps/expect/preconditions")
ok(all(c["prio"] in {"P0", "P1", "P2", "P3"} for c in BT.CASES), "invalid test priority")
ok(all(c["type"] in {"manual", "automated", "both"} for c in BT.CASES), "invalid test type")
test_doc = read("test-notes.md")
ok(all(f"`{t}`" in test_doc for t in tc_ids), "test-notes.md missing a test case row")
ok("HOLD — awaiting prototype test results" in test_doc and "HOLD — verification pending" in test_doc, "test-notes missing HOLD outcomes")
ok("110" in test_doc, "test-notes missing case count")
ok("TC-ABL-001" in test_doc and "TC-ABL-002" in test_doc and "TC-ABL-003" in test_doc, "test-notes missing ability test cases")

# Traceability
trace = list(csv.DictReader((BASE / "registers" / "traceability.csv").open(encoding="utf-8", newline="")))
ok(len(trace) == 1276, f"traceability rows expected 1276, got {len(trace)}")
ok(list(trace[0].keys()) == ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"], "traceability header mismatch")
seen_entities: set[tuple[str, str]] = set()
for r in trace:
    key = (r["entity_type"], r["entity_id"])
    ok(key not in seen_entities, f"duplicate traceability entity: {key}")
    seen_entities.add(key)
    ok(r["design_id"].strip() and r["system_id"].strip() and r["asset_or_data_id"].strip(), f"trace row missing design/system/asset: {r['entity_id']}")
    reqs = expand_reqs(r["requirement_id"])
    ok(reqs and reqs <= req_ids, f"trace row unresolved requirement: {r['entity_id']} -> {r['requirement_id']}")
    tests = [t.strip() for t in r["test_id"].split(";") if t.strip()]
    ok(tests, f"trace row missing test: {r['entity_id']}")
    for t in tests:
        ok(t in tc_set, f"trace row unresolved test: {r['entity_id']} -> {t}")
    comps = [x.strip() for x in r["component_id"].split(";") if x.strip()]
    ok(comps, f"trace row missing component: {r['entity_id']}")
    for c_ in comps:
        ok(c_ == "N/A — process" or c_ in COMPONENTS, f"trace row unresolved component: {r['entity_id']} -> {c_}")
ok(sum(1 for r in trace if r["entity_type"] == "requirement") == 33, "traceability must have 33 requirement rows")
ok(req_ids <= set().union(*(expand_reqs(r["requirement_id"]) for r in trace if r["entity_type"] == "requirement")), "not all requirements traced")
ok({r["entity_id"] for r in trace if r["entity_type"] == "test_case"} == tc_set, "not all test cases traced")
for r in trace:
    if r["entity_type"] == "requirement":
        for t in [x.strip() for x in r["test_id"].split(";") if x.strip()]:
            ok(t in tc_set, f"requirement {r['entity_id']} references missing test {t}")
for fam, count in [("screen", 22), ("chapter", 10), ("chain", 30), ("item", 180), ("build_order", 49), ("run_node", 40),
                   ("ability", 10), ("robot_card", 10), ("story_beat", 40), ("asset", 342), ("animation", 240),
                   ("sfx", 65), ("music", 27), ("haptic", 6), ("policy", 16), ("station_upgrade", 15),
                   ("keepsake", 5), ("test_case", 110), ("excluded_system", 5)]:
    got = sum(1 for r in trace if r["entity_type"] == fam)
    ok(got == count, f"traceability family {fam} expected {count}, got {got}")

idreg = read("registers/id-registry.md")
idreg_ids = set(re.findall(r"^\| [a-z_]+ \| `([^`]+)` \|", idreg, re.M))
ok(len(idreg_ids) == len(seen_entities), f"id-registry unique ID count {len(idreg_ids)} != traceability {len(seen_entities)}")
ok({eid for _, eid in seen_entities} <= idreg_ids, "id-registry missing entity IDs from traceability")

# Cross-document ID references
docs = [p for p in BASE.glob("*.md")] + [p for p in (BASE / "registers").glob("*.md")]
corpus = "\n".join(p.read_text(encoding="utf-8") for p in docs)
sets = {
    "REQ": req_ids, "ASM": {first_col(l) for l in rows_md(reg_texts["ASM"], "ASM")},
    "DEC": {first_col(l) for l in rows_md(reg_texts["DEC"], "DEC")}, "OQ": {first_col(l) for l in rows_md(reg_texts["OQ"], "OQ")},
    "RSK": {first_col(l) for l in rows_md(reg_texts["RSK"], "RSK")}, "POL": {first_col(l) for l in rows_md(reg_texts["POL"], "POL")},
    "ETH": {first_col(l) for l in rows_md(reg_texts["ETH"], "ETH")}, "DM": {first_col(l) for l in rows_md(reg_texts["DM"], "DM")},
    "STB": stb_ids, "TC": tc_set, "SCR": set(screen_ids),
    "ANM": set(spec["anim_ids"]), "SFX": set(spec["sfx_base_ids"]), "MUS": set(spec["music_ids"]), "HAP": set(spec["haptic_ids"]),
    "AST": set(spec["asset_ids"]) | set(spec["source_only_ids"]) | set(spec["font_ids"]), "FONT": set(spec["font_ids"]),
    "CHAR": {f"CHAR-{i:02d}" for i in range(1, 13)}, "ABL": {f"ABL-{i:02d}" for i in range(1, 11)},
    "SPC": {f"SPC-{i:02d}" for i in range(1, 11)}, "MEM": {f"MEM-{i:02d}" for i in range(1, 6)},
    "WLD": {"WLD-00", "WLD-01", "WLD-02", "WLD-03", "WLD-04", "WLD-05"},
}
for prefix, valid in sets.items():
    if prefix == "SFX":
        found = set(re.findall(r"SFX-(?:UI|BENCH|RUN|WORKSHOP|CHAR|AMB)-\d{3}", corpus))
    elif prefix == "AST":
        found = set(re.findall(r"AST-(?:UI|CHAR|HUB|WORLD|SET|MEM|GP|VFX|STORE|FONT|SHOT|VIDEO)-\d{3}", corpus))
    elif prefix == "CHAR":
        found = set(re.findall(r"(?<!AST-)CHAR-\d{2}\b", corpus))
    elif prefix == "SCR":
        found = set(re.findall(r"(?<!ANM-)SCR-[A-Z]+-\d{2}\b", corpus))
    elif prefix == "FONT":
        found = set(re.findall(r"(?<!AST-)FONT-\d{3}\b", corpus))
    elif prefix == "ABL":
        found = set(re.findall(r"(?<!TC-)ABL-\d{2}\b", corpus))
    elif prefix == "MEM":
        found = set(re.findall(r"(?<!AST-)MEM-\d{2}\b", corpus))
    elif prefix in {"SPC", "WLD"}:
        found = set(re.findall(rf"(?<![A-Z-]){prefix}-\d{{2}}\b", corpus))
    else:
        found = set(re.findall(rf"{prefix}-\d{{3}}", corpus))
    unknown = sorted(x for x in found if x not in valid)
    ok(not unknown, f"unresolved {prefix} references in docs: {unknown[:8]}")

bad_patterns = [r"\bTBD\b", r"\btbd\b", r"\bTODO\b", r"\betc\.", r"\band so on\b", r"\?\s*no\b", r"\?\s*none\b", r"\?\s*not needed\b"]
stale_terms = ["Bubble Aquarium", "Tide Table", "Discovery Lens", "Tide Credits", "Perfect Tide", "Biolumen", "Bubble Ark",
               "ENDING-AWAKE", "ENDING-KEEPER", "SCR-TABLE", "SCR-DIVE", "SCR-ARK", "SCR-CHART", "SCR-FRAGMENT", "HAB-0", "BAM-"]
check_files = list(BASE.glob("*.md")) + list((BASE / "registers").glob("*.md")) + [ROOT / "README.md"]
for p in check_files:
    text = p.read_text(encoding="utf-8")
    for pat in bad_patterns:
        ok(not re.search(pat, text), f"forbidden placeholder/scratch pattern {pat} found in {p.relative_to(ROOT)}")
    if p.name != "id-registry.md":
        for term in stale_terms:
            if term == "HAB-0":
                hit = re.search(r"\bHAB-0\d\b", text)
            elif term == "BAM-":
                hit = re.search(r"\bBAM-[A-Z]", text)
            else:
                hit = term in text
            ok(not hit, f"stale/source-package term {term!r} found in {p.relative_to(ROOT)}")
for p in (BASE / "data").glob("*.json"):
    text = p.read_text(encoding="utf-8")
    for pat in bad_patterns:
        ok(not re.search(pat, text), f"forbidden placeholder/scratch pattern {pat} found in {p.relative_to(ROOT)}")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for link in re.findall(r"\]\(([^)]+)\)", readme):
    if link.startswith(("http://", "https://", "#")):
        continue
    target = (ROOT / link.split("#")[0]).resolve()
    ok(target.exists(), f"README link target does not exist: {link}")

progress = read("PROGRESS.md")
ok("HOLD — awaiting prototype test results" in progress and "HOLD — verification pending" in progress, "PROGRESS missing honest HOLD statuses")
ok("C:\\Work\\Game-dev\\robot-assembly-merge\\.docs\\gameplan\\" in progress, "PROGRESS missing absolute output root")
ok("Gate 4 — Prototype result | HOLD" in progress, "PROGRESS Gate 4 must be HOLD")
ok("Gate 6 — Release readiness and handoff | HOLD" in progress, "PROGRESS Gate 6 must be HOLD")
master = read("GAME-DESIGN.md")
ok("## 19. Final self-check" in master and "## 20. Handoff and next actions" in master and "## 18. Register snapshots" in master, "GAME-DESIGN missing required sections")
ok("0 open FIX" in master and "HOLD — awaiting prototype test results" in master and "HOLD — verification pending" in master, "GAME-DESIGN missing honest status")

economy_doc = read("economy.md")
for needle in ["196 GR", "200", "250", "10,000", "zero soft locks", "24 GR"]:
    ok(needle in economy_doc, f"economy.md missing key number/statement: {needle}")
levels_doc = read("levels.md")
for needle in ["CH-01", "CH-10", "2,028", "49 Build Orders", "40 Repair Nodes", "180 globally unique", "ABL-10"]:
    ok(needle in levels_doc, f"levels.md missing: {needle}")
release_doc = read("release-legal.md")
for needle in ["16 rows", "90-day", "no data collected", "SIL Open Font License 1.1"]:
    ok(needle in release_doc, f"release-legal.md missing: {needle}")

status = "PASS" if not ERRORS else "FAIL"
result = {"status": status, "checks": CHECKS, "errors": len(ERRORS), "error_details": ERRORS[:60],
          "files": len([q for q in BASE.rglob("*") if q.is_file()]) + 1, "timestamp": "2026-12-31"}
(BASE / "data" / "validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
if ERRORS:
    print(f"FAIL — {len(ERRORS)} errors out of {CHECKS} checks")
    for e in ERRORS[:80]:
        print(" -", e)
    raise SystemExit(1)
print(f"PASS — {CHECKS:,} checks across {result['files']} package files; 0 errors")
