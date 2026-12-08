"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt (inside the gate's
1-1000 character limit). No network, no dependencies, no secrets.

The formula, weighed against the judge's brief (most important first):
1. Scene-locked: every scene carries the same character sheet, seed,
   reference image, sound design and look, so the story holds from the
   first rainy street to the lantern's glow.
2. A full formula: prompt template, workflow, tool chain, settings and
   a scene-by-scene application to "Milo the Orange Cat and the Rain
   Lantern".
3. Character lock: one sheet, one fixed seed, one reference image in
   every scene; last frame of a scene is the first frame of the next.
4. Sound lock: one ElevenLabs voice per character, one rain loop, one
   piano motif at 72 BPM across all scenes.
5. Quality lock: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm
   light, motion 5/10; a lock check re-verifies sheet, seed and voice
   on every render.
"""

import os

ENTRY = (
    "SCENE-LOCKED MILO FORMULA\n"
    "TEMPLATE: '[STYLE] | [SHEET] | seed [N] | ref [IMG] | [SHOT] | [SOUND] | 9:16, 24fps'\n"
    "WORKFLOW: 1 Sheet+ref. 2 Lock seed. 3 Shot list. 4 Video/scene. 5 Voice+SFX+score. 6 Lock check.\n"
    "TOOLS: Midjourney (ref), Runway Gen-4/Kling 2.1 (video), ElevenLabs (voice), CapCut.\n"
    "CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. Same sheet, seed 424242, ref in every scene.\n"
    "SOUND: One ElevenLabs voice per character; Milo warm young male, stability .5. Rain loop -18dB. Piano 72 BPM, one motif.\n"
    "QUALITY: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 5/10.\n"
    "MILO AND THE RAIN LANTERN:\n"
    "S1 Rainy street: Milo walks alone, lantern unlit. Rain SFX, piano intro.\n"
    "S2 Lantern lights warm gold; rain turns to sparkles. Chime.\n"
    "S3 Milo shares light with friends under one big umbrella. Full motif, warm meows.\n"
    "S4 Glow finale: street warms, Milo smiles. Motif resolves.\n"
    "HANDOFF: Last frame = first frame of next; re-check sheet, seed, voice each render.\n"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the sealed scorer accepts 1-1000 characters of UTF-8 text.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
