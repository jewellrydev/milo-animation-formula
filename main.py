#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula (<=1000 chars) that keeps Milo the Orange Cat
and the Rain Lantern consistent scene after scene, to the
hardcoded artifact path /output/entry.txt.
"""

import os

ENTRY = ("MILO-LOCK v1.3 - CHARACTER: Milo, orange tabby, amber eyes, white chest patch, "
         "1.2 head-body ratio, cel-shaded, 3px outline #2A1A0E; paste this block verbatim in "
         "every scene prompt, seed 4177 locked. SOUND: rain loop -18dB, lantern hum 220Hz sine "
         "-30dB, warm baritone narration 0.9x, same mix bus all scenes. WORKFLOW: 1) storyboard "
         "6 scenes in milo_board.md 2) Runway Gen-4, motion 5, camera fixed 3) Topaz Video AI 2x "
         "upscale 4) DaVinci grade: teal shadows #1E3A3A, amber highlights #F5A623, LUT "
         "milo_warm.cube. CAMERA: 35mm, slow push-in 0.2x, eye-level, never cut mid-blink. "
         "CHECK: compare frame 1 vs frame 24; if whisker count or stripe pattern shifts, "
         "regenerate seed-locked. Every scene ends on the lantern glow widening, never a fade to black.")

assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
assert ENTRY.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
