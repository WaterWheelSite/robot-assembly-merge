#!/usr/bin/env python3
"""Build registers/traceability.csv linking requirements, designs, systems, components, assets/data and tests."""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / ".docs" / "gameplan"
sys.path.insert(0, str(HERE))
import spec_data as S  # noqa: E402
import build_test_notes as BT  # noqa: E402

FIELDS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]
ROWS: list[dict] = []


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


def add(etype: str, eid: str, reqs: str, design: str, systems: str, comps: str, assets: str, tests: str, status: str = "Specified", evidence: str = "design package") -> None:
    ROWS.append({"entity_type": etype, "entity_id": eid, "requirement_id": reqs, "design_id": design, "system_id": systems,
                 "component_id": comps, "asset_or_data_id": assets, "test_id": tests, "status": status, "evidence": evidence})


levels = json.loads(read("data/levels.json"))
spec = json.loads(read("data/spec.json"))
req_text = read("registers/requirements.md")
req_ids = set(re.findall(r"^\| `(REQ-\d{3})` \|", req_text, re.M))

REQ_MAP = {
    "REQ-001": ("mechanics.md#3.1", "SYS-MERGE-01", "RAM-MERGE-RULES", "data/levels.json; data/spec.json"),
    "REQ-002": ("mechanics.md#3.5", "SYS-MERGE-01", "RAM-MERGE-RULES;RAM-INVENTORY", "data/levels.json#grid"),
    "REQ-003": ("mechanics.md#3.2", "SYS-MERGE-01;SYS-CONTENT-01", "RAM-MERGE-RULES;RAM-INVENTORY", "data/levels.json#chains; data/asset-register.csv"),
    "REQ-004": ("mechanics.md#3.1", "SYS-ORDER-01;SYS-ECON-01", "RAM-ORDER-TRACKER;RAM-ECON", "data/levels.json#orders"),
    "REQ-005": ("mechanics.md#3.4", "SYS-GATE-01;SYS-RUN-01", "RAM-GATE;RAM-RUN;RAM-ABILITIES", "data/levels.json#abilities"),
    "REQ-006": ("mechanics.md#3.1", "SYS-RUN-01;SYS-STORY-01", "RAM-RUN;RAM-ABILITIES;RAM-STORY", "data/levels.json#hotspots"),
    "REQ-007": ("mechanics.md#3.2", "SYS-ORDER-01;SYS-ECON-01", "RAM-ORDER-TRACKER;RAM-ECON", "data/economy.json#sources"),
    "REQ-008": ("mechanics.md#7", "SYS-HINT-01;SYS-MERGE-01", "RAM-HINT-SOLVER;RAM-MERGE-RULES", "data/levels.json"),
    "REQ-009": ("mechanics.md#6", "SYS-TUTORIAL-01;SYS-UI-01", "RAM-TUTORIAL;RAM-UI-STACK", "data/levels.json#CH-01"),
    "REQ-010": ("technical-plan.md#3", "SYS-SAVE-01", "RAM-SAVE", "data/levels.json; data/economy.json"),
    "REQ-011": ("mechanics.md#3.4;narrative.md#5.1", "SYS-FINAL-01;SYS-SAVE-01", "RAM-FINAL;RAM-SAVE", "AST-SET-011;AST-SET-012;AST-UI-026"),
    "REQ-012": ("economy.md#5", "SYS-FREEROAM-01;SYS-RUN-01", "RAM-FREEROAM;RAM-RUN", "data/economy.json#rooms"),
    "REQ-013": ("levels.md#1", "SYS-CONTENT-01", "RAM-CONTENT", "data/levels.json"),
    "REQ-014": ("narrative.md#5", "SYS-STORY-01", "RAM-STORY", "narrative.md; data/levels.json"),
    "REQ-015": ("narrative.md#2.1", "SYS-STORY-01;SYS-WORKSHOP-01", "RAM-STORY;RAM-WORKSHOP", "AST-MEM-001..005"),
    "REQ-016": ("levels.md#2", "SYS-CONTENT-01", "RAM-CONTENT", "data/levels.json"),
    "REQ-017": ("screens-and-ui.md#7", "SYS-UI-01;SYS-CONTENT-01", "RAM-UI-STACK;RAM-CONTENT", "AST-UI-016"),
    "REQ-018": ("economy.md#4", "SYS-FINAL-01;SYS-WORKSHOP-01", "RAM-FINAL;RAM-WORKSHOP", "data/economy.json#rooms"),
    "REQ-019": ("economy.md#2", "SYS-ECON-01;SYS-STATION-01", "RAM-ECON;RAM-STATION", "data/economy.json"),
    "REQ-020": ("economy.md#7", "SYS-ECON-01;SYS-STATION-01", "RAM-ECON;RAM-STATION", "data/economy.json"),
    "REQ-021": ("economy.md#5", "SYS-STATION-01;SYS-WORKSHOP-01", "RAM-STATION;RAM-WORKSHOP", "data/economy.json#rooms"),
    "REQ-022": ("economy.md#6", "SYS-ECON-01;SYS-SAVE-01", "RAM-ECON;RAM-SAVE", "data/economy.json"),
    "REQ-023": ("screens-and-ui.md#1", "SYS-UI-01;SYS-ANIM-01", "RAM-UI-STACK;RAM-ANIM", "AST-UI-001..055; screens-and-ui.md"),
    "REQ-024": ("art-assets.md#2", "SYS-ART-01;SYS-ANIM-01", "RAM-ANIM;RAM-CONTENT", "data/asset-register.csv; asset-engine.md"),
    "REQ-025": ("animation-audio.md#2", "SYS-ANIM-01;SYS-AUDIO-01;SYS-FX-01", "RAM-ANIM;RAM-AUDIO;RAM-FX", "data/spec.json; asset-engine.md"),
    "REQ-026": ("asset-engine.md#11", "SYS-TOOLS-01", "PORTFOLIO-TOOLS", "asset-engine.md; data/asset-register.csv"),
    "REQ-027": ("accessibility-localization.md#1", "SYS-UI-01;SYS-A11Y-01", "RAM-UI-STACK;RAM-A11Y", "screens-and-ui.md; AST-UI-*"),
    "REQ-028": ("technical-plan.md#5", "SYS-PLATFORM-01;SYS-SAVE-01;SYS-ANIM-01", "RAM-PLATFORM;RAM-SAVE", "technical-plan.md; data/spec.json"),
    "REQ-029": ("accessibility-localization.md#1", "SYS-A11Y-01;SYS-FX-01;SYS-UI-01", "RAM-A11Y;RAM-FX;RAM-UI-STACK", "screens-and-ui.md#3; data/asset-register.csv"),
    "REQ-030": ("accessibility-localization.md#2", "SYS-UI-01;SYS-A11Y-01", "RAM-UI-STACK;RAM-A11Y", "AST-FONT-001;AST-FONT-002; localization tables"),
    "REQ-031": ("test-notes.md#2", "SYS-QA-01;SYS-TOOLS-01", "PORTFOLIO-TOOLS;N/A — process", "test-notes.md; data/spec.json"),
    "REQ-032": ("ethics-audit.md", "SYS-ETHICS-01", "RAM-PLATFORM", "ethics-audit.md; data/economy.json"),
    "REQ-033": ("release-legal.md", "SYS-RELEASE-01", "N/A — process", "registers/policy-register.md; release-legal.md"),
}

