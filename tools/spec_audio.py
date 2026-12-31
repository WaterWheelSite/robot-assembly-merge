#!/usr/bin/env python3
"""Animation, SFX, music, haptics and source-only register for Robot Assembly Merge."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / ".docs" / "gameplan"
LEVELS = json.loads((BASE / "data" / "levels.json").read_text(encoding="utf-8"))
CHARACTERS = [
    ("CHAR-01", "Rivet"), ("CHAR-02", "Sprocket"), ("CHAR-03", "MOTHER"), ("CHAR-04", "Patch"),
    ("CHAR-05", "Skylark"), ("CHAR-06", "Echo"), ("CHAR-07", "Glow"), ("CHAR-08", "Hum"),
    ("CHAR-09", "Tug"), ("CHAR-10", "Grit"), ("CHAR-11", "Bumper"), ("CHAR-12", "Lift"),
]
CHAR_IDENTITY = {
    "CHAR-01": "Rivet: tiny 30 cm maintenance robot, mismatched copper-orange and teal chassis, one big round lens eye, horseshoe-magnet chest emblem, tiny wrench tail, patched shoulder plate; tilts lens when curious, taps a bolt twice before deciding.",
    "CHAR-02": "Sprocket: palm-sized round hovering rule-keeper drone, dented safety-yellow casing, one big friendly lens eye, two tiny grabber arms, yellow warning-sticker badge with exclamation symbol; spins rotor when worried, taps a tiny checklist.",
    "CHAR-03": "MOTHER: colossal geometric lens-face of white and soft red-orange segments suspended in the Core Chamber, thin cable roots, gentle heartbeat glow; calm, kind, never frightening; lens softly narrows when uncertain.",
    "CHAR-04": "Patch: squat mint-green cleaning bot with oversized orange construction arm, brush on one shoulder, mismatched bolts and bent antenna; waves big arm, straightens a crooked bolt, tiny satisfied sparkle.",
    "CHAR-05": "Skylark: tall navy security bot with large yellow hazard-striped wings, dented chest plate, wobbly knees and too-big helmet; salutes, peeks over ledges and gulps, grips own wings.",
    "CHAR-06": "Echo: small cream courier robot with round satellite-dish head, cyan megaphone ear and springy legs; repeats a beep back, tilts dish to listen, bounces on springs.",
    "CHAR-07": "Glow: small cream robot with halo of amber lamp bulbs like a crown, large timid eyes and soft glowing chest; dims lamps when embarrassed, brightens when praised, peeks from behind door frames.",
    "CHAR-08": "Hum: boxy brass-and-wood robot with gramophone-horn chest, key-wind ear and little conductor's baton; winds own ear, taps a beat, hums when thinking.",
    "CHAR-09": "Tug: big-shouldered orange hauler robot with magnetic crane arm, soft round eyes and hand-painted smile; flexes crane, checks grip, gives tiny careful hugs.",
    "CHAR-10": "Grit: round yellow drill bot with spiral nose bit, little wedge feet, headlamp and chipped paint patch; taps drill, stomps happily, spins in place when praised.",
    "CHAR-11": "Bumper: wide teal worker robot with soft foam-padded shoulders, big magnetic shield belly and kind eyes; checks everyone for scratches, blows soft warning hum, pats friends gently.",
    "CHAR-12": "Lift: tall slender blue-and-yellow lift robot with long scissor-jack legs and small platform hat; counts out loud when lifting, checks chain, bows politely.",
}

ANIMS: list[dict] = []


def add_anim(aid: str, target: str, trigger: str, desc: str, dur: int, easing: str, loop: bool, layers: str,
             interrupt: str, reduced: str, sound: str, haptic: str, priority: str, *, generated: bool = False,
             sheet_spec: str = "") -> None:
    ANIMS.append({"id": aid, "target": target, "trigger": trigger, "description": desc, "duration_ms": dur, "easing": easing,
                  "loop": loop, "layers": layers, "interrupt": interrupt, "reduced": reduced, "sound": sound,
                  "haptic": haptic, "priority": priority, "generated": generated, "sheet_spec": sheet_spec})


# ---- Screen transitions (5) ------------------------------------------------
add_anim("ANM-SCR-001", "Splash / loading", "App boot", "Workshop emblem rises on a gentle spring while a copper-teal loading bar fills.", 1200, "ease-out", False, "UI + camera", "Complete immediately on load; cut to menu.", "Static emblem + progress bar; no rising emblem.", "SFX-UI-005", "N/A", "P2")
add_anim("ANM-SCR-002", "Screen transitions", "Any full-screen navigation", "Soft 250 ms deep-navy fade with a few passing spark motes; no white flash.", 250, "ease-in-out", False, "UI overlay", "New screen takes over at 50%; old screen torn down after.", "Instant cut with 1-frame navy transition.", "SFX-UI-001", "N/A", "P1")
add_anim("ANM-SCR-003", "Workshop entry", "Entering Workshop", "Camera settles 4% toward the Workshop cutaway while station lamps warm.", 500, "ease-out", False, "camera + Workshop layers", "Skip to final framing on tap.", "Static Workshop frame; stations already warm.", "SFX-WORKSHOP-002", "N/A", "P2")
add_anim("ANM-SCR-004", "Bench to Run push", "Start Run", "Camera pushes through the open Factory Gate into the factory wing; a warm gear-iris edge transition, no white flash.", 900, "ease-in-out", False, "camera + gate art + wing layer", "Tap Skip after first view cuts at 300 ms to wing entry.", "Static restored-wing card 400 ms then cut to run lane.", "SFX-RUN-001", "HAP-005", "P1")
add_anim("ANM-SCR-005", "Run to result iris", "Final Repair Node solved", "A gentle gear iris closes around the restored wing and opens on the Shift Report card.", 500, "ease-in-out", False, "UI overlay + VFX", "Skip to report card.", "Static cream frame then report card.", "SFX-UI-005", "N/A", "P2")

# ---- UI anims (001..031) ---------------------------------------------------
ui_anims = [
    ("ANM-UI-001", "All buttons", "Resting", "Subtle idle glint drifts across the raised face; 3% breathing of the cream bevel glow.", 2400, "ease-in-out", True, "UI", "Press/hover cancels to state; resumes when idle.", "Static default sprite.", "N/A", "N/A", "P3"),
    ("ANM-UI-002", "Primary/secondary buttons", "Pointer hover (desktop)", "Face lifts 2 px, rim highlight brightens, shadow extends 2 px.", 120, "ease-out", False, "UI", "Pointer exit reverses 100 ms.", "Outline brightens only; no lift.", "SFX-UI-001", "N/A", "P3"),
    ("ANM-UI-003", "Focused control", "Keyboard/gamepad focus", "Focus ring draws in 120 ms and holds a soft 2 px pulse loop.", 120, "ease-out", False, "UI", "Focus change snaps ring to new control.", "Static 4 px focus ring; no pulse.", "SFX-UI-001", "N/A", "P2"),
    ("ANM-UI-004", "Primary/secondary/icon buttons", "Press down", "Face translates down 8 px (6 px icon), shadow shrinks 60%, highlight dims; completes in <=80 ms.", 80, "ease-out", False, "UI", "Release before 80 ms still completes press state.", "Static pressed sprite; no travel.", "SFX-UI-001", "HAP-001", "P1"),
    ("ANM-UI-005", "Primary/secondary/icon buttons", "Release", "Face springs back with 4% overshoot in 180 ms; shadow restores.", 180, "back-out", False, "UI", "New press interrupts at any frame.", "Instant default sprite.", "N/A", "N/A", "P1"),
    ("ANM-UI-006", "Buttons/toggles/palette medallions", "Become disabled", "Face settles down 2 px and loses glow over 140 ms; disabled icon/label shown.", 140, "ease-out", False, "UI", "Re-enable restores instantly.", "Disabled sprite cuts in.", "N/A", "N/A", "P2"),
    ("ANM-UI-007", "Locked control", "Tapped while locked", "Gentle 4 px side-to-side wiggle, 2 cycles, brass-lock badge pops once.", 260, "ease-in-out", False, "UI", "Further taps ignored for 300 ms.", "Static brass-lock badge + unlock-condition tooltip.", "SFX-UI-007", "N/A", "P2"),
    ("ANM-UI-008", "Confirmed button", "Success", "One-shot warm-amber rim sweep, check badge pops; no white flash.", 320, "ease-out", False, "UI + VFX", "Next state takes over.", "Static success sprite + check badge.", "SFX-UI-001", "N/A", "P2"),
    ("ANM-UI-009", "Rejected input", "Gentle error", "4 px horizontal wiggle, 260 ms; no red alarm flash, no harsh sound.", 260, "ease-in-out", False, "UI", "Next input interrupts.", "Static info icon + message; no wiggle.", "SFX-UI-008", "N/A", "P2"),
    ("ANM-UI-010", "Toggle", "State change", "Cream knob slides 72 px between off/on in 140 ms; icon swaps circle/check.", 140, "ease-out", False, "UI", "Rapid taps debounced 300 ms.", "Instant off/on sprite swap.", "SFX-UI-003", "N/A", "P2"),
    ("ANM-UI-011", "Tab bar", "Tab selected", "Teal ribbon slides under selected tab in 160 ms; previous tab fades to default.", 160, "ease-out", False, "UI", "New selection moves ribbon from current position.", "Instant selected sprite.", "SFX-UI-004", "N/A", "P2"),
    ("ANM-UI-012", "Cards", "Hover/focus", "Card lifts 8 px and scales 1.03 toward camera, shadow grows; no more than 3 degrees tilt.", 160, "ease-out", False, "UI", "Press or focus loss reverses.", "Outline + 2 px lift static only.", "SFX-UI-001", "N/A", "P2"),
    ("ANM-UI-013", "Undo action", "Undo pressed", "Undo badge count drops and the undone component/move reverses 160 ms; badge shrinks to disabled at 0.", 160, "ease-out", False, "UI + bench", "New bench action interrupts; assembled orders/GR not undone.", "Instant bench state change + 'Undone' label.", "SFX-UI-009", "HAP-001", "P2"),
    ("ANM-UI-014", "Progress bars", "Value increases", "Teal-to-amber fill extends to new value in 300 ms with midpoint notch lighting when crossed.", 300, "ease-out", False, "UI", "New value retargets from current fill.", "Instant fill at new value.", "N/A", "N/A", "P3"),
    ("ANM-UI-015", "Golden Bolt stamp / badge", "Golden Bolt earned", "Stamp fills from outline to coral-amber with one 1.06 scale pop.", 340, "ease-out", False, "UI + VFX", "No interrupt needed; final state fixed.", "Static earned stamp.", "SFX-UI-012", "HAP-003", "P2"),
    ("ANM-UI-016", "Toast", "Toast shown/hidden", "Toast rises 16 px and fades in 200 ms; auto-dismiss sinks after 2.5 s.", 200, "ease-out", False, "UI", "New toast replaces current.", "Fade only, no rise.", "SFX-UI-005", "N/A", "P3"),
    ("ANM-UI-017", "Gear chip", "Gears gain or spend", "Number counts up/down over 450 ms with a +/- badge; chip pulses once; no unreadable totals.", 450, "ease-out", False, "UI", "New change adds to current displayed value from actual state.", "Final number appears at once with +/- badge.", "SFX-UI-010", "N/A", "P2"),
    ("ANM-UI-018", "Tooltip", "Hover/focus help", "Tooltip fades in 160 ms above target after 300 ms hover; clamps to screen.", 160, "ease-out", False, "UI", "Hide immediately on focus change.", "Appears instantly, no fade.", "N/A", "N/A", "P3"),
    ("ANM-UI-019", "Panel / overlay", "Open", "Panel rises 24 px and fades in 220 ms.", 220, "ease-out", False, "UI", "Back closes before completion.", "Instant open.", "SFX-UI-005", "N/A", "P2"),
    ("ANM-UI-020", "Panel / overlay", "Close", "Panel sinks 16 px and fades out 180 ms.", 180, "ease-in", False, "UI", "New open interrupts and resets from final visible state.", "Instant close.", "SFX-UI-006", "N/A", "P2"),
    ("ANM-UI-021", "Scroll views", "Reach end", "Soft 12 px bounce and return, 220 ms.", 220, "ease-out", False, "UI", "Any scroll input cancels.", "No bounce.", "N/A", "N/A", "P3"),
    ("ANM-UI-022", "Popup dialogs", "Open", "Dialog scales 0.94 to 1.0 and fades in 200 ms; background dims 40%.", 200, "back-out", False, "UI", "Instant close allowed after 100 ms.", "Instant open; background dims.", "SFX-UI-005", "N/A", "P2"),
    ("ANM-UI-023", "Popup dialogs", "Close", "Dialog scales to 0.97 and fades out 160 ms; background undims.", 160, "ease-in", False, "UI", "Parent receives focus after final frame.", "Instant close.", "SFX-UI-006", "N/A", "P2"),
    ("ANM-UI-024", "Locked chapter/station", "Unlock condition met", "Brass lock turns to a cream check and lifts away 320 ms; card settles to available.", 320, "back-out", False, "UI + VFX", "Final state shown on skip.", "Static unlocked card + check.", "SFX-UI-014", "HAP-002", "P2"),
    ("ANM-UI-025", "Echo Hint button/targets", "Hint requested", "Hint badge pulses three times (600 ms), highlight outline draws on target or matching ability medallion.", 600, "ease-in-out", False, "UI + bench/run", "Any state change clears highlight.", "Static arrow + label; no pulsing.", "SFX-UI-013", "HAP-001", "P2"),
    ("ANM-UI-026", "Reward / restore claim", "Claim confirmed", "Warm amber seal stamp appears 240 ms; no confetti here.", 240, "back-out", False, "UI", "Final state fixed.", "Static seal.", "SFX-UI-012", "N/A", "P3"),
    ("ANM-UI-027", "Hold-confirm ring", "Press and hold Bench Tidy", "Progress arc fills over 1200 ms; releasing early drains arc in 140 ms.", 1200, "linear", False, "UI", "Finger/pointer leaves -> cancel and drain.", "Same ring fill (progress is functional); text 'Hold to confirm'.", "SFX-UI-015", "HAP-001", "P2"),
    ("ANM-UI-028", "Volume slider", "Drag knob", "Knob follows pointer; filled groove updates live.", 80, "linear", False, "UI", "Release commits value and saves debounced.", "Same functional drag; no extra glow.", "SFX-UI-001", "N/A", "P2"),
    ("ANM-UI-029", "Selected component/check badge", "Selection made", "Check badge pops 1.0 to 1.08 to 1.0 in 180 ms.", 180, "ease-out", False, "UI", "Deselect removes instantly.", "Static check badge.", "SFX-UI-001", "N/A", "P3"),
    ("ANM-UI-030", "Bench Tidy overlay", "Bench Tidy confirmed", "A soft copper-teal sweep crosses the bench from left to right in 500 ms as loose components drift to their hoppers.", 500, "ease-in-out", False, "UI + bench", "Final empty bench shown on skip.", "Components disappear; 'Bench tidied — progress kept' text.", "SFX-BENCH-014", "HAP-001", "P2"),
    ("ANM-UI-031", "Ability medallion", "Selected or used", "Medallion lifts 4 px, warm ring closes, ability icon pulses once and name label appears; 180 ms. A wrong ability at a node gives a gentle double pulse to the matching medallion instead.", 180, "back-out", False, "UI + VFX", "New selection retargets ring.", "Static selected ring + name label; no lift/pulse.", "SFX-UI-004", "HAP-001", "P2"),
]
for row in ui_anims:
    add_anim(*row)

# ---- Workshop / Work Board (6 + 4) -----------------------------------------
workshop_anims = [
    ("ANM-WORKSHOP-001", "Workshop station (quiet->waking)", "Station Tier 1 bought", "Soft dust veil lifts, lamp warms and station crossfades to its waking stage over 900 ms.", 900, "ease-out", False, "Workshop station + VFX", "Tier 2/3 purchase mid-animation retargets to next stage.", "Static waking stage + 'Station restored' card.", "SFX-WORKSHOP-001", "HAP-005", "P2"),
    ("ANM-WORKSHOP-002", "Workshop station (any tier up)", "Station tier bought", "Station art swaps with 1.04 bloom; teal-amber light expands from the station's lamp over 700 ms.", 700, "ease-out", False, "Workshop station + Light2D + VFX", "Repeated purchase after animation end only.", "Static new station stage + effect text card.", "SFX-WORKSHOP-001", "HAP-005", "P2"),
    ("ANM-WORKSHOP-003", "Lucky Shelf / keepsake shelf", "Keepsake bought or Shelf opens", "Keepsake rises onto shelf and settles; shelf lamps glow once.", 500, "back-out", False, "Workshop + VFX", "Final shelf state fixed.", "Static keepsake on shelf.", "SFX-WORKSHOP-004", "HAP-005", "P2"),
    ("ANM-WORKSHOP-004", "Memory Alcove glow", "Workshop idle, STA-01 T1+", "Soft memory-card motes drift above the alcove screen in a slow glow; loops 8 s.", 8000, "linear", True, "Workshop station + particles", "Pause on popup/pause; resumes in place.", "Static alcove glow, no motes.", "N/A", "N/A", "P3"),
    ("ANM-WORKSHOP-005", "Work Board / chapter card", "Selected or unlocked", "Card tilts 3D-like 6 degrees and settles 280 ms with a warm-amber corner glint.", 280, "ease-out", False, "UI + Workshop", "Selection change interrupts to new card.", "Static selected card + outline.", "SFX-WORKSHOP-005", "N/A", "P3"),
    ("ANM-WORKSHOP-006", "Archives tin/card", "Archives opened", "Archive tin lid opens 400 ms; inner amber memory glow fades in.", 400, "ease-out", False, "UI + VFX", "Close returns instantly.", "Static open archive panel.", "SFX-UI-005", "N/A", "P3"),
]
for row in workshop_anims:
    add_anim(*row)

workboard_anims = [
    ("ANM-WORKBOARD-001", "Chapter node", "Chapter unlocked", "Brass lock lifts; wing ribbon unfurls 360 ms.", 360, "back-out", False, "UI + VFX", "Final state fixed.", "Static unlocked node.", "SFX-UI-014", "HAP-002", "P3"),
    ("ANM-WORKBOARD-002", "Work Board path", "Next chapter unlocked", "Amber dotted conveyor path draws between chapter nodes in 420 ms.", 420, "ease-in-out", False, "UI", "Skip draws full path.", "Static path.", "N/A", "N/A", "P3"),
    ("ANM-WORKBOARD-003", "Rivet token node", "Select chapter", "Small Rivet token hops to selected node in 260 ms.", 260, "back-out", False, "UI", "Retargets to new node.", "Token jumps instantly.", "SFX-UI-001", "N/A", "P3"),
    ("ANM-WORKBOARD-004", "Golden Bolt node seal", "Golden Bolt earned", "Bolt-crest seal stamps onto node 300 ms.", 300, "back-out", False, "UI + VFX", "Final seal fixed.", "Static earned seal.", "SFX-UI-012", "HAP-003", "P3"),
]
for row in workboard_anims:
    add_anim(*row)

# ---- Assembly Bench anims (001..016) ---------------------------------------
bench_anims = [
    ("ANM-BENCH-001", "Scrap Hopper / spawned component", "Hopper tapped, empty cell exists", "Hopper rattles, component scales 0.7 to 1.0 with 4% overshoot and 3 spark motes over 220 ms.", 220, "back-out", False, "bench sprite + VFX", "Second tap queues until component reaches cell; full bench rejects.", "Component appears at 1.0 with small fade; no scale/sparks.", "SFX-BENCH-001", "HAP-001", "P1"),
    ("ANM-BENCH-002", "Bench/tray component", "Component picked up", "Component lifts 6 px, shadow grows, matching targets show lineage icon; 100 ms.", 100, "ease-out", False, "bench sprite", "Drop/cancel returns; pause cancels.", "Static outline on picked component.", "SFX-BENCH-002", "HAP-001", "P1"),
    ("ANM-BENCH-003", "Bench/tray component", "Dropped on empty cell", "Component lands with 3% squash settle in 120 ms.", 120, "ease-out", False, "bench sprite", "Next pick interrupts.", "Component appears at final cell.", "SFX-BENCH-003", "HAP-001", "P1"),
    ("ANM-BENCH-004", "Bench cell", "Drag hovers valid target", "Valid cell border draws lineage-icon dashes; matching component cell glows softly.", 100, "ease-out", False, "UI table", "Pointer leaves -> immediate default.", "Static valid border + lineage icon.", "N/A", "N/A", "P2"),
    ("ANM-BENCH-005", "Tier 1 pair", "Tier 2 merge", "Two components squash together (8%), new Tier-2 component pops with 4% overshoot and 5 spark motes.", 260, "back-out", False, "bench sprite + VFX", "No interrupt; final component fixed at end.", "Components swap instantly to Tier 2 + '+Tier 2' label.", "SFX-BENCH-005", "HAP-002", "P1"),
    ("ANM-BENCH-006", "Tier 2-3 pair", "Tier 3 or 4 merge", "Step-2 safety-gold pop: components collapse 300 ms, 6 spark motes and 2 gear flecks, 3% overshoot.", 320, "back-out", False, "bench sprite + VFX", "No interrupt; final component fixed.", "Instant new-tier sprite + gold badge.", "SFX-BENCH-006", "HAP-002", "P1"),
    ("ANM-BENCH-007", "Tier 4 pair", "Tier 5 merge", "Step-3 copper-orange burst: 12 sparks and wire curl, 4 px local bounce.", 360, "back-out", False, "bench sprite + VFX", "No interrupt; final component fixed.", "Instant Tier-5 sprite + 'Chain peak' badge.", "SFX-BENCH-008", "HAP-002", "P1"),
    ("ANM-BENCH-008", "Tier 5 pair", "Tier 6 merge", "Step-4 coral burst: 18 sparks, 1.12 scale, 220 ms local impulse; 150 ms quiet dip precedes impact.", 420, "back-out", False, "bench sprite + VFX + subtle camera", "No interrupt; final component fixed.", "Instant Tier-6 sprite + coral starburst card.", "SFX-BENCH-009", "HAP-003", "P1"),
    ("ANM-BENCH-009", "Assembled component", "Component delivered to Build Order card", "Component rolls 240 ms to the Build Order card icon and shrinks into it; workshop preview then blooms.", 240, "ease-in", False, "bench sprite + UI + VFX", "Final state fixed after flight.", "Component disappears; Build Order card check appears.", "SFX-BENCH-010", "HAP-004", "P1"),
    ("ANM-BENCH-010", "Returned component", "Component returned to hopper", "Component arcs to its Scrap Hopper over 180 ms with a dust puff.", 180, "ease-in", False, "bench sprite + VFX", "Final state fixed.", "Component disappears + 'Returned' label.", "SFX-BENCH-011", "N/A", "P2"),
    ("ANM-BENCH-011", "Parts Tray component", "Store or retrieve component", "Component slides 160 ms between bench cell and tray slot, settles with 3% squash.", 160, "ease-out", False, "bench sprite", "Final state fixed.", "Instant slot swap + outline.", "SFX-BENCH-012", "HAP-001", "P2"),
    ("ANM-BENCH-012", "Component/cell on invalid drop", "Invalid drop", "Component returns to origin and wiggles 4 px, two cycles; lineage/tier icons shown near target.", 180, "ease-in-out", False, "bench sprite + UI", "Next input interrupts.", "Component at origin + 'No match' icon and text.", "SFX-BENCH-004", "N/A", "P1"),
    ("ANM-BENCH-013", "Workshop preview component", "Build Order assembled", "Assembled robot piece drops into the chapter preview and settles in 300 ms with a warm amber flash (no white).", 300, "back-out", False, "Workshop preview + VFX", "Multiple orders queue one at a time.", "Preview piece appears at final position + label.", "SFX-UI-010", "HAP-004", "P1"),
    ("ANM-BENCH-014", "Workshop preview / Factory Gate", "Final Build Order assembled", "Factory Gate lamps warm up across the preview while Start Run pulses once at 800 ms.", 600, "ease-out", False, "Workshop preview + UI + Light2D", "Final state fixed.", "Static 'Factory Gate Open' card + lit Start Run.", "SFX-RUN-001", "HAP-005", "P1"),
    ("ANM-BENCH-015", "Hint highlight", "Echo Hint shown on bench", "Warm amber outline + bolt arrow draws to the target hopper/component/Build Order card; gentle 3-pulse loop.", 600, "ease-in-out", True, "UI + bench", "Bench change immediately clears.", "Static arrow + text; no pulse.", "SFX-UI-013", "HAP-001", "P2"),
    ("ANM-BENCH-016", "Bench components during Bench Tidy", "Bench Tidy confirmed", "Loose components fade and drift toward their hoppers across the bench and tray in 500 ms.", 500, "ease-in-out", False, "bench sprite + UI", "Skip shows empty bench at once.", "Instant empty bench + toast.", "SFX-BENCH-014", "HAP-001", "P2"),
]
for row in bench_anims:
    add_anim(*row)

for ch in LEVELS["chapters"]:
    num = int(ch["id"].split("-")[1])
    add_anim(f"ANM-SET-{num:03d}", f"Workshop preview {ch['id']} {ch['title']}", f"Build Orders {ch['orders'][0]['order']}..{ch['orders'][-1]['order']} assembled",
             f"Chapter preview for {ch['title']} advances from Quiet Bay to Waking to Buzzing as its {len(ch['orders'])} Build Orders bring their robot friends and station changes to life.", 600, "ease-out", False, "Workshop preview + VFX",
             "Final state fixed; Bench Tidy does not reset it.", "Static stage art + Build Order count text.", "SFX-UI-010", "HAP-004", "P2")

# ---- Factory Run anims (001..014) -------------------------------------------
run_anims = [
    ("ANM-RUN-001", "Factory wing entry", "Start Run / Free Roam", "Open Factory Gate fills the screen and parts into the 4-layer wing; Rivet walks onto the lane as camera settles.", 900, "ease-in-out", False, "camera + wing layers + Rivet", "Skip after first view cuts to lane at 300 ms.", "Static restored-wing card 400 ms then cut to run lane.", "SFX-RUN-001", "HAP-005", "P1"),
    ("ANM-RUN-002", "Rivet walk", "Walk along lane", "Rivet walks at 340 px/s reference with a 6-frame gentle waddle loop; wrench tail sways.", 600, "linear", True, "wing sprite + sparks", "Retarget to new node cleanly.", "Rivet slides between approach points; no waddle loop or trail.", "SFX-RUN-002", "N/A", "P2"),
    ("ANM-RUN-003", "Repair Node marker", "Idle/available", "Warm amber ring pulses softly (1.6 s loop) around the node's ability sigil (for example wrench, wing, dish, lamp, note, magnet or shield glyph).", 1600, "ease-in-out", True, "wing + VFX", "Interact pauses loop; solve stops it.", "Static ring + ability icon + label.", "N/A", "N/A", "P2"),
    ("ANM-RUN-004", "Repair Node", "Interact / ability chosen", "Ring tightens, 5 spark motes rise and Rivet turns toward the node; 300 ms. On a correct ability, the wing effect begins immediately after.", 300, "ease-out", False, "wing + VFX + Rivet", "Skip to outcome.", "Static glow + ability label.", "SFX-RUN-003", "HAP-001", "P1"),
    ("ANM-RUN-005", "Wing change (small)", "Node outcome (lever, valve, lamp, glyph, small repair)", "Target object changes state with a warm 400 ms bloom and 8 spark motes.", 400, "ease-out", False, "wing + VFX", "Final state fixed after node.", "Instant before/after swap + label.", "SFX-RUN-004", "HAP-002", "P1"),
    ("ANM-RUN-006", "Dialogue card", "Story beat shown/advance", "Card rises 24 px; text fades in in two lines; Continue/Skip visible; 240 ms.", 240, "ease-out", False, "UI + character portrait", "Advance reveals second line; Skip closes card.", "Instant card + text; no rise.", "SFX-RUN-005", "N/A", "P2"),
    ("ANM-RUN-007", "Memory Fragment viewer", "Final node of CH-03/05/07/09 (or CH-10 in wrap)", "Memory shard opens into a warm frame; memory card fades in; spark motes settle; 600 ms open.", 600, "ease-out", False, "UI + VFX + camera", "Skip opens final card immediately.", "Static memory card + caption; no motes/open animation.", "SFX-RUN-006", "HAP-005", "P2"),
    ("ANM-RUN-008", "Wing change (major)", "Major node outcome (catwalk rebuilt, conveyor restarted, resonance locks open, rubble cleared, spark field bridged, shutter lifted, core linked)", "Large authored wing change: catwalk welds, conveyor rolls, lights bloom, rubble clears, shield spans or shutter lifts over 600-900 ms.", 800, "ease-in-out", False, "wing + overlay + VFX + Light2D", "Final wing state fixed.", "Instant restored overlay + title label.", "SFX-RUN-004", "HAP-002", "P1"),
    ("ANM-RUN-009", "Wing restored", "All nodes solved", "Wing overlay brightens, foreground motes lift and the restored landmark settles; 1200 ms.", 1200, "ease-out", False, "wing + overlay + VFX + music", "Gear iris to result after 500 ms minimum.", "Static restored overlay + 'Wing Restored' card.", "SFX-RUN-007", "HAP-005", "P1"),
    ("ANM-RUN-010", "Final choice cards", "CH-10 final node", "Two equal-weight cards (FREE / OFF) rise together over the held MOTHER lens; neither is pre-highlighted.", 800, "ease-out", False, "UI + wing hold + VFX", "Choice cannot be cancelled; pause disabled here.", "Static side-by-side cards; no rise.", "SFX-RUN-006", "N/A", "P1"),
    ("ANM-RUN-011", "Chosen ending card", "FREE or OFF confirmed", "Chosen card seals with a warm cream frame; core light widens; other card dims gently 300 ms after.", 500, "ease-out", False, "UI + VFX", "Irreversible; transitions to epilogue.", "Static chosen-card outline + 'Ending chosen'.", "SFX-RUN-009", "HAP-006", "P1"),
    ("ANM-RUN-012", "Free Roam entry", "Free Roam selected in Workshop", "Wing lane fades in without Factory Gate preview; a small 'Free Roam' ribbon shows.", 600, "ease-out", False, "camera + wing layers", "Skip to lane.", "Instant wing lane + ribbon.", "SFX-RUN-012", "N/A", "P3"),
    ("ANM-RUN-013", "Dialogue card", "Skip pressed", "Card drops 16 px and fades out in 160 ms; outcome state applied.", 160, "ease-in", False, "UI", "Skip applies outcome instantly.", "Card disappears instantly.", "SFX-UI-002", "N/A", "P2"),
    ("ANM-RUN-014", "Wing title card", "Entering a new wing", "Wing title card appears for 1.2 s (wing name + chapter number, no spoiler) then drifts away.", 1200, "ease-out", False, "UI", "Tap dismisses after 400 ms.", "Static 600 ms title card.", "SFX-RUN-001", "N/A", "P3"),
]
for row in run_anims:
    add_anim(*row)

# ---- VFX / camera (9 + 4) ---------------------------------------------------
vfx_anims = [
    ("ANM-VFX-001", "Combo step 1", "First productive merge / small discovery", "5 teal #7CE8D8 sparks + gear-ring icon; 1.04 scale pulse; no shake.", 180, "ease-out", False, "VFX + bench sprite", "Next merge restarts.", "Static teal outline + '+1 tier' text.", "SFX-BENCH-005", "HAP-001", "P2"),
    ("ANM-VFX-002", "Combo step 2", "Tier 3-4 merge / chain step 2", "8 safety-gold #F7D774 sparks + 2 gear flecks; 1.07 scale; 1 px local lift.", 260, "ease-out", False, "VFX + bench sprite", "Next step retargets to step 3.", "Static gold badge + tier text.", "SFX-BENCH-006", "HAP-002", "P2"),
    ("ANM-VFX-003", "Combo step 3", "Tier 5 merge / chain peak", "12 copper-orange #F5A65B sparks + wire curl; 1.10 scale; 2 px bounce.", 340, "back-out", False, "VFX + bench sprite", "Next step retargets to step 4.", "Static copper frame + 'Chain peak' badge.", "SFX-BENCH-008", "HAP-002", "P2"),
    ("ANM-VFX-004", "Combo step 4", "Tier 6 merge / robot assembly", "18 coral #F27C6A sparks + 3 brass gear stars; 1.12 scale; 2 px impulse; 150 ms quiet dip precedes.", 420, "back-out", False, "VFX + bench sprite", "Calm beat follows; no back-to-back step 5.", "Static coral card + starburst icon.", "SFX-BENCH-009", "HAP-003", "P2"),
    ("ANM-VFX-005", "Combo step 5", "Factory Gate / major factory change / station restore", "24 rose-pink #E86AA8 sparks + riveted seal; 1.16 focus card; 300 ms zoom <=4%.", 600, "ease-out", False, "VFX + UI + camera", "Calm beat follows; step 6 never follows immediately.", "Static rose title card + seal.", "SFX-UI-010", "HAP-005", "P2"),
    ("ANM-VFX-006", "Combo step 6", "All stations restored / ending epilogue", "32 electric-violet #9B7BFF sparks + stardust ribbon; 1.20 focus card; 400 ms zoom <=6%; 4 px impulse max.", 800, "ease-out", False, "VFX + UI + camera", "Finale only; no immediate repeat.", "Static violet-gold seal card.", "SFX-UI-012", "HAP-006", "P2"),
    ("ANM-VFX-007", "Spark and gear-star celebration", "Shift Report / celebration", "Cream sparks and brass gear stars drift down 1.2 s and settle; pooled max 80 particles.", 1200, "ease-out", False, "VFX", "New celebration clears pool.", "No falling particles; static seal card.", "N/A", "N/A", "P3"),
    ("ANM-VFX-008", "Local gear-ring impulse", "Tier 6 / milestone", "Local 2-4 px camera impulse, max 3 cycles over 180-300 ms; reduced motion removes it.", 300, "ease-out", False, "camera", "New impulse overrides; capped at 4 px.", "No impulse.", "N/A", "N/A", "P3"),
    ("ANM-VFX-009", "Quiet-dip swell", "150-300 ms before step 4-6 payoff", "Music/SFX duck and local workshop shimmer dims 12% then opens into the hit; no flash.", 250, "ease-in-out", False, "audio + VFX", "Payoff always follows; skip ends dip at once.", "No shimmer; audio duck only.", "N/A", "N/A", "P2"),
]
for row in vfx_anims:
    add_anim(*row)

add_anim("ANM-CAM-001", "Run camera", "Rivet walks", "Gentle horizontal follow keeps Rivet at 38% screen x; max speed 120 px/s.", 400, "ease-in-out", False, "camera", "Node focus overrides follow.", "Static per-node framing.", "N/A", "N/A", "P3")
add_anim("ANM-CAM-002", "Run camera", "Node focus", "Gentle 4% zoom toward node over 500 ms.", 500, "ease-in-out", False, "camera", "New node retargets.", "No zoom; static framing.", "N/A", "N/A", "P3")
add_anim("ANM-CAM-003", "Run camera", "Wing restored / Memory Fragment", "Slow 6% pullback to reveal restored wing, 800 ms.", 800, "ease-out", False, "camera", "Gear iris begins after 500 ms.", "No pullback; static restored frame.", "N/A", "N/A", "P3")
add_anim("ANM-CAM-004", "Run camera", "Reduced motion enabled", "Fixed orthographic framing per node with 0 parallax and no zoom/shake; camera cuts only.", 0, "none", False, "camera", "Instant framing changes.", "This is the reduced-motion path.", "N/A", "N/A", "P2")

# ---- Ambient layers (4 Workshop + 5 wings x 4 = 24) -------------------------
workshop_layers = [
    ("far", "slow dust-mote drift and quiet lamp shadows across the far factory hall below, 24 s loop, 0.15 parallax"),
    ("mid", "tiny warm lamp glimmers and soft gear silhouettes along the Workshop cutaway, 14 s loop, 0.40 parallax"),
    ("near", "gentle copper lamp shimmer and drifting tiny bolt mobiles, 10 s loop, 0.80 parallax"),
    ("foreground", "translucent spark arcs and tiny brass gears drifting at the corners, 12 s loop, 1.20 parallax, opacity 60%"),
]
for i, (key, desc) in enumerate(workshop_layers, start=1):
    add_anim(f"ANM-AMB-{i:03d}", f"Workshop {key} layer", "Workshop idle", f"Ambient loop: {desc}.", {"far": 24000, "mid": 14000, "near": 10000, "foreground": 12000}[key], "linear", True, "1 Workshop layer + particles", "Paused on popup/pause; disabled under reduced motion.", "Static layer; no drift, no motes.", "N/A", "N/A", "P3")
amb_desc = {
    "WLD-01": ["soft conveyor-belt silhouettes gliding and warm ceiling lamps, 18 s loop", "hanging robot arms and tiny servo shimmers swaying, 14 s loop", "floor markings passing and drifting spark motes, 10 s loop", "safety-yellow rail tips and drifting brass gears at corners, 12 s loop, opacity 65%"],
    "WLD-02": ["distant glass beakers shimmering and soft glow motes, 22 s loop", "laboratory lamps pulsing and slow floating glyph dust, 14 s loop", "lamp stems breathing and glow motes drifting, 10 s loop", "drifting glass reflections and tiny spark motes at edges, 16 s loop, opacity 60%"],
    "WLD-03": ["slow steam ribbons drifting across tunnel arches, 20 s loop", "pipe-valve glints and gentle lamp sway, 14 s loop", "soft steam wisps and drifting bolt crumbs, 11 s loop", "steam ribbons and spark motes at corners, 12 s loop, opacity 60%"],
    "WLD-04": ["tower lights blinking gently and slow data motes, 24 s loop", "cyan console glimmers and soft cable sway, 13 s loop", "platform glints and floating brass motes, 12 s loop", "thin light ribbons and tiny gears at edges, 14 s loop, opacity 60%"],
    "WLD-05": ["MOTHER's slow breathing glow and drifting warm motes, 20 s loop", "core pulse and memory-shelf glimmers, 12 s loop", "warm spark motes rising and light threads swaying, 10 s loop", "slow amber sparks and motes drifting in the corners, 12 s loop, opacity 60%"],
}
ai = 5
for wid in ["WLD-01", "WLD-02", "WLD-03", "WLD-04", "WLD-05"]:
    for li, layer in enumerate(["far", "mid", "near", "foreground"]):
        add_anim(f"ANM-AMB-{ai:03d}", f"{wid} {layer} layer", "Wing idle", f"Ambient loop for {wid} {layer}: {amb_desc[wid][li]}; parallax {[0.15, 0.40, 0.80, 1.20][li]}.",
                 [20000, 14200, 11000, 13200][li], "linear", True, "1 wing layer + particles", "Paused on pause/popup; disabled under reduced motion; stops on wing unload.", "Static layer; no drift, no motes.", "N/A", "N/A", "P3")
        ai += 1
assert ai == 25, ai

# ---- Tutorial / end (4 + 5) -------------------------------------------------
add_anim("ANM-TUT-001", "Tutorial hand", "Step asks for a tap (hopper, Start Run, node, medallion)", "Stylized hand icon taps target twice with a 16 px arc and spark ripple.", 800, "ease-in-out", True, "UI overlay", "Any valid input advances/dismisses.", "Static arrow + highlighted target + text.", "N/A", "N/A", "P2")
add_anim("ANM-TUT-002", "Tutorial hand", "Step asks for drag (merge, Assemble)", "Hand picks a component, draws a dotted path to the match, target ring pulses.", 1200, "ease-in-out", True, "UI overlay + bench", "Any valid input advances/dismisses.", "Static arrow + outlined source/target.", "N/A", "N/A", "P2")
add_anim("ANM-TUT-003", "Tutorial highlight", "Step highlights UI", "Soft amber outline box draws around target, 300 ms, while rest dims 15%.", 300, "ease-out", False, "UI overlay", "Step change moves highlight.", "Static outline; no dim animation.", "N/A", "N/A", "P2")
add_anim("ANM-TUT-004", "Tutorial nudge", "Wrong input during tutorial", "Target pulses twice and a short repeat-hint line appears; no wiggle, no error sound.", 600, "ease-in-out", False, "UI overlay", "Correct input dismisses.", "Static repeat-hint text + outline.", "N/A", "N/A", "P3")

add_anim("ANM-END-001", "Shift Report wrap card", "Final node completed (non-finale)", "Report card rises 24 px and fades in; title, GR rows and next-chapter preview settle.", 600, "ease-out", False, "UI + VFX", "Skip count-up at 400 ms; final totals still shown.", "Static report card with final numbers.", "SFX-UI-012", "HAP-005", "P2")
add_anim("ANM-END-002", "Golden Bolt stamp", "actions <= golden_bolt_actions at Shift Report", "Stamp presses onto report card with 1.08 squash, coral-amber bolt seal and +5 GR entry; 300 ms.", 300, "back-out", False, "UI + VFX", "Final stamp fixed.", "Static 'Golden Bolt (+5 GR)' badge.", "SFX-UI-012", "HAP-003", "P2")
add_anim("ANM-END-003", "Robot Card slot / next chapter", "Shift Report continues", "Robot Card slides onto the Workshop shelf and the next Work Board card glows; 400 ms.", 400, "back-out", False, "UI + VFX", "Final state fixed.", "Static Robot Card + 'New chapter unlocked'.", "SFX-UI-014", "HAP-005", "P2")
add_anim("ANM-END-004", "Ending card", "Epilogue complete", "Ending card fades in with chosen art, title, dedication line and warm violet-gold sparks at edges; 6 s skippable.", 6000, "ease-out", False, "UI + VFX + music", "Skip immediately shows final card; Continue -> credits.", "Static ending card + dedication; no sparks.", "MUS-024/MUS-025", "HAP-006", "P1")
add_anim("ANM-END-005", "Credits roll", "Continue from ending/report", "Credits scroll upward 120 s with sections; input accelerates x4; exits to Workshop/menu.", 120000, "linear", False, "UI", "Skip button exits at once.", "Credits paginate instead of scrolling; static pages.", "MUS-026", "N/A", "P3")

# ---- Character sheets (108 = 12 x 9) ----------------------------------------
POSES = [
    ("Idle", "Idle loop", "Gentle hovering/bobbing idle with one lens blink and the character's signature micro-action; loops.", "Loops seamlessly; 6 frames; last frame matches first pose.", True),
    ("Enter", "Appear/enter", "Hops, rolls or hovers into frame along a gentle arc, settles on the mark and looks toward Rivet; one-shot.", "Ends in idle pose; 6 frames.", False),
    ("React happy", "React happy", "Lens eyes brighten, warm smile or arm wiggle, small happy bounce; one-shot.", "Holds a soft happy pose; 6 frames.", False),
    ("React soft sad", "React soft sad", "Lens eyes lower gently, small droop or shy tuck, comforting not melodramatic; one-shot.", "Holds a gentle thoughtful pose; 6 frames.", False),
    ("Celebrate", "Celebrate", "Small joyful loop, spin or bounce with warm sparks and lifted arms/wings; one-shot.", "Ends on a proud open pose; 6 frames.", False),
    ("Hint point", "Hint point", "Turns slightly and gestures toward a helpful direction with an arm, wing, dish or lamp; one-shot.", "Holds pointing pose; 6 frames.", False),
    ("Surprised", "Surprised", "Lens eyes widen, antenna springs up, small lean or hop back; one-shot.", "Holds surprised pose; 6 frames.", False),
    ("Thank you", "Thank you", "Warm bow, nod or glow with a small smile; one-shot.", "Holds warm pose; 6 frames.", False),
    ("Exit", "Exit/disappear", "Turns and rolls, hops or hovers out of frame or fades into soft sparks; one-shot.", "Final frame fully outside frame; 6 frames.", False),
]
SHEET_SPEC = "1536x1024 px transparent PNG, 3 columns x 2 rows of 512x512 px cells = 6 frames, left-to-right then top-to-bottom, 8% cell margin, consistent scale and floor line, separate soft shadow per cell, no background"
ch_i = 1
for char_id, name in CHARACTERS:
    identity = CHAR_IDENTITY[char_id]
    for pose_name, trigger, motion, ending, loop in POSES:
        aid = f"ANM-CHAR-{ch_i:03d}"
        desc = f"{name} — {pose_name}: {motion} Character identity: {identity} Sheet spec: {SHEET_SPEC}. Frame layout: frames 1-3 top row, frames 4-6 bottom row; {ending}"
        add_anim(aid, f"{name} — {pose_name}", trigger, desc, 0, "per-frame 12 fps", loop, "sprite sheet",
                 "One-shot poses return to Idle at end; Idle loops; any new trigger restarts cleanly.",
                 "Static portrait card (AST-CHAR-*) or single static pose; no frame loop; dialogue text carries meaning.",
                 f"SFX-CHAR-{int(char_id.split('-')[1]):03d}", "HAP-005" if pose_name == "Celebrate" else "N/A",
                 "P1" if pose_name in {"Idle", "Enter", "React happy", "Thank you"} else "P2", generated=True, sheet_spec=SHEET_SPEC)
        ch_i += 1
assert ch_i == 109, ch_i

# ---------------------------------------------------------------------------
# SFX (65 bases, 126 variants)
# ---------------------------------------------------------------------------
SFX: list[dict] = []


def add_sfx(sid: str, target: str, action: str, desc: str, variants: int, length_ms: int, pitch: str, priority: str, mix: str, substitute: str) -> None:
    SFX.append({"id": sid, "target": target, "action": action, "desc": desc, "variants": variants, "length_ms": length_ms,
                "pitch": pitch, "priority": priority, "mix": mix, "substitute": substitute})


def rows(prefix: str, target: str, items: list[tuple], mix: str) -> None:
    for i, (action, desc, variants, length_ms, pitch, priority, substitute) in enumerate(items, start=1):
        add_sfx(f"{prefix}-{i:03d}", target, action, desc, variants, length_ms, pitch, priority, mix, substitute)


rows("SFX-UI", "UI buttons & panels", [
    ("Button tap", "Soft felt-and-enamel button tick with a tiny brass tap, warm and dry.", 3, 120, "G4-A4, +-3%", "P1", "Pressed sprite travel + focus/selected state."),
    ("Back / close", "Soft downward gear click, gentle and short.", 2, 160, "E4-F4, +-3%", "P1", "Screen/popup closes or returns; focus ring moves."),
    ("Toggle on/off", "Small brass toggle click with a two-note up (on) or down (off) blip.", 2, 150, "C5/E5, +-2%", "P2", "Toggle knob moves; check/circle icon changes."),
    ("Tab / ability cycle", "Soft card slide with tiny gear tick.", 2, 150, "D5, +-3%", "P2", "Selected tab ribbon/check or ability medallion ring + name label."),
    ("Popup/panel open", "Soft card unfold with warm chime.", 2, 220, "A4-C5, +-2%", "P2", "Panel rises/fades in; focus moves inside."),
    ("Popup/panel close", "Soft card fold with low tick.", 2, 180, "E4, +-3%", "P2", "Panel closes; focus returns."),
    ("Locked tap", "Muted brass-lock jiggle, friendly not buzzy.", 2, 200, "F3-F#3, +-2%", "P2", "Lock wiggle + unlock-condition tooltip."),
    ("Gentle error", "Soft muted double tap, no buzzer, no harsh pitch.", 2, 180, "C4-D4, +-2%", "P1", "Gentle wiggle + text explanation; component at origin."),
    ("Undo", "Soft reverse ratchet swish with a small tick.", 2, 180, "D4-C4, +-2%", "P2", "Bench state reverses + 'Undone' label."),
    ("Gears gain", "Warm gear-and-chime clink, short, no slot-machine or cash-register character.", 3, 320, "A4-C5-E5, +-2%", "P1", "GR chip count-up + '+2 GR' text and seal."),
    ("Gears spend", "Soft gear set-down with descending two-note blip; pleasant, no regret tone.", 2, 260, "G4-E4, +-2%", "P2", "GR chip decreases + cost line on card."),
    ("Reward claim stamp", "Warm brass stamp thump with a tiny rising chime.", 2, 300, "E5-G5, +-2%", "P2", "Seal/stamp animation + exact reward text."),
    ("Echo Hint chime", "Soft two-note celesta-and-bulb chime, helpful and quiet.", 2, 320, "C5-G5, +-1%", "P2", "Amber outline, arrow and hint text."),
    ("Chapter unlock", "Warm rising three-note celesta chime with gear unfurl.", 1, 650, "C5-E5-G5", "P2", "Brass lock opens, next chapter card glows + text."),
    ("Hold confirm complete", "Rising soft glass tone ending in a warm click; no alarm.", 1, 450, "D5-A5", "P2", "Ring fills + check mark."),
    ("Tutorial step advance", "Tiny spark-and-celesta confirm blip.", 2, 160, "E5, +-2%", "P3", "Step advances visually; text updates."),
], "UI")

rows("SFX-BENCH", "Assembly Bench & Build Orders", [
    ("Scrap Hopper spawn", "Light hopper rattle and soft metal pop as a Tier-1 component appears.", 4, 160, "C5, +-4%", "P1", "Component pops into first free cell; hopper sparks."),
    ("Component pick up", "Soft felt-and-metal lift tick.", 3, 100, "D5, +-4%", "P2", "Component lifts 6 px, shadow grows."),
    ("Drop on empty cell", "Muted enamel bench tile set-down.", 3, 120, "A4, +-4%", "P2", "Component lands with 3% squash settle."),
    ("Invalid drop", "Soft muted double tap, never harsh.", 2, 160, "C4-D4, +-2%", "P2", "Component returns + 4 px wiggle + 'No match' icons."),
    ("Merge to Tier 2", "Cheerful gear-and-celesta pop with rising pentatonic C5 note.", 3, 220, "C5, +-2%", "P1", "Tier-2 pop + teal sparks + '+Tier 2'."),
    ("Merge to Tier 3", "Brighter pop with D5 when chain step 2, tiny sparkle tail.", 3, 250, "D5/C5, +-2%", "P1", "Gold pop + 2 gear flecks + tier label."),
    ("Merge to Tier 4", "Richer pop with D5 and warm marimba note.", 3, 280, "D5, +-2%", "P1", "Gold burst + tier-4 label."),
    ("Merge to Tier 5", "Big warm pop with E5 (or D5 if chain step <3), wire-swish.", 3, 330, "E5/D5, +-2%", "P1", "Copper burst + wire curl + 'Chain peak' if step 3."),
    ("Merge to Tier 6", "Full warm chord-pop on G5 with brass-star shimmer; quiet dip precedes.", 2, 480, "G5, +-1%", "P1", "Coral burst + Tier-6 starburst card."),
    ("Build Order assembled", "Crisp wrench-snap plus brass chime on G5, then workshop-bloom shimmer.", 3, 420, "G5, +-2%", "P1", "Component rolls to Build Order card, robot friend appears, +2 GR count-up."),
    ("Return to hopper", "Soft descending gear swoosh to a small hopper closing.", 2, 220, "A4-F#4, +-2%", "P2", "Component arcs to hopper; cell frees; 'Returned' label."),
    ("Parts Tray store", "Short felt-latch and soft metal slide.", 2, 180, "D5, +-2%", "P2", "Component slides into tray slot."),
    ("Parts Tray retrieve", "Short metal lift and soft latch click.", 2, 180, "E5, +-2%", "P2", "Component slides from tray to bench."),
    ("Bench Tidy", "Soft sweep with a gentle final chime.", 1, 520, "C5-E5", "P2", "Components drift away; 'Bench tidied — progress kept' toast."),
], "SFX")

rows("SFX-RUN", "Factory wing & robot abilities", [
    ("Run entry", "Warm gate whoosh with a soft three-note wing chime.", 1, 900, "per zone", "P1", "Camera push through Factory Gate; wing title card."),
    ("Rivet walk", "Soft servo whir and tiny gear ticks, quiet.", 3, 180, "low-mid, +-4%", "P3", "Rivet walk loop; no gameplay depends on sound."),
    ("Repair Node discover", "Soft bell-tap with brassy shimmer on C5.", 2, 260, "C5-D5, +-2%", "P2", "Node glow + ability label + Rivet turns."),
    ("Ability world change", "Wing-specific layered sound (weld clank, conveyor roll, machine wake, lamp bloom, resonance chime, magnet hum, drill rumble, shield hum, shutter lift, signal link) with warm chime; D5/E5.", 2, 600, "D5-E5, +-2%", "P1", "Visible wing change + before/after label."),
    ("Dialogue blip", "Gentle non-verbal servo/chime blip per character voice colour; no intelligible speech.", 3, 140, "per character, +-3%", "P2", "Dialogue card advances/reveals line; captions carry text."),
    ("Memory Fragment opens", "Warm chime swell with soft minor-to-major phrase and spark dust.", 2, 900, "A4-C#5-E5", "P1", "Shard frame opens; memory card and caption appear."),
    ("Wing restored", "Lush warm chord swell with wing signature instrument phrase and shimmer.", 1, 1600, "per zone", "P1", "Restored overlay + 'Wing Restored' title."),
    ("Factory Gate opens", "Soft latch clack then warm rising brass tone, 200 ms quiet dip before chord.", 1, 900, "G4-D5", "P1", "Gate opens; camera push begins; Factory Gate glow."),
    ("Final choice FREE", "Warm three-note rising phrase with sunrise chime, hopeful and equal to OFF.", 1, 1200, "C5-E5-G5", "P1", "Chosen card seals; core light widens; text 'Ending chosen'."),
    ("Final choice OFF", "Warm three-note open-lamp phrase with gentle quiet chime, hopeful and equal in volume and brightness to FREE.", 1, 1200, "C5-G5-D6", "P1", "Chosen card seals; core light widens; text 'Ending chosen'."),
    ("Epilogue settle", "Soft final chime and warm settle.", 1, 900, "A4-E5-A5", "P2", "Dedication line appears; Continue button focuses."),
    ("Free Roam entry", "Light gear click and gentle two-note chime.", 1, 500, "E5-G5", "P3", "'Free Roam' ribbon appears on wing lane."),
], "SFX")

rows("SFX-WORKSHOP", "Rivet's Workshop", [
    ("Station restored", "Warm wrench-and-lamp flourish with soft chord; 2 variants for small/large stations.", 2, 900, "C5-G5-C6, +-2%", "P2", "Station art changes + light bloom + effect text."),
    ("Workshop chime", "Two-note celesta chime used when entering Workshop or opening the Lucky Shelf.", 2, 700, "F4-A4, +-1%", "P3", "Workshop lamps warm; shelf glows."),
    ("Memory Alcove hum", "Soft screen-and-chime hum start.", 1, 800, "low hum", "P3", "Memory Alcove glow + motes drift."),
    ("Keepsake bought", "Gentle shelf chime and brass settle.", 2, 600, "E5-A5, +-2%", "P2", "Keepsake rises onto shelf + vignette card."),
    ("Chapter card selected", "Soft card flip and felt tick.", 2, 220, "D5, +-2%", "P3", "Card flips/tilts + wing preview shows."),
], "SFX")

char_sfx = [
    ("Rivet", "bright two-tone servo chirp", 2, 320, "D4-F#4"), ("Sprocket", "quick worried beep-boop", 2, 240, "G4-B4"),
    ("MOTHER", "low harmonic chime with soft ticking", 2, 900, "D2-F#2"), ("Patch", "tape-and-rivet giggle", 2, 300, "E5-G5"),
    ("Skylark", "nervous whistle-beep", 2, 340, "A4-C5"), ("Echo", "friendly echo beep-boop", 2, 420, "C4-E4-G4"),
    ("Glow", "soft rising lamp hum", 2, 460, "F3-A3"), ("Hum", "warm gramophone hum", 2, 520, "C5-E5-G5"),
    ("Tug", "low friendly honk", 2, 420, "A3-C4"), ("Grit", "stubborn little drill-rattle", 2, 320, "G5-B5"),
    ("Bumper", "gentle warning hum", 2, 500, "E5-A5"), ("Lift", "rising three-note creak-chime", 2, 620, "D3-F#3"),
]
for i, (name, desc, variants, length_ms, pitch) in enumerate(char_sfx, start=1):
    add_sfx(f"SFX-CHAR-{i:03d}", name, "Signature voice", f"{desc.capitalize()}, original non-verbal character sound.", variants, length_ms, pitch, "P3", "Characters", "Dialogue card shows character portrait + text; captions name the speaker.")

amb = [
    ("Rivet's Workshop ambience", "Quiet cozy workshop: soft lamp hum, tiny gear ticks, gentle servo purr.", 30000),
    ("Assembly Line ambience", "Soft rhythmic conveyor hum, distant friendly servo chirps, warm room tone.", 30000),
    ("Abandoned Laboratories ambience", "Gentle glass resonance, slow bubbling beakers, quiet lamp buzz.", 30000),
    ("Maintenance Tunnels ambience", "Soft pipe hum, slow steam sighs, distant clanks with wide gentle reverb.", 30000),
    ("MOTHER's Tower ambience", "High quiet air, soft data ticks, slow harmonic pulse.", 30000),
    ("Core Chamber ambience", "Very low gentle mechanical heartbeat hum, slow warm chord swell, quiet room tone.", 30000),
]
for i, (name, desc, length_ms) in enumerate(amb, start=1):
    add_sfx(f"SFX-AMB-{i:03d}", name, "Loop", desc, 1, length_ms, "fixed", "P3", "SFX (ambient)", "Animated light/sparks/gently moving machines show the environment is alive; no info depends on ambience.")

# ---------------------------------------------------------------------------
# Music (MUS-001..027)
# ---------------------------------------------------------------------------
MUSIC: list[dict] = []


def add_music(mid: str, name: str, when: str, mood: str, bpm: int, key: str, length_ms: int, loop: str, fade: str) -> None:
    MUSIC.append({"id": mid, "name": name, "when": when, "mood": mood, "bpm": bpm, "key": key, "length_ms": length_ms, "loop": loop, "fade": fade})


add_music("MUS-001", "The Robots Nobody Wanted", "Main menu", "Curious, warm, gently hopeful", 88, "C major", 96000, "loop 0-96000 ms", "in 800 / out 600 ms")
add_music("MUS-002", "Rivet's Workshop", "Rivet's Workshop hub", "Cozy, hopeful, quietly alive", 80, "F major", 96000, "loop 0-96000 ms", "in 800 / out 600 ms")
board_specs = [
    ("The Smallest Spark", "CH-01 bench", "Tender, curious, first-morning warmth", 84, "C major"),
    ("The Quiet Assembly Line", "CH-02 bench", "Bright, nimble, rhythmic workshop", 96, "D major"),
    ("The Conveyor's Song", "CH-03 bench", "Relaxed, lilting, gentle bells", 92, "G major"),
    ("Light in the Lab", "CH-04 bench", "Warm, unhurried, glass and glow", 88, "F major"),
    ("The Lab's Last Song", "CH-05 bench", "Rising, cheerful, sparkling", 94, "C major"),
    ("Tug of the Tunnels", "CH-06 bench", "Steady, cozy, rolling rhythm", 90, "A major"),
    ("The Clogged Heart", "CH-07 bench", "Playful, determined, chugging", 100, "D minor"),
    ("The Tower's Spark", "CH-08 bench", "Clear, calm, gently luminous", 82, "E minor"),
    ("The Tower's Lift", "CH-09 bench", "Building, confident, ceremonial", 96, "C major"),
    ("The Core of MOTHER", "CH-10 bench", "Reflective, spacious, quietly grand", 76, "C major"),
]
for i, (name, when, mood, bpm, key) in enumerate(board_specs, start=3):
    add_music(f"MUS-{i:03d}", name, when, mood, bpm, key, 96000, "loop 0-96000 ms", "in 600 / out 500 ms")
world_specs = [
    ("Belts and Morning", "The Quiet Assembly Line wing", "Sunny mechanical rhythm, playful motion", 96, "D major", "rhythmic hand percussion, marimba, upright bass, servo clicks"),
    ("Where the Glass Remembers", "The Abandoned Laboratories wing", "Shimmering wonder, gentle mystery", 84, "F major", "glass pads, celesta, tremolo strings, soft bubbling beakers"),
    ("Under the Floor", "The Maintenance Tunnels wing", "Steady courage, close and warm", 92, "A major", "low strings, bass clarinet, brushed metal percussion, soft steam hiss"),
    ("The Tower Listens", "MOTHER's Tower wing", "Quiet awe, tender tension", 76, "E minor", "synthetic choir pad, felt piano, pulsing bass, crystalline ticks"),
    ("A Question for MOTHER", "The Core Chamber wing", "Bittersweet reunion, vast tenderness", 68, "C major", "solo piano, warm strings, low choir pad, gentle mechanical heartbeat"),
]
for i, (name, when, mood, bpm, key, instr) in enumerate(world_specs, start=13):
    add_music(f"MUS-{i:03d}", name, when, f"{mood}. Wing instrumentation: {instr}", bpm, key, 110000, "loop 0-110000 ms", "in 1200 / out 900 ms")
memory_specs = [
    ("The First Spark", "Memory Fragment 01 (CH-03)", "Tender, reverent, warmly hopeful", 74, "D major", "music-box celesta, soft strings, warm pad, single deep bell"),
    ("The Perfection Protocol", "Memory Fragment 02 (CH-05)", "Wistful, luminous, gently uneasy", 78, "G major", "glass chimes, bass clarinet, soft piano, warm strings"),
    ("The Empty Line", "Memory Fragment 03 (CH-07)", "Bittersweet, steady, brave", 72, "A minor", "low strings, bass clarinet, soft piano, distant footstep pulse"),
    ("The Hidden Core", "Memory Fragment 04 (CH-09)", "Tender, luminous, loving", 70, "F major", "harp, celesta, glass pad, warm strings"),
    ("The Question", "Memory Fragment 05 (CH-10)", "Bittersweet, loving, resolved", 66, "C major", "solo piano, warm strings, celesta, soft low choir pad"),
]
for i, (name, when, mood, bpm, key, instr) in enumerate(memory_specs, start=18):
    add_music(f"MUS-{i:03d}", name, when, f"{mood}. Instrumentation: {instr}", bpm, key, 52000, "one-shot, resolved tail", "in 500 / out 900 ms")
add_music("MUS-023", "Shift Report", "Shift Report stinger (non-finale)", "Warm proud release, brief", 90, "C major", 14000, "one-shot, resolved tail", "in 100 / out 1200 ms")
add_music("MUS-024", "The Imperfect Dawn", "Ending FREE epilogue", "Sunlit, joyful, grateful, warm", 72, "C major", 68000, "one-shot, resolved tail", "in 400 / out 2200 ms")
add_music("MUS-025", "The Quiet Workshop", "Ending OFF epilogue", "Open-hearted, serene, quietly luminous", 72, "F major", 68000, "one-shot, resolved tail", "in 400 / out 2200 ms")
add_music("MUS-026", "The Robots Nobody Wanted (Credits)", "End credits", "Reflective, proud, gently celebratory", 84, "C major", 126000, "one-shot, resolved tail", "in 600 / out 2400 ms")
add_music("MUS-027", "Everybody's Workshop", "Post-game Workshop", "At-home warmth, quiet completion", 78, "F major", 96000, "loop 0-96000 ms", "in 1000 / out 800 ms")

# ---------------------------------------------------------------------------
# Haptics, fonts and source-only items
# ---------------------------------------------------------------------------
HAPTICS = [
    ("HAP-001", "Any button / component tick", "12 ms soft pulse", "Light", "Android, iOS (capability check); no-op on Windows", "Settings > Haptics toggle"),
    ("HAP-002", "Tier 2-5 merge / small ability change", "16 ms pulse + 8 ms pause + 16 ms pulse", "Medium", "Android, iOS; no-op on Windows", "Settings > Haptics toggle"),
    ("HAP-003", "Tier 6 merge / Golden Bolt stamp", "24 ms strong pulse + 12 ms soft follow-up", "Strong (capped at platform safe level)", "Android, iOS; no-op on Windows", "Settings > Haptics toggle"),
    ("HAP-004", "Build Order assembled / workshop bloom", "18 ms pulse + 10 ms soft tap", "Medium", "Android, iOS; no-op on Windows", "Settings > Haptics toggle"),
    ("HAP-005", "Shift Report / station restore / major factory change", "20 ms pulse + 14 ms pause + 24 ms pulse", "Medium-strong", "Android, iOS; no-op on Windows", "Settings > Haptics toggle"),
    ("HAP-006", "Final choice / ending / all-stations milestone", "28 ms warm pulse + 18 ms pause + 20 ms soft tail", "Strong (capped)", "Android, iOS; no-op on Windows", "Settings > Haptics toggle"),
]

FONTS = [
    ("AST-FONT-001", "Fraunces (display)", "Font", "SIL Open Font License 1.1 — https://fonts.google.com/specimen/Fraunces (record licence proof in licence register before build)", "Variable font / static weights 600, 700; Latin glyphs for English launch; fallback Georgia, serif", "Titles, chapter names, buttons, Shift Report numbers", "Source only — no prompt"),
    ("AST-FONT-002", "Atkinson Hyperlegible (body)", "Font", "SIL Open Font License 1.1 — https://fonts.google.com/specimen/Atkinson+Hyperlegible (record licence proof before build)", "Regular 400, Bold 700; Latin glyphs; fallback Verdana, sans-serif", "Body text, dialogue, captions, settings, component labels", "Source only — no prompt"),
]

SOURCE_ONLY = [
    ("AST-SHOT-001", "Store screenshot 01 — Workshop awakened", "Captured build screenshot", "Real build capture at 1920x1080; localized caption composited in layout tool; no generated prompt", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-SHOT-002", "Store screenshot 02 — Assembly Bench merging", "Captured build screenshot", "Real build capture at 1920x1080 showing Frame/Parts/Core lineages, a multi-part Build Order card and Workshop preview", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-SHOT-003", "Store screenshot 03 — Assembly Line ability node", "Captured build screenshot", "Real build capture at 1920x1080 of Patch using Patch-Up to rebuild a broken catwalk", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-SHOT-004", "Store screenshot 04 — Abandoned Labs and Memory Fragment", "Captured build screenshot", "Real build capture at 1920x1080 of Glow's Floodlight lighting the Labs and a Memory Fragment card", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-SHOT-005", "Store screenshot 05 — Tunnels Magnet Pull", "Captured build screenshot", "Real build capture at 1920x1080 of Tug's Magnet Pull moving a heavy scrap cart", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-SHOT-006", "Store screenshot 06 — Tower Magnetic Guard", "Captured build screenshot", "Real build capture at 1920x1080 of Bumper's Magnetic Guard carrying friends across a spark field", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-SHOT-007", "Store screenshot 07 — Final choice", "Captured build screenshot", "Real build capture at 1920x1080 of the FREE/OFF choice cards (premise-level reveal only)", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-SHOT-008", "Store screenshot 08 — Workshop restored", "Captured build screenshot", "Real build capture at 1920x1080 of all five stations restored and the Lucky Shelf", "1920x1080 PNG/JPEG per store", "Google Play / App Store / Steam listing", "Source only — capture from real build"),
    ("AST-VIDEO-001", "Launch trailer 30 s", "Captured/edited video", "Capture from real build; edit in an external tool; storyboard in release-legal.md; no generated prompt", "1920x1080 30 s MP4/H.264; subtitles for all on-screen text", "Store listing / press kit / social", "Source only — capture from real build"),
]
