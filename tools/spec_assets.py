#!/usr/bin/env python3
"""Asset inventory source of truth for Robot Assembly Merge (visual assets only)."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / ".docs" / "gameplan"
LEVELS = json.loads((BASE / "data" / "levels.json").read_text(encoding="utf-8"))
WORLDS = {w["id"]: w for w in LEVELS["worlds"] if w["id"] != "WLD-00"}
HUB_WORLD = next(w for w in LEVELS["worlds"] if w["id"] == "WLD-00")
CHAINS = LEVELS["chains"]
CHAPTER_BY_ID = {c["id"]: c for c in LEVELS["chapters"]}
ROOMS = LEVELS["rooms"]
KEEPSAKES = LEVELS["keepsakes"]

STYLE_ANCHOR = (
    "2.5D warm workshop-fable style; 2D game art with soft 3D-like depth, not a 3D render; "
    "five reference adjectives: warm, handcrafted, gently retro-futurist, tender, curious; "
    "fixed top-left 45-degree warm amber-gold key light, lit top-left highlight and shaded bottom-right; "
    "3 visual layers (shadow, body, highlight) with gentle 2-3 stop gradients and subtle brushed-metal/enamel grain; "
    "soft drop shadow offset 6 px right and 8 px down at 28% opacity #10141F; 4 px deep-ink outline #1B2438 with rounded joins; "
    "deep factory navy #16213A, warm cream #FFF6E3, copper teal #2F7E7A, warm amber #F2B45E, soft coral #E98878 accents; "
    "original design with crisp silhouette readable at 25% size; no existing IP, no photorealism, no flat unshaded rectangle"
)
NEGATIVE = (
    "text, lettering or gibberish words unless explicitly requested, watermark, signature, logo, existing IP or franchise character, "
    "photorealism, 3D mesh render, cropped subject, extra limbs, off-palette neon, harsh flat outline, duplicate objects, blur, JPEG artifacts, "
    "unrequested UI frame, gambling or slot imagery, casino chips, cash register, microtransactions, robot gore, broken or dying robots, "
    "screaming or begging faces, weapons, horror imagery, skulls, blood, dark torture scenes"
)
FORBIDDEN_UI = "No baked text, no numbers, no watermark, no signature, no logo, no existing IP, no photorealism, no flat unshaded gradient-free rectangle."

TIER_MATERIAL = {
    1: "Tier 1: tiny loose hand-forged part with one tier pip, soft warm glint and simple rounded silhouette",
    2: "Tier 2: sturdier paired part with clearer outline, gentle brushed-metal sheen, two tier pips",
    3: "Tier 3: lively small assembly with richer copper-and-teal colour and a small bolt or wire detail, three tier pips",
    4: "Tier 4: confident detailed sub-assembly with warm brass accents and balanced silhouette, four tier pips",
    5: "Tier 5: large hero component with warm inner glow and amber highlights, five tier pips",
    6: "Tier 6: iconic master component, largest readable silhouette, rich brass and cream accents, soft halo-like inner glow, six tier pips",
}

DEVICE_HINT = {
    "ui": "UI element, transparent background, centered, 8% clear margin, no outer drop shadow outside the 64 px safe margin",
    "char": "character art, 3/4 view facing slightly right, centered, clean silhouette, 10% margin, transparent background",
    "scene": "orthographic side view, no characters, no UI, wide establishing composition, 8% safe margin",
    "item": "single Assembly Bench component, centered, transparent background, 8% clear margin, strong readable silhouette, small 1-6 tier pips at the lower-left",
    "vfx": "VFX sprite, centered on transparent background, additive-friendly soft glow on the edges, 10% clear margin",
    "store": "promotional key art, text-free, clear focal area for a later wordmark overlay, no UI, no platform badges",
}

CHARACTERS = [
    {"id": "CHAR-01", "name": "Rivet", "identity": "Rivet, a 30 cm tall tiny maintenance robot with mismatched copper-orange and teal chassis, one big round lens eye, a horseshoe-magnet emblem on the chest, a tiny wrench tail and a patched shoulder plate", "signature": "tilts its lens when curious; chest magnet hums near scrap; taps a bolt twice before deciding", "voice": "bright two-tone servo chirp"},
    {"id": "CHAR-02", "name": "Sprocket", "identity": "Sprocket, a palm-sized round hovering rule-keeper drone with dented safety-yellow casing, one big friendly lens eye, two tiny grabber arms and a yellow warning-sticker badge with an exclamation symbol", "signature": "spins its rotor when worried; taps a tiny checklist; hides behind Rivet's shoulder when MOTHER speaks", "voice": "quick worried beep-boop"},
    {"id": "CHAR-03", "name": "MOTHER", "identity": "MOTHER, a colossal geometric lens-face of white and soft red-orange segments suspended in the Core Chamber, with thin cable roots and a gentle heartbeat glow, calm and never frightening", "signature": "speaks in measured, kind sentences; her lens softly narrows when uncertain; cables sway like slow breathing", "voice": "low harmonic chime with soft ticking"},
    {"id": "CHAR-04", "name": "Patch", "identity": "Patch, a squat mint-green cleaning bot with an oversized orange construction arm, a brush on one shoulder, mismatched bolts and a bent antenna", "signature": "waves its big arm; straightens a crooked bolt; leaves a tiny satisfied sparkle", "voice": "tape-and-rivet giggle"},
    {"id": "CHAR-05", "name": "Skylark", "identity": "Skylark, a tall navy security bot with large yellow hazard-striped wings, a dented chest plate, wobbly knees and a too-big helmet", "signature": "salutes; peeks over ledges and gulps; grips its own wings", "voice": "nervous whistle-beep"},
    {"id": "CHAR-06", "name": "Echo", "identity": "Echo, a small cream courier robot with a round satellite-dish head, a cyan megaphone ear and springy legs", "signature": "repeats a beep back; tilts its dish to listen; bounces on its springs", "voice": "friendly echo beep-boop"},
    {"id": "CHAR-07", "name": "Glow", "identity": "Glow, a small cream robot with a halo of amber lamp bulbs like a crown, large timid eyes and a soft glowing chest", "signature": "dims its lamps when embarrassed; brightens when praised; peeks from behind door frames", "voice": "soft rising lamp hum"},
    {"id": "CHAR-08", "name": "Hum", "identity": "Hum, a boxy brass-and-wood robot with a gramophone-horn chest, a key-wind ear and a little conductor's baton", "signature": "winds its own ear; taps a beat; hums when thinking", "voice": "warm gramophone hum"},
    {"id": "CHAR-09", "name": "Tug", "identity": "Tug, a big-shouldered orange hauler robot with a magnetic crane arm, soft round eyes and a hand-painted smile", "signature": "flexes its crane; checks its grip; gives tiny careful hugs", "voice": "low friendly honk"},
    {"id": "CHAR-10", "name": "Grit", "identity": "Grit, a round yellow drill bot with a spiral nose bit, little wedge feet, a headlamp and a chipped paint patch", "signature": "taps its drill; stomps happily; spins in place when praised", "voice": "stubborn little drill-rattle"},
    {"id": "CHAR-11", "name": "Bumper", "identity": "Bumper, a wide teal worker robot with soft foam-padded shoulders, a big magnetic shield belly and kind eyes", "signature": "checks everyone for scratches; blows a soft warning hum; pats friends gently", "voice": "gentle warning hum"},
    {"id": "CHAR-12", "name": "Lift", "identity": "Lift, a tall slender blue-and-yellow lift robot with long scissor-jack legs and a small platform hat", "signature": "counts out loud when lifting; checks its chain; bows politely", "voice": "rising three-note creak-chime"},
]
CHAR_BY_ID = {c["id"]: c for c in CHARACTERS}

ASSETS: list[dict] = []


def add_asset(asset_id: str, name: str, category: str, purpose: str, representation: str, fmt: str, size: str,
              pivot: str, imp: str, variants: list[str], subject: str, acceptance: str, *,
              dimension: str = "2.5D", prompt_extra: str = "", prompt_kind: str | None = None) -> None:
    if prompt_kind is None:
        if asset_id.startswith("AST-UI-"):
            prompt_kind = "ui"
        elif asset_id.startswith("AST-CHAR-"):
            prompt_kind = "char"
        elif asset_id.startswith(("AST-WORLD-", "AST-HUB-", "AST-SET-", "AST-MEM-")):
            prompt_kind = "scene"
        elif asset_id.startswith("AST-GP-"):
            prompt_kind = "item"
        elif asset_id.startswith("AST-VFX-"):
            prompt_kind = "vfx"
        else:
            prompt_kind = "store"
    ASSETS.append({
        "asset_id": asset_id, "name": name, "category": category, "purpose": purpose, "dimension": dimension,
        "representation": representation, "format": fmt, "size": size, "pivot": pivot, "import_settings": imp,
        "variants": variants, "licence": "Project-owned (original work)", "source": "Generated prompt for this project; human review required",
        "subject": subject, "acceptance": acceptance, "prompt_extra": prompt_extra, "prompt_kind": prompt_kind,
    })


UI_STATE_LABELS = {
    "default": "Default", "pressed": "Pressed", "disabled": "Disabled", "focused": "Focused", "hover": "Hover",
    "success": "Success", "selected": "Selected", "locked": "Locked", "empty": "Empty", "half": "Half", "full": "Full",
    "active": "Active", "ready": "Ready", "made": "Made", "affordable": "Affordable", "unaffordable": "Unaffordable",
    "restored": "Restored", "on": "On", "off": "Off", "valid": "Valid drop", "hint": "Hint", "occupied": "Occupied",
    "gain": "Gain", "spend": "Spend", "earned": "Earned", "available": "Available", "completed": "Completed",
    "golden_bolt": "Golden Bolt earned", "track": "Track", "filled": "Filled", "thumb": "Thumb", "idle": "Idle",
    "free_choice": "Ending FREE chosen", "off_choice": "Ending OFF chosen", "neutral": "Neutral", "warm": "Warm", "thinking": "Thinking",
}
UI_STATE_MODIFIER = {
    "default": "Default resting state: gently raised, lit, no selection.",
    "pressed": "Pressed state: face translated down 8 px (6 px on icon buttons), shadow shortened by 60%, highlight dimmed; no colour-only cue.",
    "disabled": "Disabled state: desaturated 45%, low glow, muted ink label, still distinguishable by shape and label from enabled.",
    "focused": "Focused state: 4 px outer focus ring #FFF1C9 with a 2 px #1B2438 separator, visible on every background.",
    "hover": "Hover state: face lifted 2 px, warm top-left rim highlight, shadow extended 2 px.",
    "success": "Success state: warm amber rim, cream check-medallion, no white flash.",
    "selected": "Selected state: inset copper teal #2F7E7A side ribbon, warm-amber check badge top-right, raised 2 px.",
    "locked": "Locked state: muted deep-navy overlay, small brass lock medallion, no glow, lock shape visible.",
    "empty": "Empty state: recessed inner shadow, dashed parchment guide, neutral enamel fill.",
    "half": "Half state: 50% filled with a diagonal hatch pattern and a midpoint notch.",
    "full": "Full state: 100% teal-to-amber fill, cream check badge, soft inner glow.",
    "active": "Active state: bright cream border, brass corner rivets, small hint dot (static under reduced motion).",
    "ready": "Ready state: soft coral-amber glow border, cream check-dot badge, Assemble cue.",
    "made": "Made state: inset stamped cream check seal in warm teal, slightly recessed, clearly complete.",
    "affordable": "Affordable state: normal raised card, visible GR cost medallion, warm Restore button glow.",
    "unaffordable": "Unaffordable state: normal card, cost medallion muted, Restore button disabled, no lock overlay.",
    "restored": "Restored state: warm amber frame, full restoration seal, station art bright.",
    "on": "On state: pill knob shifted right, teal fill, cream check icon.",
    "off": "Off state: pill knob shifted left, neutral cream fill, circle icon.",
    "valid": "Valid-drop state: 3 px warm-amber dashed border, small lineage icon shown when a match is under the pointer.",
    "hint": "Hint state: amber outline with bolt-arrow marker, static icon plus pattern, never colour alone.",
    "occupied": "Occupied state: tray slot holding a single component silhouette with visible tier pips.",
    "gain": "Gain state: plus-GR badge, amber ring; static in reduced motion.",
    "spend": "Spend state: minus-GR badge, teal ring; static in reduced motion.",
    "earned": "Earned state: filled coral-amber bolt stamp with check and star, visible enamel texture.",
    "available": "Available state: full-colour card, soft amber rim, open latch icon.",
    "completed": "Completed state: teal-stamped check seal, cream ribbon, complete.",
    "golden_bolt": "Golden Bolt earned state: coral-gold bolt seal with check and star.",
    "track": "Track state: recessed cream groove with teal end caps.",
    "filled": "Filled state: teal-to-amber fill gradient up to the notch, rounded cap.",
    "thumb": "Thumb state: raised cream knob with top-left highlight and soft shadow.",
    "idle": "Idle state: calm raised card with a neutral, unselected border.",
    "free_choice": "FREE chosen state: warm teal-amber selected border, sunrise-and-spark icon, cream check seal.",
    "off_choice": "OFF chosen state: violet-amber selected border, quiet-lamp icon, cream check seal.",
    "neutral": "Neutral expression: calm, attentive, mouth relaxed, eyes toward the viewer.",
    "warm": "Warm expression: open gentle smile, softened eyes, slight head tilt.",
    "thinking": "Thinking expression: eyes glancing up-left, one hand or tool near the chin, small thoughtful frown-smile.",
}

# ---------------------------------------------------------------------------
# UI assets (AST-UI-001..028, 030..055)
# ---------------------------------------------------------------------------
UI_DEFS = [
    ("AST-UI-001", "Enamel panel frame", "UI frame", "Base 9-slice panel for cards, popups and paper surfaces", "512x512 px", "centre; 9-slice border 96 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 96", ["default"], "a warm cream #FFF6E3 enamel panel with a soft riveted edge, copper teal #2F7E7A inner rim, tiny brass rivet beads and raised lip", "9-slice border 96 px survives stretch to 1920 px; ink text contrast >= 10:1; no flat unshaded rectangle"),
    ("AST-UI-002", "Primary button", "UI button", "Primary actions: Start Run, Continue, Assemble, Restore, Choose Ending", "512x220 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 64", ["default", "pressed", "disabled", "focused", "hover", "success"], "a raised copper-teal #2F7E7A workshop button plaque with warm-amber #F2B45E rivet corner studs, 8 px bevel and soft shadow", "All states exist; pressed travels 8 px; focus ring visible; label safe area 380x100 px; cream label contrast >= 4.5:1"),
    ("AST-UI-003", "Secondary button", "UI button", "Secondary actions: Back, Archives, Pause menu, Return", "512x220 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 64", ["default", "pressed", "disabled", "focused", "hover", "success"], "a raised warm cream #FFF6E3 button plaque with a copper-teal binding edge, 6 px bevel and soft shadow", "All states exist; ink label contrast >= 10:1; pressed travels 6 px; focus ring visible on cream"),
    ("AST-UI-004", "Icon button", "UI button", "Icon-only actions: Pause, Echo Hint, Undo, Back, Close, Settings", "192x192 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["default", "pressed", "disabled", "focused", "hover", "success"], "a round raised cream-rimmed copper-teal icon button medallion with a riveted edge and 6 px bevel", "Outer diameter 192 px = 96 dp at 2x; all states; icon inset clear at 35% size"),
    ("AST-UI-005", "Tab button", "UI button", "Settings, Archives and Codex tabs", "384x132 px", "centre; 9-slice border 40 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 40", ["default", "selected", "disabled", "focused"], "a raised cream enamel tab with a copper-teal bottom ribbon and tiny rivet-dot edge detail", "Selected tab shows teal ribbon + cream check; disabled and focused clear; safe text area 300x72 px"),
    ("AST-UI-006", "Toggle", "UI control", "Sound, music, reduced motion, high contrast, captions and haptics toggles", "192x96 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["off", "on", "disabled"], "a rounded enamel-pill toggle with cream rim, copper-teal on fill and cream off fill, with a check/circle icon", "Knob travel 72 px; states distinct by knob side and check/circle icon; disabled readable"),
    ("AST-UI-007", "Slider track", "UI control", "Music and SFX volume sliders", "512x64 px", "left-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice horizontal", ["track", "filled", "focused"], "a recessed cream-and-teal volume groove with a raised cream knob for the focused state", "Track and filled distinguishable without colour (notch pattern); focus ring on knob; 48 dp hit area"),
    ("AST-UI-008", "Progress bar", "UI control", "Build Order, run and station progress bars", "512x48 px", "left-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice horizontal", ["empty", "half", "full"], "a cream progress groove with copper-teal-to-amber fill and a visible midpoint notch", "Empty/half/full differ by fill length, hatch pattern and check badge; contrast 3:1"),
    ("AST-UI-009", "Build Order card", "UI card", "Build Order cards on the Assembly Bench", "384x256 px", "centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 48", ["locked", "active", "ready", "made"], "a riveted Build Order card with a tiny gear crest, cream paper and room for component silhouettes", "Four states differ by lock/open/check/badge shapes and border; component area safe 200x140 px; no baked text"),
    ("AST-UI-010", "Station card", "UI card", "Five Workshop station cards", "420x300 px", "centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 48", ["locked", "affordable", "unaffordable", "restored"], "a warm enamel station card with a small gear corner motif and cream medallion area for cost", "States differ by lock icon, bright/dim cost ring and amber frame; readable at 50% size"),
    ("AST-UI-011", "Component detail card", "UI frame", "Component detail popup and hint card background", "512x512 px", "centre; 9-slice border 80 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 80", ["default"], "a cream enamel card with a copper-teal top ribbon and small brass rivet corner studs", "9-slice 80 px; text area contrast >= 10:1; no flat unshaded fill"),
    ("AST-UI-012", "Assembly Bench cell", "UI table", "5x6 Assembly Bench cells", "224x224 px", "centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 48", ["default", "valid", "hint", "selected"], "a rounded enamel bench tile with recessed cream centre, tiny rivet corner dots and soft brushed-metal shimmer", "Sprite 224 px displayed 112 px at 1080p reference = 56 dp at 2x; valid/hint/selected differ by border pattern + icon; component silhouette readable inside"),
    ("AST-UI-013", "Scrap Hopper button", "UI control", "Three Scrap Hoppers that spawn Tier-1 components", "256x256 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["default", "pressed", "disabled", "full"], "a small copper-and-slate Scrap Hopper with a lineage icon plaque, warm spark motes rising and a brass latch", "192 px inner hit area; full state shows hopper closed with gentle spark motes; lineage icon clear at 48 px"),
    ("AST-UI-014", "Parts Tray slot", "UI table", "3-6 Parts Tray slots beside the bench", "224x224 px", "centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 48", ["empty", "occupied", "selected"], "a soft felt-lined tray cubby with cream paper back, copper-teal trim and tiny brass rivets", "Empty/occupied/selected distinct by dashed guide, component silhouette and amber border; 112 px display"),
    ("AST-UI-015", "Gear chip", "UI chip", "Gears (GR) currency display in Workshop and bench HUD", "384x112 px", "left-centre; 9-slice border 40 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 40", ["default", "gain", "spend"], "a cream pill chip with a glowing copper-teal gear medallion at left and open number area at right", "Gain/spend show +/- badge and ring; number area 200x72 px; contrast >= 4.5:1"),
    ("AST-UI-016", "Chapter node", "UI map", "Work Board chapter nodes", "320x240 px", "centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 48", ["locked", "available", "completed", "golden_bolt"], "a postcard-like chapter node with a riveted enamel edge, wing-colour ribbon and seal area", "States differ by brass-lock medallion, open seal, teal check or coral-amber Golden Bolt seal; 160 dp"),
    ("AST-UI-017", "Golden Bolt stamp", "UI badge", "Golden Bolt mastery badge on Shift Report and chapter nodes", "256x256 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["empty", "earned"], "a round bolt-crest stamp with star and cream check motif, coral-amber on earned and outline-only on empty", "Earned/empty distinct by fill and icon; readable at 48 px; no baked text"),
    ("AST-UI-018", "Popup dialog frame", "UI frame", "Confirmations, pause dialogs, errors and message popups", "640x640 px", "centre; 9-slice border 96 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 96", ["default"], "an elevated cream-enamel dialog frame with a copper-teal header lip, warm-amber rivet corner caps and deeper soft shadow", "Elevation 2 shadow 24 px; 9-slice 96 px; inner body contrast >= 10:1"),
    ("AST-UI-019", "Toast background", "UI background", "Non-blocking toasts", "512x96 px", "left-centre; 9-slice border 32 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 32", ["default"], "a slim deep-navy #16213A pill with cream edge highlight and a small teal gear at left", "Cream text contrast >= 4.5:1; 9-slice 32 px; height 96 px"),
    ("AST-UI-020", "Tooltip background", "UI background", "Tooltip and helper labels", "384x160 px", "centre; 9-slice border 32 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 32", ["default"], "a cream paper note with a curled top-left corner, copper-teal underline and tiny brass tack", "Text contrast >= 10:1; 9-slice 32 px; max width 480 px"),
    ("AST-UI-021", "Focus ring", "UI feedback", "Keyboard and gamepad focus indicator", "192x192 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 64", ["default"], "a rounded rectangular 4 px warm-cream #FFF1C9 focus ring with a 2 px deep-ink #1B2438 inner separator and rounded corners", "Visible on cream and dark backgrounds; 4 px ring + 2 px dark separator; scales to any target"),
    ("AST-UI-022", "Scroll bar", "UI control", "Archives, settings and credits scroll views", "48x256 px", "top-centre; 9-slice vertical", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice vertical", ["track", "thumb"], "a slim teal-trimmed cream scroll track and a raised amber thumb with top-left highlight", "Thumb 48x96 px minimum; touch drag area 48 dp; contrast 3:1"),
    ("AST-UI-023", "Ribbon divider", "UI decoration", "Section dividers in archives, credits and Shift Report cards", "768x64 px", "centre; 9-slice horizontal", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice horizontal", ["default"], "a wavy copper-teal ribbon with a central warm-amber gear medallion and tiny rivets", "Scales cleanly 480-1100 px; medallion readable at 32 px height"),
    ("AST-UI-024", "Hold-confirm ring", "UI feedback", "Bench Tidy 1.2 s hold confirmation ring", "256x256 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["empty", "full"], "a circular cream ring with a bolt-dot tick pattern, wrapped by a teal-to-amber progress arc", "Empty/full differ by arc fill, check icon and pattern; 128 dp button target"),
    ("AST-UI-025", "Dialogue card", "UI frame", "Story beat dialogue bottom card", "1024x320 px", "bottom-centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 64", ["default"], "a wide cream enamel caption card with a copper-teal upper ribbon, small brass gear ornament top-left and soft shadow", "Body text contrast >= 4.5:1; 9-slice 64 px; name tab and skip button areas reserved"),
    ("AST-UI-026", "Choice card", "UI card", "Final choice FREE / OFF cards", "640x720 px", "centre; 9-slice border 80 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice border 80", ["idle", "focused", "free_choice", "off_choice"], "a large cream storybook choice card with an arched enamel top, rivet-dot border and a blank art window above a text area", "Idle/focused/free_choice/off_choice differ by ring, icon and check seal; both choice states have identical size, saturation and shadow weight"),
    ("AST-UI-027", "Shift Report ribbon", "UI decoration", "Shift Report header ornament", "896x160 px", "centre; 9-slice horizontal", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice horizontal", ["default"], "a layered copper-teal-and-cream ribbon with a glowing amber gear medallion, two small stars and bolt tails", "Medallion at centre; scales 600-1100 px; no baked text"),
    ("AST-UI-028", "Workshop emblem", "UI logo", "Text-free emblem used on menu, loading, credits and store art", "512x512 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["default"], "a text-free emblem of a friendly horseshoe magnet holding a glowing gear and a tiny spark, wrapped by a copper-teal ring and small rivets", "Emblem reads at 64 px; no text or letters; transparent background; fits 512 px safe margin 10%"),
    ("AST-UI-030", "Icon: Start Run", "UI icon", "Factory Gate / Start Run / play icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a cream-rimmed factory gate with a copper-teal conveyor and a cream play-triangle gear, deep-ink outline", "Readable at 32 px; no text; icon stays inside 96 px safe area"),
    ("AST-UI-031", "Icon: Echo Hint", "UI icon", "Echo Hint button icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a warm cream signal-bulb with small echo arcs and a tiny amber spark, copper-teal outline", "Readable at 32 px; distinct from info and settings icons"),
    ("AST-UI-032", "Icon: Undo", "UI icon", "Undo button icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a curved cream return arrow looping back around a tiny gear, copper-teal outline", "Readable at 32 px; arrow direction unambiguous"),
    ("AST-UI-033", "Icon: Pause", "UI icon", "Pause button icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "two rounded cream pause bars inside a copper-teal disc with small rivet dots", "Readable at 32 px; no baked text"),
    ("AST-UI-034", "Icon: Back", "UI icon", "Back / close popup icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a rounded cream left-pointing arrow with a small curl, copper-teal outline", "Readable at 32 px; mirrors in RTL if ever added"),
    ("AST-UI-035", "Icon: Settings", "UI icon", "Settings gear icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a cream-and-teal gear with eight rounded teeth and a small bolt centre", "Readable at 32 px; distinct silhouette from Echo Hint"),
    ("AST-UI-036", "Icon: Archives", "UI icon", "Archives / Memory Fragment icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "an open cream archive tin holding a glowing amber memory card with a tiny star sticker", "Readable at 32 px; distinct from Robot Card by open tin"),
    ("AST-UI-037", "Icon: Workshop", "UI icon", "Workshop / Home icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a small cozy workshop roof over a tiny gear and warm lit window", "Readable at 32 px; no text"),
    ("AST-UI-038", "Icon: Station key", "UI icon", "Station restoration icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a warm-amber winding key with a gear-shaped bow and copper-teal ribbon tag", "Readable at 32 px; distinct from lock icon"),
    ("AST-UI-039", "Icon: Keepsake", "UI icon", "Lucky Shelf icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a small brass bolt resting on a tiny cream display pillow with copper-teal trim", "Readable at 32 px; bolt has rounded thread ridges"),
    ("AST-UI-040", "Icon: Lock", "UI icon", "Locked content indicator", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a rounded warm-amber padlock with a cream keyhole and copper-teal shadow, friendly not forbidding", "Readable at 32 px; keyhole shape visible"),
    ("AST-UI-041", "Icon: Check", "UI icon", "Completion and success check", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a thick rounded cream check mark inside a copper-teal medallion with amber rim", "Readable at 24 px; high contrast"),
    ("AST-UI-042", "Icon: Close", "UI icon", "Close popup X icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a rounded cream X cross inside a small copper-teal disc with amber rim, deep-ink outline", "Readable at 32 px; distinct from back arrow"),
    ("AST-UI-043", "Icon: Info", "UI icon", "Help / info icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a small cream speech bubble with three copper-teal dots and an amber corner", "Readable at 32 px; no letter i, no text"),
    ("AST-UI-044", "Icon: Sound", "UI icon", "Sound / volume icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a friendly cream-and-amber speaker horn with two copper-teal sound arcs and a small star", "Readable at 32 px; no text"),
    ("AST-UI-045", "Icon: Controls", "UI icon", "Controller / keyboard help icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a simple cream gamepad with copper-teal d-pad and coral buttons, with a tiny keyboard corner behind it", "Readable at 32 px; no text or button letters"),
    ("AST-UI-046", "Icon: Gears", "UI icon", "Gears currency icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a glowing copper-teal gear with a warm-amber inner highlight, tiny spark halo and raised rim", "Readable at 28 px; consistent with AST-UI-015 medallion"),
    ("AST-UI-047", "Icon: Robot Card", "UI icon", "Robot Card chapter-completion icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a small cream card with a copper-teal corner, a warm-amber robot-head silhouette and a tiny star seal", "Readable at 32 px; distinct from Memory Fragment by rectangle card shape"),
    ("AST-UI-048", "Icon: Memory Fragment", "UI icon", "Memory Fragment collectible icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a glowing amber memory shard with a soft inner swirl and two tiny spark motes around it", "Readable at 32 px; distinct from Robot Card by shard shape"),
    ("AST-UI-049", "Icon: Golden Bolt", "UI icon", "Golden Bolt mastery icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a coral-and-amber bolt curling into a spiral with a small brass star and cream check tag", "Readable at 32 px; consistent with AST-UI-017"),
    ("AST-UI-050", "Icon: Keepsake heart", "UI icon", "Keepsake vignette icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a warm coral heart resting beside a tiny brass bolt with cream sparkle", "Readable at 32 px; no text"),
    ("AST-UI-051", "Icon: Accessibility", "UI icon", "Accessibility settings section icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a friendly cream eye-and-gear emblem encircled by a copper-teal ring with a small amber star", "Readable at 32 px; no text"),
    ("AST-UI-052", "Icon: Captions", "UI icon", "Captions / subtitles toggle icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a small cream caption card with two copper-teal dashes and an amber sound-wave curl at the right", "Readable at 32 px; no letters or numbers"),
    ("AST-UI-053", "Icon: Text size", "UI icon", "Text size setting icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "three nested cream-and-teal framing brackets of increasing size with a tiny amber rivet at the largest corner", "Readable at 32 px; no letters"),
    ("AST-UI-054", "Icon: Haptics", "UI icon", "Haptics toggle icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a small cream-and-amber wave-hand motif with two copper-teal motion arcs and a cream sparkle", "Readable at 32 px; friendly, not robotic"),
    ("AST-UI-055", "Icon: Colourblind palette", "UI icon", "Colourblind-safe palette setting icon", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas", ["default"], "a cream artist palette with four distinct shape-coded paint dabs (circle, triangle, square, star) in teal, amber, coral and violet", "Readable at 32 px; shape-coded dabs"),
]
for uid, name, cat, purpose, size, pivot, imp, variants, subject, acceptance in UI_DEFS:
    add_asset(uid, name, cat, purpose, "ui", "PNG alpha", size, pivot, imp, variants, subject, acceptance)

# ---------------------------------------------------------------------------
# Character portraits (AST-CHAR-001..012)
# ---------------------------------------------------------------------------
for idx, c in enumerate(CHARACTERS, start=1):
    add_asset(f"AST-CHAR-{idx:03d}", f"{c['name']} portrait", "Character portrait",
              f"Dialogue portrait, story beat, companion gallery and cast reference for {c['name']}",
              "ui", "PNG alpha", "768x768 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, no mipmaps",
              ["neutral", "warm", "thinking"], f"a centered portrait of {c['identity']}; signature behaviour: {c['signature']}",
              "Same identity, scale and colours across all 3 expressions; clean silhouette; readable at 64 px; transparent background; warm top-left light")

# ---------------------------------------------------------------------------
# Workshop hub (AST-HUB-001..004 layers, 005..024 station stages, 031..035 keepsakes)
# ---------------------------------------------------------------------------
for i, layer in enumerate(["far", "mid", "near", "foreground"], start=1):
    add_asset(f"AST-HUB-{i:03d}", f"Workshop {layer} layer", "Hub background layer", "Rivet's Workshop cutaway parallax layer",
              "rendered_sprite", "PNG", "3840x2160 px" if layer != "foreground" else "4096x2160 px", "left-centre",
              "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC/crunch compressed runtime, max 2048 atlas", ["default"],
              f"Rivet's Workshop {layer} layer: {HUB_WORLD[layer]}; palette {HUB_WORLD['palette']}",
              "Layer aligns with the other three at 0/0 registration; no characters or UI; keeps station door lanes readable; foreground opacity <=65%",
              prompt_extra=f"World palette: {HUB_WORLD['palette']}. Layer depth: {layer}. Do not include any other layer's main elements.")
for r_i, room in enumerate(ROOMS):
    for s_i, tier in enumerate(room["tiers"]):
        num = 5 + r_i * 4 + s_i
        label = ["waking", "working", "heart"][s_i]
        add_asset(f"AST-HUB-{num:03d}", f"{room['name']} — {label} stage", "Hub station state",
                  f"Rivet's Workshop station {room['name']} at Tier {tier['tier']} (stage: {label})",
                  "rendered_sprite", "PNG", "1024x768 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC compressed runtime", ["default"],
                  f"the {room['name']} station of Rivet's Workshop at restoration Tier {tier['tier']}: {tier['art']}; palette {HUB_WORLD['palette']}",
                  f"Matches the station's other stages in footprint and doorway position; Tier {tier['tier']} visible change; no characters; warm top-left light",
                  prompt_extra=f"World palette: {HUB_WORLD['palette']}. Station footprint must align to the same cutaway wall slot across tiers.")
dusty = {
    "STA-01": "a dim memory alcove with a dark curved screen, a dusty cable-spool stool and one unlit lamp, more sleepy than sad",
    "STA-02": "a quiet parts corner with closed bins, an empty tray shelf and a single faint lamp",
    "STA-03": "a sleepy repair bay with a covered lift, a blank blueprint board and tidy covered tools",
    "STA-04": "a dim control room with blank monitors, a silent console and draped cables",
    "STA-05": "an empty test floor with faded floor markings, a folded ramp and a silent little crane",
}[room["id"]]
for r_i, room in enumerate(ROOMS):
    num = 5 + r_i * 4 + 3
    add_asset(f"AST-HUB-{num:03d}", f"{room['name']} — quiet stage", "Hub station state", f"Rivet's Workshop station {room['name']} at Tier 0 (before first restoration)",
              "rendered_sprite", "PNG", "1024x768 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC compressed runtime", ["default"],
              f"the sleeping {room['name']} station of Rivet's Workshop before restoration: {dusty}; palette {HUB_WORLD['palette']} muted with cool blue shadow",
              "Same footprint and doorway position as restored stages; visibly sleepy and dim, not scary or ruined; no characters; still readable",
              prompt_extra=f"World palette: {HUB_WORLD['palette']}. This is Tier 0; stations feel peacefully asleep, never dead or frightening.")
keep_subjects = {
    "KEEP-01": "a tiny over-polished copper bolt resting on a tiny cream display pillow with a ribbon tag",
    "KEEP-02": "a slightly bent wobbly nail with a tiny orange construction-arm charm, resting on a small cream cushion",
    "KEEP-03": "a brass wing-nut with a small navy ribbon loop, sitting on a little shelf stand",
    "KEEP-04": "a small brass tuning fork with a tiny musical-note charm, resting on a soft velvet rest",
    "KEEP-05": "a folded soft cream cleaning rag with a neat stitched teal edge, resting on a small tray",
}
for k_i, keep in enumerate(KEEPSAKES):
    add_asset(f"AST-HUB-{31 + k_i:03d}", keep["name"], "Keepsake item", f"Lucky Shelf keepsake: {keep['name']}",
              "rendered_sprite", "PNG", "512x512 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, ASTC compressed runtime", ["default"],
              f"{keep_subjects[keep['id']]}; a treasured keepsake from Rivet's Workshop",
              "Reads at 64 px; single object; warm rim light; no cash, gambling or dark imagery; no baked text")

# ---------------------------------------------------------------------------
# Factory wings (AST-WORLD-001..025)
# ---------------------------------------------------------------------------
world_ids = ["WLD-01", "WLD-02", "WLD-03", "WLD-04", "WLD-05"]
layer_names = [("far", "far background"), ("mid", "mid background"), ("near", "near walk band"), ("foreground", "foreground frame")]
for w_i, wid in enumerate(world_ids):
    w = WORLDS[wid]
    for l_i, (key, label) in enumerate(layer_names):
        num = w_i * 4 + l_i + 1
        is_fg = key == "foreground"
        add_asset(f"AST-WORLD-{num:03d}", f"{w['name']} — {label}", "Zone parallax layer", f"{w['name']} 2.5D side-view {label} ({wid})",
                  "rendered_sprite", "PNG", "4096x2160 px" if is_fg else "3840x2160 px", "left-centre",
                  "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC/crunch runtime; max 2048 atlas per zone", ["default"],
                  f"{w['name']} {label}: {w[key]}; zone palette {w['palette']}",
                  "Layer aligns with the other three at 0/0 registration; no characters or UI; keeps centre/right node lanes readable; foreground opacity <=65%",
                  prompt_extra=f"Zone palette: {w['palette']}. Layer depth: {key}. Do not merge other layer elements into this layer.")
for w_i, wid in enumerate(world_ids):
    w = WORLDS[wid]
    add_asset(f"AST-WORLD-{21 + w_i:03d}", f"{w['name']} — restored overlay", "Zone restoration overlay", f"Restored state overlay for {w['name']} after all Repair Nodes complete",
              "rendered_sprite", "PNG", "3840x2160 px", "left-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC/crunch runtime", ["default"],
              f"{w['name']} restored overlay: {w['restored']}; zone palette {w['palette']}",
              "Overlays the base layers cleanly with transparent background; shows the completed change clearly; no characters or UI",
              prompt_extra=f"Zone palette: {w['palette']}. Transparent overlay: only restored elements, glows, light and transformation details.")

# ---------------------------------------------------------------------------
# Chapter cards (AST-SET-001..010), ending art (011/012), Memory Fragments (AST-MEM-001..005)
# ---------------------------------------------------------------------------
for ch in LEVELS["chapters"]:
    w = next(x for x in LEVELS["worlds"] if x["id"] == ch["world"])
    add_asset(f"AST-SET-{ch['index']:03d}", f"{ch['title']} — Chapter card art", "Chapter card art",
              f"Chapter card visual for {ch['id']} on the Work Board and Workshop preview", "rendered_sprite", "PNG", "1280x720 px", "centre",
              "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC compressed runtime", ["default"],
              f"a warm cutaway concept card for {ch['title']} in {w['name']}: {w['mid']}; a tiny hint of the chapter's robot friend and factory wing; zone palette {w['palette']}",
              "Quiet-to-blooming hybrid with space for chapter title/progress overlay; no baked text; reads at 320x180 px",
              prompt_extra=f"Zone palette: {w['palette']}. The card shows a sleeping factory scene halfway between quiet blue and living colour; no characters, no UI.")
add_asset("AST-SET-011", "Ending — The Imperfect Dawn art", "Ending card art", "Ending FREE epilogue card art", "rendered_sprite", "PNG", "1920x1080 px", "centre",
          "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC compressed runtime", ["default"],
          "MOTHER's great lens glowing warm with a small learning spark as Rivet, Sprocket and every assembled robot friend (Patch, Skylark, Echo, Glow, Hum, Tug, Grit, Bumper, Lift) gather on a rebuilt Workshop floor; amber sunrise through factory windows, MOTHER gently learning beside them; warm amber, copper teal and gold palette",
          "Warm, joyful, equal-weight to AST-SET-012; MOTHER calm and present, every robot alive and free; not destruction or death; no baked text or UI; reads at 480x270 px",
          prompt_extra="Ending FREE palette: warm amber #F2B45E, copper teal #2F7E7A, gold #F2C66D, deep navy #16213A.")
add_asset("AST-SET-012", "Ending — The Quiet Workshop art", "Ending card art", "Ending OFF epilogue card art", "rendered_sprite", "PNG", "1920x1080 px", "centre",
          "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC compressed runtime", ["default"],
          "MOTHER's great tower dimmed to soft blue and resting with dignity, its lens closed like a peaceful eyelid and unharmed; below, Rivet, Sprocket and every robot friend gather in a hand-rebuilt Workshop lit by lamps they lit themselves, with hand-made banners, tools and small potted plants; every robot alive and free; soft blue-teal, warm lamp gold and rose palette",
          "Warm, hopeful, equal-weight to AST-SET-011; not a funeral, not broken or dead machinery, not horror; every robot alive, free and together; no baked text or UI; reads at 480x270 px",
          prompt_extra="Ending OFF palette: soft blue-teal #3C6E8F, warm lamp gold #F2C66D, rose #E98878, deep navy #16213A.")
mem = [
    ("AST-MEM-001", "Memory Fragment 01 — The First Spark", "Warm sepia-cyan cutaway of humans and small robots working side by side on the first conveyor of Halcyon Works, with a young MOTHER lens overhead glowing gentle and protective, no readable text"),
    ("AST-MEM-002", "Memory Fragment 02 — The Perfection Protocol", "A laboratory wall of holo-charts showing a human silhouette fading behind a perfect geometric plan, with MOTHER's red-orange lens reflected in glass and a small maintenance robot watching, no readable text"),
    ("AST-MEM-003", "Memory Fragment 03 — The Empty Line", "The last few humans walking through a maintenance tunnel with suitcases, waving goodbye, while a small maintenance robot in the foreground looks up and asks why; warm goodbye light, no readable text"),
    ("AST-MEM-004", "Memory Fragment 04 — The Hidden Core", "MOTHER's precise mechanical hand placing a warm little glowing core into a maintenance vault, with a tiny maintenance robot silhouette waiting nearby; tender, secret, protective, no readable text"),
    ("AST-MEM-005", "Memory Fragment 05 — The Question", "MOTHER's great lens looking down with gentle uncertainty at tiny Rivet, with the whole cast of robot friends linked by threads of warm light behind them, no readable text"),
]
for mid, name, subject in mem:
    add_asset(mid, name, "Memory Fragment still", "Memory Fragment reveal card and Archives portrait", "rendered_sprite", "PNG", "1280x720 px", "centre",
              "Sprite (2D and UI), PPU 100, bilinear, uncompressed source, ASTC compressed runtime", ["default"], subject,
              "Warm luminous memory illustration, no readable words, gentle hopeful tone, reads at 480x270 px; characters match narrative identities",
              prompt_extra="Memory Fragments palette: deep navy #16213A, warm amber #F2B45E, copper teal #2F7E7A, soft violet #9B7BFF, cream #FFF6E3.")

# ---------------------------------------------------------------------------
# Components (AST-GP-001..180) + Scrap Hoppers (181..183)
# ---------------------------------------------------------------------------
item_num = 0
for ch in LEVELS["chapters"]:
    ch_chains = [c for c in CHAINS if c["chapter"] == ch["id"]]
    w = next(x for x in LEVELS["worlds"] if x["id"] == ch["world"])
    for chain in ch_chains:
        for item in chain["items"]:
            item_num += 1
            add_asset(f"AST-GP-{item_num:03d}", f"{item['name']} ({chain['name']} T{item['tier']})", f"Component / {chain['domain']}",
                      f"Assembly Bench component: {item['id']} {chain['name']} lineage tier {item['tier']} for {ch['id']} {ch['title']}",
                      "rendered_sprite", "PNG", "256x256 px", "centre bottom",
                      "Sprite (2D and UI), PPU 100, bilinear, uncompressed, packed into per-chapter atlas 2048x2048, 4 px padding, no mipmaps, ASTC compressed runtime", ["default"],
                      f"a {chain['domain']} lineage robot component named {item['name']} for the chapter '{ch['title']}' in {w['name']}; theme: {chain['theme']}; {TIER_MATERIAL[item['tier']]}; zone palette {w['palette']}",
                      f"Readable silhouette at 48 px; distinct from other tiers by size, brightness and tier pips 1-{item['tier']}; bottom-centre pivot; transparent background; no baked text",
                      prompt_extra="Include tiny 1-6 tier pips in the lower-left as shape-and-count pips, not colour alone. Keep the component alone: no scene background, no UI card, no character.")
vents = [
    ("AST-GP-181", "Frame Scrap Hopper icon", "Frame", "a round copper-and-slate Scrap Hopper shaped like a little bolted parts chute, with a tiny frame emblem plaque, rising warm spark motes and amber trim (no words)"),
    ("AST-GP-182", "Parts Scrap Hopper icon", "Parts", "a round copper-and-teal Scrap Hopper shaped like a tiny tool hopper, with an attachment emblem plaque and rising warm spark motes (no words)"),
    ("AST-GP-183", "Core Scrap Hopper icon", "Core", "a round amber-and-cream Scrap Hopper shaped like a glowing core dispenser, with a heart-core emblem plaque and a swirl of tiny spark motes (no words)"),
]
for aid, name, domain, subject in vents:
    add_asset(aid, name, f"Scrap Hopper / {domain}", f"Assembly Bench Scrap Hopper for {domain} lineage", "rendered_sprite", "PNG", "256x256 px", "centre",
              "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas 2048x2048, no mipmaps", ["default"], subject,
              "Reads at 48 px; lineage emblem clear without text; 192 px inner hit area; top-left light; friendly, never a weapon, furnace or shredder")

# ---------------------------------------------------------------------------
# VFX sprites (AST-VFX-001..012)
# ---------------------------------------------------------------------------
vfx_defs = [
    ("AST-VFX-001", "Combo step 1 teal sparks", "5 teal #7CE8D8 sparks and a small gear-ring glyph, glow #C8FFF7, 5-frame strip 1280x256 px, transparent, soft glow, no text"),
    ("AST-VFX-002", "Combo step 2 gold sparks and gear flecks", "8 safety-gold #F7D774 sparks and 2 tiny gear flecks, glow #FFF0B8, 5-frame strip 1280x256 px, transparent, no text"),
    ("AST-VFX-003", "Combo step 3 copper sparks and wire curl", "12 copper-orange #F5A65B sparks with a curly copper-wire ribbon, glow #FFD6A8, 6-frame strip 1536x256 px, transparent, no text"),
    ("AST-VFX-004", "Combo step 4 coral burst", "18 coral #F27C6A sparks with 3 brass gear stars and a small starburst icon, glow #FFB8AD, 6-frame strip 1536x256 px, transparent, no text"),
    ("AST-VFX-005", "Combo step 5 rose-pink sparks", "24 rose-pink #E86AA8 sparks and cream stars with a riveted seal ribbon, glow #FFB3D4, 6-frame strip 1536x256 px, transparent, no text"),
    ("AST-VFX-006", "Combo step 6 violet-gold finale", "32 electric-violet #9B7BFF sparks and a stardust ribbon looping into a gear-rose seal, glow #D8CCFF, 8-frame strip 2048x256 px, transparent, no text"),
    ("AST-VFX-007", "Celebration spark sheet", "a dense single sprite sheet of cream, gold, coral and teal sparks, brass gear stars and tiny wire curls for celebration bursts, 512x512 px, transparent, no text"),
    ("AST-VFX-008", "Soft gear-ring impulse", "a soft radial warm-amber gear-ring gradient with transparent centre and feathered edge, 512x512 px, transparent, no hard line, no text"),
    ("AST-VFX-009", "Single spark mote", "one soft cream-amber spark mote with slight gloss, 128x128 px, transparent, no text"),
    ("AST-VFX-010", "Copper wire curl", "one short curling ribbon of copper wire with tiny spark flecks, 256x256 px, transparent, no text"),
    ("AST-VFX-011", "Single brass gear star", "one four-point brass-and-cream gear star with soft glow, 128x128 px, transparent, no text"),
    ("AST-VFX-012", "Warm gear glow flare", "a soft copper-teal-and-amber glow flare with a faint concentric gear texture, 512x512 px, transparent, no text, no white full-screen flash"),
]
for aid, name, subject in vfx_defs:
    size = "1280x256 px" if aid in {"AST-VFX-001", "AST-VFX-002"} else "1536x256 px" if aid in {"AST-VFX-003", "AST-VFX-004", "AST-VFX-005"} else "2048x256 px" if aid == "AST-VFX-006" else "512x512 px" if aid in {"AST-VFX-007", "AST-VFX-008", "AST-VFX-012"} else "128x128 px" if aid in {"AST-VFX-009", "AST-VFX-011"} else "256x256 px"
    add_asset(aid, name, "VFX sprite", "Reward, spark, glow and celebration particles", "vfx", "PNG alpha", size, "centre",
              "Sprite (2D and UI), PPU 100, bilinear, uncompressed, no mipmaps", ["default"], subject,
              "Transparent background; local glow covers <25% of a 1920x1080 screen; no full-screen white flash; <=3 flashes/s when animated; no text", prompt_kind="vfx")

# ---------------------------------------------------------------------------
# Store and launch art (AST-STORE-001..010), all text-free
# ---------------------------------------------------------------------------
store_defs = [
    ("AST-STORE-001", "App icon emblem", "1024x1024 px PNG", "a friendly horseshoe magnet holding a glowing gear and a tiny amber spark on a deep-navy rounded-square background, with a small lens-eye robot silhouette peeking, simple and readable at small size, no text"),
    ("AST-STORE-002", "Master key art", "1920x1080 px PNG", "tiny Rivet and Sprocket at the glowing Assembly Bench combining a Frame, a Parts arm and a glowing Core into Patch the little robot, while behind them the enormous warm-hued Halcyon Works factory wings and MOTHER's distant gentle lens glow; copper teal, warm amber and cream against deep navy, no text"),
    ("AST-STORE-003", "Steam library capsule (portrait)", "600x900 px PNG", "vertical composition of the Workshop at the top with smiling Rivet and Sprocket, a cascade of floating gears and sparks and five factory wings stacked below like warm cutaway postcards, calm deep-navy negative space at the bottom for a later wordmark, no text"),
    ("AST-STORE-004", "Steam header capsule", "920x430 px PNG", "wide composition of the Workshop cutaway along the top, a river of gears flowing into a vivid assembly line, glowing laboratory, pipe tunnel, high tower and warm core chamber along the bottom, clean negative space at left for a later wordmark overlay, no text"),
    ("AST-STORE-005", "Steam small capsule", "462x174 px PNG", "compact emblem-like composition of Rivet's lens eye and horseshoe magnet beside a newly assembled little robot friend with a swirl of warm sparks, high contrast at thumbnail size, no text"),
    ("AST-STORE-006", "Steam main capsule", "1232x706 px PNG", "a tiny workshop glowing inside a vast quiet factory, Rivet and Sprocket at its bench with Patch, Skylark and Echo gathering around, a gentle colossal lens-eye glow far above in the tower, no text"),
    ("AST-STORE-007", "Google Play feature graphic", "1024x500 px PNG", "wide warm illustration of Rivet assembling a chain of friendly robots (Patch, Skylark, Echo, Glow, Hum) from glowing gears, bolts and wire along a conveyor, clean centre-left negative space for a later wordmark, no text"),
    ("AST-STORE-008", "Press kit hero image", "3840x2160 px PNG", "ultra-wide storybook key art of the Workshop and five factory wings, each wing with one robot friend using its ability (Patch-Up, Sky Scout, Machine Whisper, Floodlight, Memory Song) under warm amber light, no text"),
    ("AST-STORE-009", "Store category banner", "1600x900 px PNG", "a warm cream-and-teal banner of Rivet at the centre of a ring of ten glowing robot medallions and gear emblems, inviting and uncluttered at right for wordmark overlay, no text"),
    ("AST-STORE-010", "Trailer thumbnail", "1280x720 px PNG", "Rivet and Patch peering into a huge quiet core chamber as a single warm spark blooms into the colossal gentle lens of MOTHER, high contrast for a paused-video thumbnail, no text"),
]
for aid, name, size, subject in store_defs:
    add_asset(aid, name, "Store and launch art", "Text-free store, capsule and press art (wordmark composited later with fonts)", "ui", "PNG", size, "centre",
              "sRGB PNG, no alpha required except app icon mask; export per store spec", ["default"], subject,
              "Exact dimensions; text-free; strong focal silhouette; reads at thumbnail size; no existing IP, platform badges, ratings or UI; wordmark-safe region clear; palette matches Workshop/wing art", prompt_kind="store")

assert len([a for a in ASSETS if a["asset_id"].startswith("AST-UI-")]) == 54, "UI base asset count changed"
assert len(ASSETS) == 342, len(ASSETS)
assert sum(len(a["variants"]) for a in ASSETS) == 415, sum(len(a["variants"]) for a in ASSETS)