# 1. Requirements
for line in req_text.splitlines():
    m = re.match(r"^\| `(REQ-\d{3})` \| .*? \| .*? \| .*? \| .*? \| .*? \| .*? \| ([^|]+) \|", line)
    if not m:
        continue
    rid, tests = m.group(1), " ".join(m.group(2).split()).replace("`", "")
    design, systems, comps, data = REQ_MAP[rid]
    add("requirement", rid, rid, design, systems, comps, data, tests, "Specified", "requirements.md + owner files")

# 2. Screens
screen_names = dict(re.findall(r"^### (SCR-[A-Z]+-\d{2}) — ([^\n]+)$", read("screens-and-ui.md"), re.M))
screen_req = {"SCR-BOOT-01": "REQ-023;REQ-028", "SCR-MENU-01": "REQ-023;REQ-017", "SCR-WORKSHOP-01": "REQ-023;REQ-017;REQ-021",
              "SCR-WORKSHOP-02": "REQ-019;REQ-021;REQ-023", "SCR-WORKSHOP-03": "REQ-019;REQ-021", "SCR-WORKBOARD-01": "REQ-017;REQ-005",
              "SCR-BENCH-01": "REQ-001..009;REQ-023", "SCR-BENCH-02": "REQ-008;REQ-009;REQ-023", "SCR-BENCH-03": "REQ-008",
              "SCR-RUN-01": "REQ-005;REQ-006", "SCR-RUN-02": "REQ-014", "SCR-RUN-03": "REQ-015",
              "SCR-RUN-04": "REQ-006;REQ-023", "SCR-RUN-05": "REQ-011", "SCR-RESULT-01": "REQ-006;REQ-007",
              "SCR-RESULT-02": "REQ-011;REQ-014", "SCR-SYS-01": "REQ-029;REQ-030", "SCR-SYS-02": "REQ-015;REQ-018",
              "SCR-SYS-03": "REQ-030;REQ-033", "SCR-SYS-04": "REQ-009", "SCR-SYS-05": "REQ-023", "SCR-SYS-06": "REQ-008"}
