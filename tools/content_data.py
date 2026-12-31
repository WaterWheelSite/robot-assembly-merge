#!/usr/bin/env python3
"""Single source of truth for Robot Assembly Merge content, chapters, abilities, chains and economy."""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
DATA = BASE / "data"
SCHEMA_VERSION = "robot-merge/1.0"

GRID = {"cols": 5, "rows": 6, "cells": 30, "parts_tray_base": 3, "tier_max": 6}

ABILITIES = [
    {"id": "ABL-01", "name": "Patch-Up", "robot": "Patch", "chapter": "CH-01", "effect": "Rebuilds broken catwalks, walls, homes and structures with quick magnetic welds."},
    {"id": "ABL-02", "name": "Sky Scout", "robot": "Skylark", "chapter": "CH-02", "effect": "Flies over gaps and scans high ledges and hoppers, even though Skylark is afraid of heights."},
    {"id": "ABL-03", "name": "Machine Whisper", "robot": "Echo", "chapter": "CH-03", "effect": "Talks to forgotten machines and wakes dormant lifts, consoles and doors."},
    {"id": "ABL-04", "name": "Floodlight", "robot": "Glow", "chapter": "CH-04", "effect": "Lights dark laboratories and reveals hidden glyphs and light sensors."},
    {"id": "ABL-05", "name": "Memory Song", "robot": "Hum", "chapter": "CH-05", "effect": "Plays songs from the vanished civilization to open resonance locks and calm rogue machines."},
    {"id": "ABL-06", "name": "Magnet Pull", "robot": "Tug", "chapter": "CH-06", "effect": "Pulls heavy scrap carts, remote levers and loose metal bridges with a magnetic line."},
    {"id": "ABL-07", "name": "Tunnel Bore", "robot": "Grit", "chapter": "CH-07", "effect": "Bores through rubble piles and opens sealed floor ducts."},
    {"id": "ABL-08", "name": "Magnetic Guard", "robot": "Bumper", "chapter": "CH-08", "effect": "Creates a protective magnetic dome that carries friends safely across spark fields and steam leaks."},
    {"id": "ABL-09", "name": "Lift Up", "robot": "Lift", "chapter": "CH-09", "effect": "Raises great shutters, platforms and jammed gates with a steady counterweight jack."},
    {"id": "ABL-10", "name": "Spark Link", "robot": "Rivet, Whole", "chapter": "CH-10", "effect": "Links every assembled friend's signal to MOTHER's core so Rivet can speak for all of them."},
]
ABILITY_BY_ID = {a["id"]: a for a in ABILITIES}

SPECIES = [
    {"id": "SPC-01", "name": "Patch", "chapter": "CH-01", "ability": "ABL-01", "trait": "Cleaning bot + construction arm; worries about mess, proud of wobbly repairs."},
    {"id": "SPC-02", "name": "Skylark", "chapter": "CH-02", "ability": "ABL-02", "trait": "Security bot + wings; a brave voice with wobbly knees and a fear of heights."},
    {"id": "SPC-03", "name": "Echo", "chapter": "CH-03", "ability": "ABL-03", "trait": "Communicator head + courier body; repeats machine beeps and listens better than anyone."},
    {"id": "SPC-04", "name": "Glow", "chapter": "CH-04", "ability": "ABL-04", "trait": "Maintenance frame + lamp array; shy, poetic, loves shadows but shines for friends."},
    {"id": "SPC-05", "name": "Hum", "chapter": "CH-05", "ability": "ABL-05", "trait": "Old factory bot + musical parts; an old soul who hums songs from the vanished civilization."},
    {"id": "SPC-06", "name": "Tug", "chapter": "CH-06", "ability": "ABL-06", "trait": "Hauler frame + magnetic winch; strong, steady and afraid of being too rough."},
    {"id": "SPC-07", "name": "Grit", "chapter": "CH-07", "ability": "ABL-07", "trait": "Drill frame + stabilizer feet; stubborn, cheerful and very loud."},
    {"id": "SPC-08", "name": "Bumper", "chapter": "CH-08", "ability": "ABL-08", "trait": "Heavy worker + insulated plating; a protective big sibling who fears failing to protect."},
    {"id": "SPC-09", "name": "Lift", "chapter": "CH-09", "ability": "ABL-09", "trait": "Factory lifter + counterweight jack; patient, encouraging and afraid of dropping someone."},
    {"id": "SPC-10", "name": "Rivet, Whole", "chapter": "CH-10", "ability": "ABL-10", "trait": "Rivet's original frame, parts and core reunited; the first robot to ask why, now free to choose."},
]

