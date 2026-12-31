#!/usr/bin/env python3
"""Validate Robot Assembly Merge content data and replay a canonical solution for every chapter."""
from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / ".docs" / "gameplan"
LEVELS = BASE / "data" / "levels.json"
ECONOMY = BASE / "data" / "economy.json"

TYPES = {"Tutorial", "Standard", "Relax", "Boss/story", "Finale"}
TIERS = {"Tutorial", "Easy", "Medium", "Hard", "Relax", "Expert", "Challenge"}


class BenchReplay:
    """Depth-first canonical builder that assembles each order's components in sequence on a 5x6 bench."""

    def __init__(self, cells: int = 30) -> None:
        self.cells = cells
        self.items: dict[str, int] = {}
        self.actions = 0
        self.max_used = 0
        self.assembled = 0
        self.components_consumed = 0

    def _spawn(self, item_id: str) -> None:
        self.items[item_id] = self.items.get(item_id, 0) + 1
        self.actions += 1
        used = sum(self.items.values())
        self.max_used = max(self.max_used, used)
        if used > self.cells:
            raise ValueError(f"bench overflow: {used} > {self.cells}")

    def _merge(self, chain: dict, tier: int) -> None:
        src = chain["items"][tier - 2]["id"]
        dst = chain["items"][tier - 1]["id"]
        if self.items.get(src, 0) < 2 or src == dst:
            raise ValueError(f"illegal merge {src} -> {dst}")
        self.items[src] -= 2
        if self.items[src] == 0:
            del self.items[src]
        self.items[dst] = self.items.get(dst, 0) + 1
        self.actions += 1

    def build(self, chain: dict, tier: int) -> None:
        if tier == 1:
            self._spawn(chain["items"][0]["id"])
            return
        self.build(chain, tier - 1)
        self.build(chain, tier - 1)
        self._merge(chain, tier)

    def consume(self, chain: dict, tier: int) -> None:
        item = chain["items"][tier - 1]["id"]
        if self.items.get(item, 0) < 1:
            raise ValueError(f"missing required component {item}")
        self.items[item] -= 1
        if self.items[item] == 0:
            del self.items[item]
        self.components_consumed += 1

    def build_and_consume(self, chain: dict, tier: int) -> None:
        self.build(chain, tier)
        self.consume(chain, tier)

    def assemble(self) -> None:
        self.assembled += 1