for sid, name in screen_names.items():
    add("screen", sid, screen_req.get(sid, "REQ-023"), f"screens-and-ui.md#{sid}", "SYS-UI-01", "RAM-UI-STACK",
        "screens-and-ui.md; AST-UI-*", "TC-UI-001;TC-NAV-001;TC-A11Y-005")

# 3. Chapters, chains, items, Build Orders, Repair Nodes, abilities, Robot Cards
for ch in levels["chapters"]:
    add("chapter", ch["id"], "REQ-003;REQ-006;REQ-013;REQ-016", f"levels.md#5.{ch['index']}", "SYS-CONTENT-01;SYS-ORDER-01", "RAM-CONTENT",
        f"data/levels.json#{ch['id']}", "TC-DAT-001;TC-DAT-002;TC-GP-009;TC-GP-010;TC-GP-011", "Specified", "verify_content.py PASS")
    for d in ch["orders"]:
        add("build_order", d["id"], "REQ-004;REQ-005;REQ-013", f"levels.md#{ch['id']}", "SYS-ORDER-01", "RAM-ORDER-TRACKER",
            f"data/levels.json#{d['id']} ({d['robot']})", "TC-GP-007;TC-GP-008;TC-DAT-001", "Specified", "verify_content.py PASS")
    for h in ch["hotspots"]:
        extra = "TC-ABL-003" if h["ability"] != "NONE" else "TC-GP-010"
        add("run_node", h["id"], "REQ-006;REQ-013;REQ-014", f"levels.md#{ch['id']}; narrative.md#{h['name']}", "SYS-RUN-01", "RAM-RUN",
            f"data/levels.json#{h['id']}; {h['ability']}", f"TC-GP-010;TC-ABL-002;{extra}", "Specified", "verify_content.py PASS")
for ab in levels["abilities"]:
    add("ability", ab["id"], "REQ-005;REQ-006;REQ-013", "levels.md#4", "SYS-ABILITIES-01", "RAM-ABILITIES",
        f"data/levels.json#{ab['id']} ({ab['name']}, {ab['robot']})", "TC-ABL-001;TC-ABL-002;TC-ABL-003", "Specified", "verify_content.py PASS")