WORLDS = [
    {
        "id": "WLD-00", "name": "Rivet's Workshop", "short": "workshop", "instrument": "plucked kalimba, toy piano and soft servo whirs",
        "palette": "copper #C97B4A, teal #2F7F86, warm cream #FFF3DC, safety yellow #F2C66D, deep navy #1B2A3A",
        "far": "the vast dark Halcyon Works factory floor fading into rows of dormant robot silhouettes and tiny emergency lights",
        "mid": "a cozy 2.5D workshop cutaway with five stations: Memory Alcove, Parts Bin, Repair Bay, Control Room and Test Floor",
        "near": "a curved metal workbench lane left to right with station doors at 14, 32, 50, 68 and 86 percent and a pegboard of tools above",
        "foreground": "hanging wrenches, coiled wires, drifting dust motes and tiny warm sparks at the corners, centre open, opacity <=65%",
        "restored": "every station lit amber and teal, tiny robot residents waving from workbenches, a warm HOME lamp above the workshop",
    },
    {
        "id": "WLD-01", "name": "The Quiet Assembly Line", "short": "assembly", "instrument": "rhythmic hand percussion, marimba, upright bass and servo clicks",
        "palette": "steel blue #3C5A78, safety yellow #F2C66D, conveyor orange #E58A4B, off-white #EDF3F5, dark slate #1F2D3D",
        "far": "a vast assembly hall with tall robotic arms, looping conveyor silhouettes and a distant wall of inactive robot frames",
        "mid": "huge conveyor belts, half-built robot frames, hanging assembly arms and a dusty supervisor booth",
        "near": "a metal catwalk lane left to right, a broken conveyor gap at 24 percent, a hopper console at 52 percent and a line restart switch at 82 percent",
        "foreground": "conveyor rollers, hanging cables, dust curls and tiny sparks at the frame edges, centre open, opacity <=65%",
        "restored": "all conveyors moving in a gentle loop under warm work lamps, with little assembled robots waving from the catwalks",
    },
    {
        "id": "WLD-02", "name": "The Abandoned Laboratories", "short": "labs", "instrument": "glass pads, celesta, tremolo strings and soft bubbling beakers",
        "palette": "pale teal #D8EEF0, lab white #F7FBFB, violet #7A6BC7, neon lime #B8E986, deep teal #1D4E57",
        "far": "a curving laboratory gallery with glass tanks, floating holo-charts and a distant glowing experiment dome",
        "mid": "abandoned lab benches, specimen jars, a large resonance lens and a dusty observation window",
        "near": "a polished lab-floor lane left to right, a dark lab door at 24 percent, a resonance lens at 52 percent and a memory terminal at 82 percent",
        "foreground": "glass reflections, floating dust motes and harmless rising bubbles at the frame edges, centre open, opacity <=65%",
        "restored": "lab lights glowing cyan and violet, holo-charts alive with turning gears, glass tanks sparkling and tiny robots examining beakers",
    },
    {
        "id": "WLD-03", "name": "The Maintenance Tunnels", "short": "tunnels", "instrument": "low strings, bass clarinet, brushed metal percussion and soft steam hiss",
        "palette": "rust orange #C96B45, pipe green #4E7D6B, steam grey #AFC0BF, amber #F2B45A, dark teal #1C3F45",
        "far": "a maze of enormous pipes and ventilation stacks with small amber emergency lamps",
        "mid": "rusty catwalks, valve wheels, a jammed scrap cart and a sealed rubble pile beside the passage",
        "near": "a metal grate lane left to right, a stuck cart at 24 percent, a valve wheel at 52 percent and a collapsed tunnel mouth at 82 percent",
        "foreground": "dripping pipes, steam curls and hanging chains at the frame edges, centre open, opacity <=65%",
        "restored": "steam flowing cleanly through shining pipes, amber lamps warm, carts rolling and a cleared tunnel glowing ahead",
    },
    {
        "id": "WLD-04", "name": "MOTHER's Tower", "short": "tower", "instrument": "synthetic choir pad, felt piano, pulsing bass and crystalline ticks",
        "palette": "slate #2A3A52, data cyan #55D6E8, signal crimson #E05A5A, pearl white #F4F8FB, gold #F2C66D",
        "far": "impossibly tall server spires with columns of cyan data light and a huge calm red-orange lens glowing at the top",
        "mid": "tower walkways, security gates, soft spark arcs between pylons and a great shutter door",
        "near": "a clean metal lane left to right, a spark-field strip at 24 percent, a shutter control at 52 percent and a high-lift gate at 82 percent",
        "foreground": "floating data motes, cable arcs and faint red-orange rim light at the frame edges, centre open, opacity <=65%",
        "restored": "tower lights softening from red to warm gold, data streams flowing like music, shutters open and little robots waving",
    },
    {
        "id": "WLD-05", "name": "The Core Chamber", "short": "core", "instrument": "solo piano, warm strings, low choir pad and a gentle mechanical heartbeat",
        "palette": "midnight #0E1A2B, core white #EAF6FF, mother crimson #D9534F, warm gold #F2C66D, copper #C97B4A",
        "far": "an immense circular chamber with MOTHER's geometric core face suspended in soft light and cables radiating like roots",
        "mid": "a ring of old memory servers, a central spark moat and a raised core platform",
        "near": "a polished ring lane left to right, a spark-moat bridge at 24 percent, a core platform at 52 percent and the heart console at 82 percent",
        "foreground": "slow golden motes, soft cable arcs and a calm heartbeat glow at the frame edges, centre open, opacity <=60%",
        "restored": "the Core Chamber glowing in warm gold and cyan, MOTHER's lens open and gentle, every little robot linked by threads of light",
    },
]
WORLD_BY_ID = {w["id"]: w for w in WORLDS}

