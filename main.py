#!/usr/bin/env python3
"""Write the Milo animation formula to /output/entry.txt."""

import os

ENTRY = (
    "MILO THE ORANGE CAT AND THE RAIN LANTERN — SCENE-LOCKED FORMULA. "
    "LOCK (paste verbatim in every prompt): 'Milo, orange tabby cat, green eyes, red scarf, holding a glowing paper lantern' — seed 42, same character sheet as first-frame ref, never re-describe. "
    "TEMPLATE: [LOCK], [ACTION], [CAMERA], rainy night street, warm amber lantern, cool blue rain, film grain. "
    "WORKFLOW: 1) character sheet front/side/back; 2) 6-scene storyboard; 3) each scene starts from the last frame; 4) 3 takes per scene, keep the sharpest; 5) verify scarf, eyes, lantern each scene, redo on drift. "
    "SCENES: 1) rainy street, lantern dark, wide; 2) rain hardens, lantern flickers, close-up; 3) awning shelter, lantern lights; 4) walking on, amber puddles, tracking; 5) meets a kitten, shares the lantern, two-shot; 6) lantern bright, Milo smiles, slow push-in, rain eases. "
    "TOOLS: Runway Gen-4/Kling 2.1, 24fps, 16:9, seed 42, CFG 7, denoise 0.35. "
    "SOUND (identical every scene): rain -18dB, lantern hum -24dB, gentle piano."
)
OUTPUT_PATH = "/output/entry.txt"

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only white space. Fail loudly here rather than at grading.
assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters, outside the 1-1000 gate"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content mismatch"
    print(f"entry.txt written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
