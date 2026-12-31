#!/usr/bin/env python3
"""Simulate 10,000 full playthroughs of the Gear economy (standard library only)."""
from __future__ import annotations

import json
import random
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / ".docs" / "gameplan"
LEVELS = json.loads((BASE / "data" / "levels.json").read_text(encoding="utf-8"))
ECONOMY = json.loads((BASE / "data" / "economy.json").read_text(encoding="utf-8"))
RUNS = 10_000
SEED = 20261231
CAP = ECONOMY["currency"]["cap"]
CHAPTERS = LEVELS["chapters"]
ROOMS = LEVELS["rooms"]
KEEPSAKES = LEVELS["keepsakes"]
CHAPTER_ORDER = {c["id"]: c["index"] for c in CHAPTERS}


def purchase_pass(state: dict, chapter_index: int) -> None:
    changed = True
    while changed:
        changed = False
        options = []
        for room in ROOMS:
            owned = state["owned"].get(room["id"], 0)
            for tier in room["tiers"]:
                if tier["tier"] != owned + 1:
                    continue
                if CHAPTER_ORDER[tier["after"]] > chapter_index:
                    continue
                if tier["cost"] <= state["gr"]:
                    options.append((tier["cost"], room["id"], tier["tier"]))
        if options:
            options.sort()
            cost, rid, tno = options[0]
            state["gr"] -= cost
            state["owned"][rid] = tno
            state["spent"] += cost
            state["events"].append((chapter_index, rid, tno, cost))
            changed = True


def all_rooms_done(state: dict) -> bool:
    return all(state["owned"].get(r["id"], 0) == 3 for r in ROOMS)


def simulate() -> dict:
    rng = random.Random(SEED)
    cohorts = [("no_golden_bolt", 0.0), ("low_golden_bolt", 0.35), ("mid_golden_bolt", 0.55), ("high_golden_bolt", 0.80)]
    runs = negative = softlocks = duplicates = 0
    failures: list[str] = []
    cohort_stats: dict[str, dict] = {}
    all_rooms_done_runs = 0
    max_leftover = 0
    keepsake_hist: dict[int, int] = {}
    room_completion_chapter_hist: dict[str, int] = {}
    for cohort, p_golden in cohorts:
        c_keepsake_runs = 0
        c_min_gr = 999
        c_max_gr = 0
        c_leftover_sum = 0
        c_final_tiers = 0
        n = RUNS // len(cohorts)
        for _ in range(n):
            runs += 1
            state = {"gr": 0, "owned": {}, "kept": set(), "spent": 0, "events": []}
            granted_keys: set[str] = set()
            for ch in CHAPTERS:
                idx = ch["index"]
                for order in ch["orders"]:
                    key = f"order:{order['id']}"
                    if key in granted_keys:
                        duplicates += 1
                        failures.append(f"duplicate grant {key}")
                    granted_keys.add(key)
                    state["gr"] = min(CAP, state["gr"] + order["reward_gr"])
                grant = ch["wrap_gr"]
                golden = rng.random() < p_golden
                if golden:
                    grant += ch["golden_bolt_gr"]
                key = f"wrap:{ch['id']}"
                if key in granted_keys:
                    duplicates += 1
                    failures.append(f"duplicate grant {key}")
                granted_keys.add(key)
                state["gr"] = min(CAP, state["gr"] + grant)
                if state["gr"] > CAP or state["gr"] < 0:
                    negative += 1
                purchase_pass(state, idx)
                if all_rooms_done(state):
                    for k in KEEPSAKES:
                        if k["id"] not in state["kept"] and state["gr"] >= k["cost"]:
                            state["gr"] -= k["cost"]
                            state["kept"].add(k["id"])
                            state["spent"] += k["cost"]
                            state["events"].append((idx, k["id"], 1, k["cost"]))
                if state["gr"] < 0:
                    negative += 1
                    failures.append(f"negative balance in {ch['id']}")
                c_min_gr = min(c_min_gr, state["gr"])
                c_max_gr = max(c_max_gr, state["gr"])
            if not all_rooms_done(state):
                softlocks += 1
                failures.append(f"stations incomplete after finale: {state['owned']}")
            else:
                all_rooms_done_runs += 1
                last_ch = max(ev[0] for ev in state["events"] if ev[1].startswith("STA-"))
                room_completion_chapter_hist[str(last_ch)] = room_completion_chapter_hist.get(str(last_ch), 0) + 1
            max_leftover = max(max_leftover, state["gr"])
            if state["kept"]:
                c_keepsake_runs += 1
            keepsake_hist[len(state["kept"])] = keepsake_hist.get(len(state["kept"]), 0) + 1
            c_leftover_sum += state["gr"]
            c_final_tiers += sum(state["owned"].values())
        cohort_stats[cohort] = {"runs": n, "avg_tiers_owned": round(c_final_tiers / n, 3), "keepsake_runs": c_keepsake_runs,
                                "min_balance_after_chapter": c_min_gr, "max_balance_after_chapter": c_max_gr,
                                "avg_leftover_gr": round(c_leftover_sum / n, 2), "golden_bolt_rate": p_golden}
    return {
        "runs": runs, "seed": SEED, "negative": negative, "softlocks": softlocks, "duplicates": duplicates,
        "failures": failures, "all_rooms_restored_runs": all_rooms_done_runs, "max_leftover_gr": max_leftover,
        "keepsake_histogram": dict(sorted(keepsake_hist.items())), "room_completion_chapter_hist": dict(sorted(room_completion_chapter_hist.items())),
        "cohorts": cohort_stats,
    }


if __name__ == "__main__":
    r = simulate()
    print(json.dumps(r, indent=2))
    if r["negative"] or r["softlocks"] or r["duplicates"] or r["failures"]:
        raise SystemExit(1)