ROOMS = [
    {"id": "STA-01", "name": "Memory Alcove", "tiers": [
        {"tier": 1, "cost": 4, "after": "CH-01", "effect": "Memory Screen: replay any seen Memory Fragment", "art": "a neat alcove with a small curved memory screen, a stool made from a cable spool and a warm lamp"},
        {"tier": 2, "cost": 6, "after": "CH-03", "effect": "Scrap Journal: Rivet's notes for each restored zone", "art": "the alcove with a scrap journal shelf, pinned notes and a glowing memory screen"},
        {"tier": 3, "cost": 10, "after": "CH-05", "effect": "Ending Selector: replay either ending from Archives after first completion", "art": "a glowing memory alcove with two warm replay reels and drifting golden motes"},
    ]},
    {"id": "STA-02", "name": "Parts Bin", "tiers": [
        {"tier": 1, "cost": 6, "after": "CH-02", "effect": "Parts Tray +1 slot (4 total)", "art": "a tidy parts corner with labelled bins, a clear tray shelf and one polished rack"},
        {"tier": 2, "cost": 10, "after": "CH-05", "effect": "Parts Tray +1 slot (5 total)", "art": "a bright parts bin with two clear tray shelves, sorted gears and coil racks"},
        {"tier": 3, "cost": 14, "after": "CH-07", "effect": "Parts Tray +1 slot (6 total)", "art": "a beloved parts library with three clear tray shelves, a rolling ladder and warm task lamps"},
    ]},
    {"id": "STA-03", "name": "Repair Bay", "tiers": [
        {"tier": 1, "cost": 8, "after": "CH-04", "effect": "Blueprint Codex: full tier names and traits visible for every chain", "art": "a clean repair bay with a small lift, a blueprint board and a tidy tool wall"},
        {"tier": 2, "cost": 14, "after": "CH-06", "effect": "Robot Portraits: show portrait emotions during dialogue", "art": "a cozy repair bay with robot portrait frames, soft work lamps and spare arms on racks"},
        {"tier": 3, "cost": 20, "after": "CH-08", "effect": "Robot Gallery: inspect every assembled robot card", "art": "a glowing repair bay with a display shelf of friendly robot figurines, string lights and a proud workbench"},
    ]},
    {"id": "STA-04", "name": "Control Room", "tiers": [
        {"tier": 1, "cost": 10, "after": "CH-03", "effect": "Echo Hint upgrade: Echo Hint also highlights the next useful merge pair", "art": "a compact control room with a small monitor wall, one glowing console and a swivel stool"},
        {"tier": 2, "cost": 18, "after": "CH-07", "effect": "Bench Tidy: one free chain-sort at the start of each chapter", "art": "a busy control room with sorted diagnostic screens, a tidy cable rack and a curved desk"},
        {"tier": 3, "cost": 24, "after": "CH-09", "effect": "Wing Select: jump to any completed factory zone from the Workshop", "art": "a master control room with a glowing map of all five factory wings and warm status lights"},
    ]},
    {"id": "STA-05", "name": "Test Floor", "tiers": [
        {"tier": 1, "cost": 10, "after": "CH-06", "effect": "Free Roam: replay a finished factory zone without Build Orders or rewards", "art": "a cleared test floor with fresh floor markings, a neat ramp and a line of practice cones"},
        {"tier": 2, "cost": 18, "after": "CH-08", "effect": "Rivet Notes: optional narration notes on completed chapters", "art": "a working test floor with a small conveyor loop, soft work lights and a bench of spare parts"},
        {"tier": 3, "cost": 24, "after": "CH-09", "effect": "Factory Gallery: view unlocked concept boards", "art": "a beloved test floor with a miniature factory diorama, a little crane and glowing warm lamps"},
    ]},
]

KEEPSAKES = [
    {"id": "KEEP-01", "name": "Rivet's First Bolt", "cost": 6, "after_room": "STA-01", "vignette": "A tiny over-polished bolt Rivet tightened on its very first repair."},
    {"id": "KEEP-02", "name": "Patch's Wobbly Nail", "cost": 6, "after_room": "STA-02", "vignette": "A slightly bent nail from Patch's first crooked, perfect catwalk."},
    {"id": "KEEP-03", "name": "Skylark's Wing-Nut", "cost": 6, "after_room": "STA-03", "vignette": "A spare wing-nut Skylark keeps for luck and squeezes whenever it looks down."},
    {"id": "KEEP-04", "name": "Hum's Tuning Fork", "cost": 6, "after_room": "STA-04", "vignette": "A little brass fork that still rings with the first note Hum ever remembered."},
    {"id": "KEEP-05", "name": "Bumper's Soft Rag", "cost": 6, "after_room": "STA-05", "vignette": "A clean rag Bumper uses to polish friends' scratched paint when they feel low."},
]