def verify() -> dict:
    errors: list[str] = []
    levels = json.loads(LEVELS.read_text(encoding="utf-8"))
    economy = json.loads(ECONOMY.read_text(encoding="utf-8"))
    chapters = levels["chapters"]
    chains = {c["id"]: c for c in levels["chains"]}
    worlds = {w["id"] for w in levels["worlds"]}
    abilities = {a["id"]: a for a in levels["abilities"]}
    species = {s["id"]: s for s in levels["species"]}
    if levels.get("schema_version") != "robot-merge/1.0":
        errors.append("schema version mismatch")
    if levels["grid"] != {"cols": 5, "rows": 6, "cells": 30, "parts_tray_base": 3, "tier_max": 6}:
        errors.append("grid spec mismatch")
    if len(chapters) != 10 or [c["index"] for c in chapters] != list(range(1, 11)):
        errors.append("chapter count or index order invalid")
    if len(chains) != 30:
        errors.append(f"expected 30 chains, got {len(chains)}")
    all_items = [it for c in levels["chains"] for it in c["items"]]
    if len(all_items) != 180 or len({it["id"] for it in all_items}) != 180:
        errors.append("expected 180 unique item IDs")
    name_counts = Counter(it["name"] for it in all_items)
    if any(v > 1 for v in name_counts.values()):
        errors.append(f"duplicate global item names: {sorted(k for k, v in name_counts.items() if v > 1)}")
    expected_worlds = {"WLD-00": 1, "WLD-01": 2, "WLD-02": 2, "WLD-03": 2, "WLD-04": 2, "WLD-05": 1}
    world_counts = Counter(c["world"] for c in chapters)
    if any(w not in worlds for w in world_counts) or dict(world_counts) != expected_worlds:
        errors.append(f"world distribution invalid: {dict(world_counts)}")
    if len(abilities) != 10 or len(species) != 10:
        errors.append("expected 10 abilities and 10 Species/Robot Cards")
    chapter_ids = [c["id"] for c in chapters]
    for a in abilities.values():
        if a["chapter"] not in chapter_ids:
            errors.append(f"{a['id']}: unknown ability chapter")

    order_ids: set[str] = set()
    node_ids: set[str] = set()
    replay_summary = []
    total_actions = 0
    total_orders = 0
    total_components = 0
    for ch in chapters:
        num = ch["id"].split("-")[1]
        if ch["tier"] not in TIERS or ch["type"] not in TYPES:
            errors.append(f"{ch['id']}: invalid tier/type")
        if len(ch["active_chains"]) != 3:
            errors.append(f"{ch['id']}: expected 3 active chains")
        if [d["domain"] for d in [c for c in levels["chains"] if c["chapter"] == ch["id"]]] != ["Frame", "Parts", "Core"]:
            errors.append(f"{ch['id']}: chain domains must be Frame/Parts/Core")
        ch_chains = []
        for cid in ch["active_chains"]:
            chain = chains.get(cid)
            if not chain or chain["chapter"] != ch["id"]:
                errors.append(f"{ch['id']}: bad chain {cid}")
                continue
            if len(chain["items"]) != 6 or [it["tier"] for it in chain["items"]] != [1, 2, 3, 4, 5, 6]:
                errors.append(f"{cid}: chain must contain tiers 1-6")
            if len({it["name"] for it in chain["items"]}) != 6:
                errors.append(f"{cid}: duplicate item names")
            if any(it["id"] != f"ITM-{num}-{chain['letter']}{it['tier']}" for it in chain["items"]):
                errors.append(f"{cid}: item ID format invalid")
            ch_chains.append(chain)
        by_id = {c["id"]: c for c in ch_chains}
        expected_orders = 3 if ch["id"] == "CH-01" else 6 if ch["id"] == "CH-10" else 5
        if len(ch["orders"]) != expected_orders:
            errors.append(f"{ch['id']}: expected {expected_orders} orders, got {len(ch['orders'])}")
        bench = BenchReplay(levels["grid"]["cells"])
        for oi, order in enumerate(ch["orders"], start=1):
            if order["id"] in order_ids:
                errors.append(f"duplicate order id {order['id']}")
            order_ids.add(order["id"])
            if order["id"] != f"ORD-{num}-{oi:02d}" or order["order"] != oi:
                errors.append(f"{order['id']}: order ID/index mismatch")
            if not (2 <= len(order["components"]) <= 3):
                errors.append(f"{order['id']}: must have 2-3 components")
            if order["component_count"] != len(order["components"]):
                errors.append(f"{order['id']}: component_count mismatch")
            if order["reward_gr"] != 2:
                errors.append(f"{order['id']}: reward_gr must be 2")
            if oi == 1:
                if not order["hero"] or order["unlocks_ability"] != ch["ability"]:
                    errors.append(f"{order['id']}: first order must be the hero order unlocking {ch['ability']}")
            elif order["hero"] or order["unlocks_ability"]:
                errors.append(f"{order['id']}: non-hero order must not unlock an ability")
            comp_sum = 0
            for comp in order["components"]:
                chain = by_id.get(comp["chain"])
                if not chain:
                    errors.append(f"{order['id']}: component chain not active in chapter")
                    continue
                item = chain["items"][comp["tier"] - 1]
                if comp["item"] != item["id"] or comp["name"] != item["name"] or comp["chain_name"] != chain["name"] or comp["domain"] != chain["domain"]:
                    errors.append(f"{order['id']}: component item mismatch")
                if comp["min_actions"] != (2 ** comp["tier"] - 1):
                    errors.append(f"{order['id']}: component min action count mismatch")
                comp_sum += comp["min_actions"]
                bench.build_and_consume(chain, comp["tier"])
            if order["min_actions"] != comp_sum:
                errors.append(f"{order['id']}: order min_actions mismatch")
            bench.assemble()
        if bench.actions != ch["min_actions"]:
            errors.append(f"{ch['id']}: canonical actions {bench.actions} != min_actions {ch['min_actions']}")
        if bench.max_used > 6:
            errors.append(f"{ch['id']}: canonical max bench use {bench.max_used} exceeds 6")
        if bench.items:
            errors.append(f"{ch['id']}: leftover components after canonical replay")
        if bench.assembled != len(ch["orders"]):
            errors.append(f"{ch['id']}: assembled count mismatch")
        expected_target = int(math.ceil(ch["min_actions"] * 1.35 / 5.0) * 5)
        if ch["golden_bolt_actions"] != expected_target or expected_target <= ch["min_actions"]:
            errors.append(f"{ch['id']}: Golden Bolt target invalid")
        expected_hotspots = 3 if ch["id"] == "CH-01" else 5 if ch["id"] == "CH-10" else 4
        if len(ch["hotspots"]) != expected_hotspots:
            errors.append(f"{ch['id']}: expected {expected_hotspots} nodes, got {len(ch['hotspots'])}")
        if ch["ability"] not in abilities or abilities[ch["ability"]]["chapter"] != ch["id"]:
            errors.append(f"{ch['id']}: chapter ability mismatch")
        if ch["species"] not in species or species[ch["species"]]["chapter"] != ch["id"] or species[ch["species"]]["ability"] != ch["ability"]:
            errors.append(f"{ch['id']}: robot card mismatch")
        used_new_ability = False
        for h in ch["hotspots"]:
            if h["id"] in node_ids:
                errors.append(f"duplicate node id {h['id']}")
            node_ids.add(h["id"])
            if h["id"] != f"NODE-{num}-{h['order']:02d}":
                errors.append(f"{h['id']}: node ID format invalid")
            if h["ability"] == "NONE":
                continue
            if h["ability"] not in abilities:
                errors.append(f"{h['id']}: unknown ability {h['ability']}")
            else:
                unlock_ch = abilities[h["ability"]]["chapter"]
                if ch["index"] < chapters[chapter_ids.index(unlock_ch)]["index"]:
                    errors.append(f"{h['id']}: ability {h['ability']} is used before it is unlocked")
                if h["ability"] == ch["ability"]:
                    used_new_ability = True
        if not used_new_ability:
            errors.append(f"{ch['id']}: new ability {ch['ability']} never used in its own run")
        total_actions += bench.actions
        total_orders += bench.assembled
        total_components += bench.components_consumed
        replay_summary.append({"id": ch["id"], "min_actions": ch["min_actions"], "golden_bolt": ch["golden_bolt_actions"],
                               "replay_actions": bench.actions, "max_bench": bench.max_used, "orders": bench.assembled,
                               "components": bench.components_consumed})

    if total_orders != 49:
        errors.append(f"expected 49 orders, got {total_orders}")
    if total_components != 116:
        errors.append(f"expected 116 required components, got {total_components}")
    if len(node_ids) != 40:
        errors.append(f"expected 40 nodes, got {len(node_ids)}")
    all_chapter_ids = {c["id"] for c in chapters}
    if any(t["after"] not in all_chapter_ids for r in levels["rooms"] for t in r["tiers"]):
        errors.append("station unlock references unknown chapter")
    room_cost = sum(t["cost"] for r in levels["rooms"] for t in r["tiers"])
    total_gr = sum(len(c["orders"]) * 2 + c["wrap_gr"] for c in chapters)
    if economy["totals"]["room_sink_gr"] != room_cost or economy["totals"]["baseline_gr"] != total_gr:
        errors.append("economy totals mismatch")
    if economy["totals"]["orders"] != total_orders or economy["totals"]["components_required"] != total_components:
        errors.append("economy order/component totals mismatch")
    if total_gr < room_cost:
        errors.append("baseline GR cannot fund all stations")
    if len(levels["rooms"]) != 5 or sum(len(r["tiers"]) for r in levels["rooms"]) != 15:
        errors.append("expected 5 stations x 3 tiers")
    if len(levels["keepsakes"]) != 5 or sum(k["cost"] for k in levels["keepsakes"]) != 30:
        errors.append("expected 5 keepsakes at 6 GR each")
    for r in levels["rooms"]:
        for i, t in enumerate(r["tiers"], start=1):
            if t["tier"] != i or t["after"] not in all_chapter_ids:
                errors.append(f"{r['id']}: bad tier or unlock reference")
    return {"errors": errors, "chapters": len(chapters), "chains": len(chains), "items": len(all_items), "orders": total_orders,
            "components": total_components, "nodes": len(node_ids), "total_min_actions": total_actions, "replay": replay_summary}


if __name__ == "__main__":
    res = verify()
    if res["errors"]:
        print("FAIL")
        for e in res["errors"]:
            print(" -", e)
        raise SystemExit(1)
    print(f"PASS — {res['chapters']} chapters, {res['chains']} chains, {res['items']} items, {res['orders']} orders, {res['components']} components, {res['nodes']} nodes, {res['total_min_actions']} canonical actions")
    for r in res["replay"]:
        print(f"  {r['id']}: min={r['min_actions']} golden={r['golden_bolt']} replay={r['replay_actions']} max_bench={r['max_bench']} orders={r['orders']} components={r['components']}")