for sp in levels["species"]:
    add("robot_card", sp["id"], "REQ-006;REQ-013;REQ-014", "levels.md#4", "SYS-ORDER-01;SYS-WORKSHOP-01", "RAM-ORDER-TRACKER;RAM-WORKSHOP",
        f"data/levels.json#{sp['id']} ({sp['name']})", "TC-ABL-001;TC-GP-011", "Specified", "verify_content.py PASS")
for chain in levels["chains"]:
    add("chain", chain["id"], "REQ-003;REQ-013", "levels.md#3", "SYS-CONTENT-01;SYS-MERGE-01", "RAM-MERGE-RULES;RAM-CONTENT",
        f"data/levels.json#{chain['id']}", "TC-DAT-001;TC-GP-001;TC-GP-005", "Specified", "verify_content.py PASS")
item_counter = 0
for ch in levels["chapters"]:
    for chain in [c for c in levels["chains"] if c["chapter"] == ch["id"]]:
        for item in chain["items"]:
            item_counter += 1
            add("item", item["id"], "REQ-001;REQ-003;REQ-013", "levels.md#3", "SYS-MERGE-01;SYS-CONTENT-01", "RAM-MERGE-RULES",
                f"AST-GP-{item_counter:03d}; data/levels.json#{item['id']} ({item['name']})", "TC-GP-001;TC-DAT-001;TC-ART-001", "Specified", "verify_content.py PASS")

# 4. Economy entities
add("resource", "CUR-01", "REQ-019;REQ-020", "economy.md#2", "SYS-ECON-01", "RAM-ECON", "data/economy.json#CUR-01", "TC-PRG-001;TC-PRG-006;TC-ECN-001")
add("resource", "CUR-02", "REQ-006;REQ-019", "economy.md#2", "SYS-ORDER-01", "RAM-ORDER-TRACKER", "data/economy.json#CUR-02", "TC-GP-011;TC-PRG-002")
add("resource", "COL-01", "REQ-015", "narrative.md#2.1", "SYS-STORY-01", "RAM-STORY", "AST-MEM-001..005", "TC-NAR-006")
for sid, req, tests in [("SRC-01", "REQ-004;REQ-019", "TC-PRG-001;TC-GP-007"), ("SRC-02", "REQ-006;REQ-019", "TC-GP-011;TC-PRG-001"), ("SRC-03", "REQ-007;REQ-019", "TC-GP-012;TC-PRG-002")]:
    add("economy_source", sid, req, "economy.md#3.1", "SYS-ECON-01", "RAM-ECON", f"data/economy.json#sources; economy.md#{sid}", tests, "Specified", "simulate_economy.py PASS")
add("economy_sink", "SNK-01", "REQ-019;REQ-021", "economy.md#3.2", "SYS-STATION-01", "RAM-STATION", "data/economy.json#rooms", "TC-PRG-003;TC-ECN-001", "Specified", "simulate_economy.py PASS")
add("economy_sink", "SNK-02", "REQ-019;REQ-021", "economy.md#5.1", "SYS-STATION-01", "RAM-STATION", "data/economy.json#keepsakes", "TC-PRG-007;TC-UI-010", "Specified", "simulate_economy.py PASS")
for room in levels["rooms"]:
    for t in room["tiers"]:
        add("station_upgrade", f"{room['id']}-T{t['tier']}", "REQ-019;REQ-021", "economy.md#5", "SYS-STATION-01;SYS-WORKSHOP-01", "RAM-STATION",
            f"data/economy.json#{room['id']}; AST-HUB-*", "TC-PRG-003;TC-PRG-004;TC-UI-004", "Specified", "simulate_economy.py PASS")
for k in levels["keepsakes"]:
    add("keepsake", k["id"], "REQ-019;REQ-021", "economy.md#5.1", "SYS-STATION-01;SYS-WORKSHOP-01", "RAM-STATION", f"data/economy.json#{k['id']}; AST-HUB-031..035", "TC-PRG-007;TC-UI-010")