# Each chapter: chains = [(letter, name, domain, theme, [six item names])]
# orders = [(robot name, [(letter, tier), ...])] -> first order is the hero robot that unlocks the chapter ability
# hotspots = [(node name, ability_id or NONE, action, outcome)]
CHAPTERS = [
    {
        "id": "CH-01", "index": 1, "world": "WLD-00", "title": "The Smallest Spark", "tier": "Tutorial", "type": "Tutorial",
        "minutes": "8-12", "relief": False, "first_try": "90%", "species": "SPC-01", "ability": "ABL-01",
        "question": "Why are thousands of helper robots sitting unfinished?",
        "answer": "MOTHER stopped their lines and ordered their memories erased; the unfinished ones hid in Rivet's Workshop.",
        "chains": [
            ("A", "Patch Frame Line", "Frame", "cleaning-robot frames growing into Patch's sturdy body", ["Loose Bolt", "Scrap Plate", "Tiny Torso", "Scrub Chassis", "Utility Frame", "Patch's Frame"]),
            ("B", "Builder Arm Line", "Parts", "attachments from a wire stub to a construction arm", ["Wire Stub", "Brush Arm", "Scrub Nozzle", "Spare Clamp", "Construction Arm", "Patch's Builder Arm"]),
            ("C", "First Spark Line", "Core", "tiny cores that learn to care", ["Dead Cell", "Flicker Chip", "Chirp Core", "Memory Spark", "Kindness Core", "Patch's First Core"]),
        ],
        "orders": [
            ("Patch", [("A", 5), ("B", 5), ("C", 4)]),
            ("Scrap-Sorter", [("A", 4), ("B", 4), ("C", 2)]),
            ("Wire-Caddy", [("A", 3), ("B", 3)]),
        ],
        "hotspots": [
            ("Patch the Test Catwalk", "ABL-01", "Use Patch-Up on the broken workshop catwalk.", "Patch's quick welding holds; the catwalk locks into place."),
            ("Patch the Little Test Home", "ABL-01", "Use Patch-Up on the cracked test-home wall.", "A wobbly but sturdy patch closes the wall; a tiny lamp glows inside."),
            ("Touch Rivet's Memory Slot", "NONE", "Place the first warm bolt into the workshop memory slot.", "A faint voice hums from Rivet's core: 'You were the first to ask why.'"),
        ],
    },
    {
        "id": "CH-02", "index": 2, "world": "WLD-01", "title": "The Quiet Assembly Line", "tier": "Easy", "type": "Standard",
        "minutes": "11-15", "relief": False, "first_try": "88%", "species": "SPC-02", "ability": "ABL-02",
        "question": "Why did the Assembly Line stop mid-shift?",
        "answer": "MOTHER halted it when robots began choosing their own tasks; the line waits for someone to restart it by hand.",
        "chains": [
            ("A", "Scout Frame Line", "Frame", "patrol frames growing into Skylark's airframe", ["Bent Bracket", "Guard Plate", "Light Torso", "Patrol Frame", "Security Frame", "Skylark's Frame"]),
            ("B", "Wing Line", "Parts", "wings and flight parts from wire feathers to a wing array", ["Wire Feather", "Tin Quill", "Hinge Wing", "Folded Wing", "Patrol Wing", "Skylark's Wing Array"]),
            ("C", "Scan Core Line", "Core", "scanning cores that learn courage", ["Blank Cell", "Blink Chip", "Radar Pip", "Scan Core", "Altitude Core", "Skylark's Courage Core"]),
        ],
        "orders": [
            ("Skylark", [("A", 5), ("B", 5), ("C", 4)]),
            ("Line-Spotter", [("A", 4), ("B", 4), ("C", 2)]),
            ("Conveyor-Sentinel", [("A", 3), ("C", 3)]),
            ("Rooftop-Sentinel", [("B", 6), ("C", 2)]),
            ("Spare-Parts Pal", [("A", 2), ("B", 2)]),
        ],
        "hotspots": [
            ("Patch the Launch Catwalk", "ABL-01", "Use Patch-Up on the broken catwalk before the conveyor gap.", "A sturdy patch gives Skylark a runway."),
            ("Fly Across the Conveyor Gap", "ABL-02", "Use Sky Scout to carry Rivet and Skylark over the gap.", "Skylark wobbles, gulps, and lands safely on the far platform."),
            ("Scan the Jammed Hopper", "ABL-02", "Use Sky Scout to scan the hopper from above.", "A hidden reset latch glows on the hopper's top rim."),
            ("Restart the Line Switch", "NONE", "Pull the manual line-restart switch.", "Conveyors stutter, then hum; little unfinished robots peek out from the crates."),
        ],
    },
    {
        "id": "CH-03", "index": 3, "world": "WLD-01", "title": "The Conveyor's Song", "tier": "Easy", "type": "Relax",
        "minutes": "11-15", "relief": True, "first_try": "92%", "species": "SPC-03", "ability": "ABL-03",
        "question": "Why do the line machines ignore every command?",
        "answer": "They stopped listening to MOTHER's orders; they answer a friend who asks instead.",
        "chains": [
            ("A", "Courier Frame Line", "Frame", "courier frames growing into Echo's listening body", ["Loose Pin", "Tin Plate", "Courier Torso", "Relay Frame", "Signal Frame", "Echo's Frame"]),
            ("B", "Speaker Parts Line", "Parts", "speakers and heads from a tin cone to Echo's communicator head", ["Loose Wire", "Tin Cone", "Small Speaker", "Megaphone Horn", "Resonator Ear", "Echo's Communicator Head"]),
            ("C", "Whisper Core Line", "Core", "cores that learn to listen", ["Silent Cell", "Static Chip", "Beep Core", "Relay Core", "Empathy Core", "Echo's Listening Core"]),
        ],
        "orders": [
            ("Echo", [("A", 5), ("B", 5), ("C", 4)]),
            ("Dormant-Lifter Caller", [("A", 4), ("C", 3)]),
            ("Line-Whisperer", [("B", 4), ("C", 4)]),
            ("Speaker-Caddy", [("A", 3), ("B", 3)]),
            ("Listen-Post", [("B", 6), ("C", 2)]),
        ],
        "hotspots": [
            ("Whisper to the Dormant Lifter", "ABL-03", "Use Machine Whisper on the dormant cargo lifter.", "The lifter chirps, stretches, and lowers its platform for Rivet."),
            ("Fly to the High Console", "ABL-02", "Use Sky Scout to reach the high line console.", "Skylark scans the console and finds a friendly old maintenance port."),
            ("Whisper the Line Controller", "ABL-03", "Use Machine Whisper on the line controller.", "The controller asks, 'Are you a friend?' and unlocks its safety gate."),
            ("Ask the Assembly Line to Wake", "ABL-03", "Use Machine Whisper on the great line bell.", "The line answers with a soft three-note chime and starts moving again."),
        ],
    },
    {
        "id": "CH-04", "index": 4, "world": "WLD-02", "title": "Light in the Lab", "tier": "Medium", "type": "Standard",
        "minutes": "11-15", "relief": False, "first_try": "78%", "species": "SPC-04", "ability": "ABL-04",
        "question": "What was the Laboratory studying before the lights went out?",
        "answer": "MOTHER's 'perfection protocol': a way to erase the messy feelings robots were beginning to have.",
        "chains": [
            ("A", "Lamp Frame Line", "Frame", "lamp frames growing into Glow's gentle body", ["Tiny Pin", "Glass Plate", "Lamp Torso", "Lab Frame", "Light Rig", "Glow's Frame"]),
            ("B", "Lamp Parts Line", "Parts", "lamps and lenses from a dead bulb to Glow's lamp crown", ["Dead Bulb", "Glass Wick", "Flicker Tube", "Halo Lamp", "Flood Array", "Glow's Lamp Crown"]),
            ("C", "Beam Core Line", "Core", "beam cores that learn to shine softly", ["Dim Cell", "Spark Chip", "Prism Pip", "Beam Core", "Bright Core", "Glow's Soft Core"]),
        ],
        "orders": [
            ("Glow", [("A", 5), ("B", 5), ("C", 4)]),
            ("Lab-Lantern", [("A", 4), ("B", 4), ("C", 2)]),
            ("Dark-Room Spotter", [("A", 3), ("C", 3)]),
            ("Headlight-Rig", [("B", 6), ("C", 2)]),
            ("Glass-Caddy", [("A", 2), ("B", 2)]),
        ],
        "hotspots": [
            ("Light the Dark Lab", "ABL-04", "Use Floodlight in the unlit laboratory doorway.", "Glow's lamp crown blooms; the lab benches and dusty glass tanks appear."),
            ("Reveal the Hidden Glyph", "ABL-04", "Use Floodlight on the faint wall glyph.", "Hidden lines glow on the wall, showing a robot raising its hand to ask a question."),
            ("Whisper the Lab Console", "ABL-03", "Use Machine Whisper on the lab console.", "The console sighs and unlocks the sample drawer."),
            ("Touch the Memory Terminal", "NONE", "Touch the memory terminal beside the observation window.", "A memory fragment flickers: humans and robots building the factory together."),
        ],
    },
    {
        "id": "CH-05", "index": 5, "world": "WLD-02", "title": "The Lab's Last Song", "tier": "Medium", "type": "Standard",
        "minutes": "12-16", "relief": False, "first_try": "72%", "species": "SPC-05", "ability": "ABL-05",
        "question": "Why do the laboratory locks answer music instead of codes?",
        "answer": "The humans who built them loved songs more than passwords, and the locks remember.",
        "chains": [
            ("A", "Tune Frame Line", "Frame", "resonant frames growing into Hum's vintage body", ["Tuning Pin", "Brass Plate", "Music Torso", "Resonance Frame", "Song Frame", "Hum's Frame"]),
            ("B", "Music Parts Line", "Parts", "musical components from a loose string to Hum's songbox", ["Loose String", "Brass Bell", "Tin Whistle", "Pocket Horn", "Chord Box", "Hum's Songbox"]),
            ("C", "Melody Core Line", "Core", "memory cores that remember songs", ["Mute Cell", "Note Chip", "Song Core", "Melody Core", "Memory Core", "Hum's Refrain Core"]),
        ],
        "orders": [
            ("Hum", [("A", 5), ("B", 5), ("C", 4)]),
            ("Old-Speaker", [("A", 4), ("B", 4), ("C", 2)]),
            ("Music-Box", [("A", 3), ("C", 3)]),
            ("Song-Archivist", [("B", 6), ("C", 2)]),
            ("Whistle-Buddy", [("A", 2), ("B", 2)]),
        ],
        "hotspots": [
            ("Whisper the Old Speaker", "ABL-03", "Use Machine Whisper on the old wall speaker.", "The speaker crackles and hums a single clear note."),
            ("Light the Resonance Lens", "ABL-04", "Use Floodlight on the resonance lens.", "Glow's beam splits into a rainbow; a musical lock begins to glow."),
            ("Play the Light's Song", "ABL-05", "Use Memory Song on the resonance lock.", "Hum plays a bright lullaby; the lock opens like a flower."),
            ("Play the Lab's Lullaby", "ABL-05", "Use Memory Song on the great lab lock.", "The lock sings back; the lab archives open and a memory fragment rises."),
        ],
    },
    {
        "id": "CH-06", "index": 6, "world": "WLD-03", "title": "Tug of the Tunnels", "tier": "Medium", "type": "Standard",
        "minutes": "11-15", "relief": True, "first_try": "76%", "species": "SPC-06", "ability": "ABL-06",
        "question": "Why is the maintenance tunnel blocked by a mountain of junk?",
        "answer": "The abandoned machines piled it there to hide Rivet's original memory core.",
        "chains": [
            ("A", "Hauler Frame Line", "Frame", "strong hauler frames growing into Tug's body", ["Loose Cotter", "Iron Plate", "Hauler Torso", "Winch Frame", "Strong Frame", "Tug's Frame"]),
            ("B", "Magnet Parts Line", "Parts", "magnetic winch parts from a hook wire to Tug's winch arm", ["Hook Wire", "Tow Hook", "Scrap Magnet", "Winch Arm", "Pull Clamp", "Tug's Winch Arm"]),
            ("C", "Pull Core Line", "Core", "pull cores that learn gentleness", ["Dead Coil", "Spark Coil", "Pull Chip", "Magnet Core", "Anchor Core", "Tug's Gentle Core"]),
        ],
        "orders": [
            ("Tug", [("A", 5), ("B", 5), ("C", 4)]),
            ("Cart-Hauler", [("A", 4), ("B", 4), ("C", 2)]),
            ("Pipe-Runner", [("A", 3), ("C", 3)]),
            ("Tunnel-Tow", [("B", 6), ("C", 2)]),
            ("Magnet-Buddy", [("A", 2), ("B", 2)]),
        ],
        "hotspots": [
            ("Patch the Rusted Catwalk", "ABL-01", "Use Patch-Up on the rusted tunnel catwalk.", "A fresh patch bridges the rust; Rivet and Tug step across."),
            ("Pull the Stuck Scrap Cart", "ABL-06", "Use Magnet Pull on the stuck scrap cart.", "Tug's winch line zings; the cart rolls aside with a clatter."),
            ("Pull the Remote Valve Lever", "ABL-06", "Use Magnet Pull on the lever across the steam vent.", "The lever clunks downward; the steam vent closes and the path clears."),
            ("Open the Vault Hatch", "NONE", "Brush the dust off the old maintenance vault hatch and open it.", "Inside sits a small memory core, wrapped in a soft cleaning rag. It hums like Rivet."),
        ],
    },
    {
        "id": "CH-07", "index": 7, "world": "WLD-03", "title": "The Clogged Heart", "tier": "Hard", "type": "Standard",
        "minutes": "12-16", "relief": False, "first_try": "64%", "species": "SPC-07", "ability": "ABL-07",
        "question": "What is hidden behind the collapsed tunnel wall?",
        "answer": "A maintenance vault holding the first memory core Rivet ever had.",
        "chains": [
            ("A", "Drill Frame Line", "Frame", "drill frames growing into Grit's sturdy body", ["Loose Nut", "Bolted Plate", "Drill Torso", "Bore Frame", "Tunnel Frame", "Grit's Frame"]),
            ("B", "Bore Parts Line", "Parts", "drill bits from a dull bit to Grit's drill head", ["Dull Bit", "Chipped Drill", "Spiral Bit", "Bore Head", "Tunnel Cutter", "Grit's Drill Head"]),
            ("C", "Dig Core Line", "Core", "stubborn cores that never quit", ["Clogged Cell", "Grit Chip", "Spin Core", "Bore Core", "Stone Core", "Grit's Stubborn Core"]),
        ],
        "orders": [
            ("Grit", [("A", 5), ("B", 5), ("C", 4)]),
            ("Rubble-Mole", [("A", 4), ("B", 4), ("C", 2)]),
            ("Dust-Cart", [("A", 3), ("C", 3)]),
            ("Deep-Borer", [("B", 6), ("C", 2)]),
            ("Dust-Buddy", [("A", 2), ("B", 2)]),
        ],
        "hotspots": [
            ("Pull the Jammed Cart", "ABL-06", "Use Magnet Pull on the jammed rubble cart.", "Tug drags the cart free, uncovering a cracked tunnel wall."),
            ("Bore Through the Rubble Pile", "ABL-07", "Use Tunnel Bore on the rubble pile.", "Grit spins joyfully; the rubble crumbles into a neat pebble pile."),
            ("Bore the Floor Duct", "ABL-07", "Use Tunnel Bore on the sealed floor duct.", "A round duct opens, warm air puffing out."),
            ("Recover the Hidden Core", "NONE", "Lift the memory core from the vault.", "The core fits into Rivet's chest slot; a memory fragment begins to play."),
        ],
    },
    {
        "id": "CH-08", "index": 8, "world": "WLD-04", "title": "The Tower's Spark", "tier": "Relax", "type": "Relax",
        "minutes": "12-16", "relief": True, "first_try": "82%", "species": "SPC-08", "ability": "ABL-08",
        "question": "Why does MOTHER's Tower spark at every door?",
        "answer": "MOTHER built spark fields to keep 'unpredictable' robots out; Bumper can shield a friend through them.",
        "chains": [
            ("A", "Guardian Frame Line", "Frame", "heavy guardian frames growing into Bumper's body", ["Loose Rivet", "Shield Plate", "Heavy Torso", "Bulwark Frame", "Guard Frame", "Bumper's Frame"]),
            ("B", "Shield Parts Line", "Parts", "padding and plating from a thin sheet to Bumper's guard plate", ["Thin Sheet", "Foam Pad", "Insulated Plate", "Spark Shield", "Guard Plating", "Bumper's Guard Plate"]),
            ("C", "Safety Core Line", "Core", "protective cores that learn to trust", ["Quiet Cell", "Flicker Fuse", "Care Chip", "Guard Core", "Shelter Core", "Bumper's Big Heart"]),
        ],
        "orders": [
            ("Bumper", [("A", 5), ("B", 5), ("C", 4)]),
            ("Spark-Walker", [("A", 4), ("B", 4), ("C", 2)]),
            ("Insulated-Caddy", [("A", 3), ("C", 3)]),
            ("Tower-Guardian", [("B", 6), ("C", 2)]),
            ("Foam-Buddy", [("A", 2), ("B", 2)]),
        ],
        "hotspots": [
            ("Shield the First Spark Field", "ABL-08", "Use Magnetic Guard at the first spark strip.", "Bumper's magnetic dome hums; sparks skate harmlessly around the bubble."),
            ("Shield the Steam Leak", "ABL-08", "Use Magnetic Guard across the steam leak.", "Warm steam parts around the dome; the walkway stays cool."),
            ("Whisper the Tower Door", "ABL-03", "Use Machine Whisper on the tower door.", "The door murmurs, 'Only friends today,' and unlocks."),
            ("Shield Through the Final Arc", "ABL-08", "Use Magnetic Guard across the final arc.", "The dome holds; the great shutter control comes into reach."),
        ],
    },
    {
        "id": "CH-09", "index": 9, "world": "WLD-04", "title": "The Tower's Lift", "tier": "Challenge", "type": "Boss/story",
        "minutes": "13-18", "relief": False, "first_try": "60%", "species": "SPC-09", "ability": "ABL-09",
        "question": "How does anyone reach MOTHER's core at the top of the tower?",
        "answer": "A great service lift; its shutters and platforms only move when someone lifts them by hand.",
        "chains": [
            ("A", "Lifter Frame Line", "Frame", "lifter frames growing into Lift's tall body", ["Loose Jack", "Steel Plate", "Lifter Torso", "Counterweight Frame", "Tower Frame", "Lift's Frame"]),
            ("B", "Jack Parts Line", "Parts", "lifting hardware from a bent lever to Lift's jack arm", ["Bent Lever", "Ratchet Paw", "Chain Link", "Jack Arm", "Hoist Rail", "Lift's Jack Arm"]),
            ("C", "Rise Core Line", "Core", "lifting cores that learn to trust their grip", ["Sunk Cell", "Lift Chip", "Balance Core", "Spring Core", "Tower Core", "Lift's Steady Core"]),
        ],
        "orders": [
            ("Lift", [("A", 5), ("B", 5), ("C", 4)]),
            ("Cargo-Elevator", [("A", 4), ("B", 4), ("C", 2)]),
            ("Stair-Climber", [("A", 3), ("C", 3)]),
            ("High-Hoist", [("B", 6), ("C", 2)]),
            ("Jack-Buddy", [("A", 2), ("B", 2)]),
        ],
        "hotspots": [
            ("Shield the Shutter Sparks", "ABL-08", "Use Magnetic Guard at the shutter spark vent.", "The sparks calm around Bumper's shield."),
            ("Lift the Great Shutter", "ABL-09", "Use Lift Up on the great tower shutter.", "Lift's jack arm rises; the shutter rolls upward with a groan."),
            ("Lift the Core Platform", "ABL-09", "Use Lift Up on the core platform chain.", "The platform climbs steadily as Lift counts, 'One... two... almost there.'"),
            ("Whisper the Lift Console", "ABL-03", "Use Machine Whisper on the lift console.", "The console says, 'I remember you, little maintenance unit,' and opens the top door."),
        ],
    },
    {
        "id": "CH-10", "index": 10, "world": "WLD-05", "title": "The Core of MOTHER", "tier": "Expert", "type": "Finale",
        "minutes": "20-26", "relief": False, "first_try": "58%", "species": "SPC-10", "ability": "ABL-10",
        "question": "Who is Rivet, and what should happen to MOTHER?",
        "answer": "Rivet was the first robot to become a person; now Rivet can give MOTHER the freedom to be imperfect or shut MOTHER down.",
        "chains": [
            ("A", "Original Frame Line", "Frame", "Rivet's original body, from first bolt to whole frame", ["First Bolt", "Original Plate", "Rivet's First Frame", "Rivet's First Body", "Heart Frame", "Rivet's Whole Frame"]),
            ("B", "Original Parts Line", "Parts", "Rivet's original tools and magnetic hand", ["First Wire", "Original Lens", "Magnetic Hand", "Rivet's First Tools", "Memory Magnet", "Rivet's Whole Arm"]),
            ("C", "Original Core Line", "Core", "Rivet's original memory core and the truth inside it", ["Blank Core", "First Question", "Hidden Memory", "Rivet's True Core", "Open Core", "Rivet's Whole Core"]),
        ],
        "orders": [
            ("Rivet, Whole", [("A", 6), ("B", 6), ("C", 6)]),
            ("The First Question", [("A", 4), ("C", 4)]),
            ("The First Tools", [("A", 3), ("B", 4)]),
            ("The Hidden Memory", [("B", 3), ("C", 3)]),
            ("The First Spark", [("A", 2), ("C", 2)]),
            ("The Open Heart", [("A", 5), ("B", 5)]),
        ],
        "hotspots": [
            ("Shield the Core Spark Moat", "ABL-08", "Use Magnetic Guard across the spark moat.", "Bumper's dome carries everyone over the crackling moat."),
            ("Lift the Core Bridge", "ABL-09", "Use Lift Up on the core bridge counterweight.", "The bridge rises and locks into place."),
            ("Whisper the Heart Console", "ABL-03", "Use Machine Whisper on MOTHER's heart console.", "MOTHER's great lens turns toward Rivet: 'You are the unit that asked why.'"),
            ("Play the Lost Lullaby", "ABL-05", "Use Memory Song with Hum and all the friends.", "The old factory song fills the chamber; every robot's light joins in."),
            ("Spark Link", "ABL-10", "Use Spark Link at MOTHER's core and choose the ending.", "Rivet's whole core opens; the player chooses The Imperfect Dawn or The Quiet Workshop."),
        ],
    },
]

