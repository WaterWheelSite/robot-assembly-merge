#!/usr/bin/env python3
"""Aggregate asset/audio specs and expand outputs for builders and validators."""
from __future__ import annotations

from spec_assets import (ASSETS, STYLE_ANCHOR, NEGATIVE, FORBIDDEN_UI, TIER_MATERIAL, DEVICE_HINT, UI_STATE_LABELS,
                         UI_STATE_MODIFIER, CHARACTERS, CHAR_BY_ID, WORLDS, HUB_WORLD, CHAINS, CHAPTER_BY_ID, ROOMS,
                         KEEPSAKES, LEVELS)
from spec_audio import (ANIMS, SFX, MUSIC, HAPTICS, FONTS, SOURCE_ONLY, POSES, SHEET_SPEC)

STATE_LABELS = UI_STATE_LABELS
STATE_MODIFIERS = UI_STATE_MODIFIER


def generated_assets() -> list[dict]:
    out: list[dict] = []
    for asset in ASSETS:
        for variant in asset["variants"]:
            out.append({
                "output_id": f"{asset['asset_id']}-{variant}",
                "asset_id": asset["asset_id"],
                "variant": variant,
                "asset": asset,
            })
    return out


def sfx_variants() -> list[dict]:
    out: list[dict] = []
    for s in SFX:
        for n in range(1, s["variants"] + 1):
            out.append({"output_id": f"{s['id']}-v{n}", "sfx": s, "variant": n})
    return out


def generated_anim_sheets() -> list[dict]:
    return [a for a in ANIMS if a["generated"]]


def procedural_anims() -> list[dict]:
    return [a for a in ANIMS if not a["generated"]]


def counts() -> dict:
    ga = generated_assets()
    sheets = generated_anim_sheets()
    sv = sfx_variants()
    store_outputs = sum(len(a["variants"]) for a in ASSETS if a["asset_id"].startswith("AST-STORE-"))
    return {
        "assets": len(ASSETS),
        "generated_visual": len(ga),
        "ui_base": sum(1 for a in ASSETS if a["asset_id"].startswith("AST-UI-")),
        "store_base": sum(1 for a in ASSETS if a["asset_id"].startswith("AST-STORE-")),
        "store_outputs": store_outputs,
        "anim_sheets": len(sheets),
        "anims_total": len(ANIMS),
        "procedural_anims": len(procedural_anims()),
        "sfx_bases": len(SFX),
        "sfx_outputs": len(sv),
        "music": len(MUSIC),
        "haptics": len(HAPTICS),
        "fonts": len(FONTS),
        "source_only": len(SOURCE_ONLY) + len(FONTS),
        "generated_prompt_outputs": len(ga) + len(sheets) + len(sv) + len(MUSIC),
    }