# 5. Story beats
narr = read("narrative.md")
stb_rows = re.findall(r"^\| `(STB-\d{3})` \| ([^|]+) \|", narr, re.M)
for stb, where in stb_rows:
    screens_ref = re.findall(r"SCR-[A-Z]+-\d{2}", where)
    add("story_beat", stb, "REQ-014", f"narrative.md#{stb}", "SYS-STORY-01", "RAM-STORY", f"narrative.md; {screens_ref[0] if screens_ref else 'SCR-RUN-02'}", "TC-NAR-001;TC-NAR-002")

# 6. Animations, SFX, music, haptics
for an in S.ANIMS:
    aid = an["id"]
    if an["generated"]:
        tests, comp, asset = "TC-ANI-002", "RAM-ANIM", f"{aid}-sheet"
    elif aid.startswith("ANM-UI-"):
        tests, comp, asset = "TC-ANI-003;TC-ANI-006", "RAM-ANIM", "data/spec.json#" + aid
    elif aid.startswith("ANM-VFX-"):
        tests, comp, asset = "TC-ANI-005;TC-ANI-006", "RAM-FX", "AST-VFX-*; data/spec.json#" + aid
    elif aid.startswith("ANM-AMB-"):
        tests, comp, asset = "TC-ANI-004;TC-ANI-006", "RAM-ANIM", "AST-WORLD-*/AST-HUB-*; data/spec.json#" + aid
    elif aid.startswith("ANM-RUN-"):
        tests, comp, asset = "TC-ANI-001;TC-ABL-002;TC-ANI-006", "RAM-RUN", "AST-WORLD-*; data/spec.json#" + aid
    elif aid.startswith("ANM-BENCH-"):
        tests, comp, asset = "TC-ANI-001;TC-ANI-005;TC-ANI-006", "RAM-MERGE-RULES", "AST-GP-*; data/spec.json#" + aid
    else:
        tests, comp, asset = "TC-ANI-001;TC-ANI-006", "RAM-ANIM", "data/spec.json#" + aid
    add("animation", aid, "REQ-025", "animation-audio.md#2", "SYS-ANIM-01", comp, asset, tests)
for s in S.SFX:
    add("sfx", s["id"], "REQ-025", "animation-audio.md#3", "SYS-AUDIO-01", "RAM-AUDIO", f"data/spec.json#{s['id']}", "TC-AUD-001;TC-AUD-002;TC-AUD-003;TC-A11Y-006")
for m in S.MUSIC:
    add("music", m["id"], "REQ-025", "animation-audio.md#4", "SYS-AUDIO-01", "RAM-AUDIO", f"data/spec.json#{m['id']}", "TC-AUD-003;TC-AUD-004")
for h in S.HAPTICS:
    add("haptic", h[0], "REQ-025;REQ-029", "animation-audio.md#5.1", "SYS-AUDIO-01;SYS-A11Y-01", "RAM-AUDIO;RAM-A11Y", f"data/spec.json#{h[0]}", "TC-A11Y-003")

# 7. Assets (base)
for a in S.ASSETS:
    aid = a["asset_id"]
    if aid.startswith("AST-STORE-"):
        tests, req = "TC-REL-002;TC-ART-001", "REQ-024;REQ-033"
    elif aid.startswith("AST-GP-"):
        tests, req = "TC-ART-001;TC-GP-001", "REQ-001;REQ-003;REQ-024"
    elif aid.startswith("AST-CHAR-"):
        tests, req = "TC-ART-001;TC-ANI-002", "REQ-024;REQ-025"
    elif aid.startswith("AST-MEM-"):
        tests, req = "TC-ART-001;TC-NAR-006", "REQ-015;REQ-024"
    elif aid.startswith("AST-UI-"):
        tests, req = "TC-ART-001;TC-UI-001;TC-A11Y-001", "REQ-023;REQ-024"
    else:
        tests, req = "TC-ART-001", "REQ-024"
    add("asset", aid, req, "art-assets.md#4", "SYS-ART-01", "RAM-ANIM;RAM-CONTENT" if aid.startswith(("AST-VFX-", "AST-CHAR-")) else "RAM-CONTENT",
        f"data/asset-register.csv#{aid}; asset-engine.md", tests)