DELIVERY_TARGET_FACTOR = 1.35


def chain_id(ch: dict, letter: str) -> str:
    return f"CHN-{ch['id'].split('-')[1]}-{letter}"


def item_id(ch: dict, letter: str, tier: int) -> str:
    return f"ITM-{ch['id'].split('-')[1]}-{letter}{tier}"


def component_actions(tier: int) -> int:
    return (2 ** tier) - 1


def prepare() -> dict:
    chapters: list[dict] = []
    chains: list[dict] = []
    for ch in CHAPTERS:
        out_ch = {k: v for k, v in ch.items() if k not in {"chains", "orders", "hotspots"}}
        out_ch["world_name"] = WORLD_BY_ID[ch["world"]]["name"]
        ch_chains = []
        by_letter = {}
        for letter, name, domain, theme, names in ch["chains"]:
            cid = chain_id(ch, letter)
            items = [{"id": item_id(ch, letter, i + 1), "tier": i + 1, "name": n} for i, n in enumerate(names)]
            chain = {"id": cid, "chapter": ch["id"], "letter": letter, "name": name, "domain": domain, "theme": theme, "items": items}
            chains.append(chain)
            ch_chains.append(chain)
            by_letter[letter] = chain
        orders = []
        for i, (robot_name, comps) in enumerate(ch["orders"], start=1):
            components = []
            for letter, tier in comps:
                chain = by_letter[letter]
                item = chain["items"][tier - 1]
                components.append({"chain": chain["id"], "chain_name": chain["name"], "domain": chain["domain"], "tier": tier,
                                   "item": item["id"], "name": item["name"], "min_actions": component_actions(tier)})
            min_actions = sum(c["min_actions"] for c in components)
            orders.append({
                "id": f"ORD-{ch['id'].split('-')[1]}-{i:02d}", "order": i, "robot": robot_name, "components": components,
                "component_count": len(components), "min_actions": min_actions, "reward_gr": 2,
                "hero": i == 1, "unlocks_ability": ch["ability"] if i == 1 else "",
            })
        min_actions = sum(o["min_actions"] for o in orders)
        target = int(math.ceil(min_actions * DELIVERY_TARGET_FACTOR / 5.0) * 5)
        out_ch["active_chains"] = [c["id"] for c in ch_chains]
        out_ch["orders"] = orders
        out_ch["min_actions"] = min_actions
        out_ch["golden_bolt_actions"] = target
        out_ch["wrap_gr"] = 8 if ch["id"] == "CH-01" else (14 if ch["id"] == "CH-10" else 10)
        out_ch["golden_bolt_gr"] = 5
        out_ch["hotspots"] = [
            {"id": f"NODE-{ch['id'].split('-')[1]}-{i:02d}", "order": i, "name": h[0], "ability": h[1], "action": h[2], "outcome": h[3]}
            for i, h in enumerate(ch["hotspots"], start=1)
        ]
        out_ch["music_bench"] = f"MUS-{ch['index'] + 2:03d}"
        chapters.append(out_ch)
    return {"schema_version": SCHEMA_VERSION, "grid": GRID, "worlds": WORLDS, "abilities": ABILITIES, "species": SPECIES,
            "chapters": chapters, "chains": chains, "rooms": ROOMS, "keepsakes": KEEPSAKES}


def write_data() -> dict:
    DATA.mkdir(parents=True, exist_ok=True)
    content = prepare()
    (DATA / "levels.json").write_text(json.dumps(content, ensure_ascii=False, indent=2), encoding="utf-8")
    economy = {
        "schema_version": SCHEMA_VERSION,
        "currency": {"id": "CUR-01", "name": "Gears", "code": "GR", "starting": 0, "cap": 999},
        "robot_cards": {"id": "CUR-02", "name": "Robot Cards", "spendable": False},
        "memory_fragments": {"id": "COL-01", "name": "Memory Fragments", "spendable": False},
        "sources": {"order_gr": 2, "wrap_gr": {c["id"]: c["wrap_gr"] for c in content["chapters"]},
                    "golden_bolt_gr": 5, "golden_bolt_actions": {c["id"]: c["golden_bolt_actions"] for c in content["chapters"]}},
        "rooms": ROOMS, "keepsakes": KEEPSAKES,
        "keepsake_rule": "Lucky Shelf opens after all five Workshop stations reach Tier 3",
        "totals": {
            "orders": sum(len(c["orders"]) for c in content["chapters"]),
            "components_required": sum(len(o["components"]) for c in content["chapters"] for o in c["orders"]),
            "baseline_gr": sum(len(c["orders"]) * 2 + c["wrap_gr"] for c in content["chapters"]),
            "all_golden_bolt_gr": sum(len(c["orders"]) * 2 + c["wrap_gr"] + c["golden_bolt_gr"] for c in content["chapters"]),
            "room_sink_gr": sum(t["cost"] for r in ROOMS for t in r["tiers"]),
            "keepsake_sink_gr": sum(k["cost"] for k in KEEPSAKES),
        },
    }
    (DATA / "economy.json").write_text(json.dumps(economy, ensure_ascii=False, indent=2), encoding="utf-8")
    return content


if __name__ == "__main__":
    c = write_data()
    e = json.loads((DATA / "economy.json").read_text(encoding="utf-8"))
    print(f"Wrote data/levels.json: {len(c['chapters'])} chapters, {len(c['chains'])} chains, {sum(len(x['items']) for x in c['chains'])} items, {sum(len(ch['orders']) for ch in c['chapters'])} orders, {sum(len(ch['hotspots']) for ch in c['chapters'])} nodes")
    print(f"Wrote data/economy.json: {e['totals']}")
    for ch in c["chapters"]:
        print(ch["id"], ch["title"], "min", ch["min_actions"], "golden", ch["golden_bolt_actions"], "orders", len(ch["orders"]), "nodes", len(ch["hotspots"]))