# 8. Accessibility features
for eid, name, tests in [
    ("A11Y-CONTRAST", "Contrast and colour-independence", "TC-A11Y-001;TC-A11Y-002"),
    ("A11Y-COLOURBLIND", "Colourblind palette + shape/pattern backups", "TC-A11Y-002"),
    ("A11Y-SOUNDOFF", "Sound-off play and visual substitutes", "TC-A11Y-006;TC-AUD-002"),
    ("A11Y-REDUCED", "Reduced motion toggle and alternatives", "TC-A11Y-004;TC-ANI-006"),
    ("A11Y-TEXT150", "Text size 100/125/150%", "TC-A11Y-005;TC-UI-007"),
    ("A11Y-HIGHCONTRAST", "High contrast mode", "TC-A11Y-002"),
    ("A11Y-SCREENREADER", "Labels, roles and announcements", "TC-A11Y-007"),
    ("A11Y-KEYBOARD", "Keyboard/controller navigation, focus and ability palette", "TC-A11Y-002;TC-ABL-002;TC-NAV-001"),
    ("A11Y-TARGETS", "48 dp touch targets", "TC-A11Y-001"),
    ("A11Y-HAPTICS", "Independent haptics toggle", "TC-A11Y-003"),
    ("A11Y-CAPTIONS", "Captions and text alternatives", "TC-AUD-002;TC-A11Y-006"),
    ("A11Y-PHOTOSENS", "Flash/photosensitivity limits", "TC-A11Y-005"),
    ("A11Y-PAUSE", "Pause and safe exit", "TC-A11Y-008;TC-NAV-002"),
]:
    add("accessibility_feature", eid, "REQ-029;REQ-027", "accessibility-localization.md#1", "SYS-A11Y-01", "RAM-A11Y", f"accessibility-localization.md#{name}", tests)

# 9. Policy rows and explicit N/A rows
for pid in re.findall(r"^\| `(POL-\d{3})` \|", read("registers/policy-register.md"), re.M):
    add("policy", pid, "REQ-033", "registers/policy-register.md", "SYS-RELEASE-01", "N/A — process", f"registers/policy-register.md#{pid}", "TC-REL-001")
for eid, desc in [("ANALYTICS-N/A", "No runtime analytics or telemetry"), ("ADS-N/A", "No ads or ad placements"),
                  ("IAP-N/A", "No in-app purchases or subscriptions"), ("RETENTION-N/A", "No daily/streak/notification/event or robot-maintenance system"),
                  ("NETWORK-N/A", "No multiplayer or networking")]:
    add("excluded_system", eid, "REQ-032;REQ-033", "module-activation.md", "SYS-ETHICS-01", "RAM-PLATFORM", f"module-activation.md#{desc}", "TC-ETH-001;TC-ETH-002")

# 10. Test cases
def expand_reqs(text: str) -> str:
    found: list[str] = []
    for part in text.split(";"):
        part = part.strip().replace("`", "")
        m = re.fullmatch(r"REQ-(\d{3})\.\.(?:REQ-)?(\d{3})", part)
        if m:
            found.extend(f"REQ-{n:03d}" for n in range(int(m.group(1)), int(m.group(2)) + 1))
        elif re.fullmatch(r"REQ-\d{3}", part):
            found.append(part)
    return ";".join(dict.fromkeys(found))

for tc in BT.CASES:
    add("test_case", tc["id"], expand_reqs(tc["reqs"]), f"test-notes.md#{tc['id']}", "SYS-QA-01", "N/A — process",
        f"test-notes.md#{tc['id']}", tc["id"])

out = BASE / "registers" / "traceability.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(ROWS)
print(f"Wrote registers/traceability.csv ({len(ROWS)} rows)")
