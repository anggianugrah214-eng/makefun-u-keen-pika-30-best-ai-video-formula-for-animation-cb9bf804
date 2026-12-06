#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the LOCK-3 formula to /output/entry.txt (gate: 1-1000 chars).
Deterministic: same output on every run.
"""
import os

FORMULA = """LOCK-3: Milo the Orange Cat & the Rain Lantern
TEMPLATE: [STYLE] Pixar-style 3D, 9:16, 24fps | [CHAR] Milo, small orange tabby, green eyes, blue knitted scarf | [ACTION] | [CAMERA] slow push-in | [SOUND] soft rain + piano 60bpm + Milo's warm meow | NEG: no face drift, no text.
CHAR LOCK: sheet + seed 1234 + same ref image in every prompt; check eyes/scarf, regen drift.
SOUND LOCK: one ElevenLabs voice 'Milo-Warm'; rain -18dB, piano 60bpm, same mix; cut video to audio.
QUALITY LOCK: 1080x1920, 24fps, motion 5/10, one style string verbatim.
WORKFLOW: 1) sheet+ref. 2) Gen S1, keep last frame. 3) Last frame=S2 first frame; repeat. 4) Audio first. 5) Drift check.
TOOLS: Midjourney, Kling 2.1 image-to-video, ElevenLabs, Suno, CapCut.
SCENES: S1 Milo walks in rain, lantern unlit. S2 lantern glows gold, rain turns to sparkles. S3 Milo shares light with friends under one umbrella.
CARRY-OVER: seed, ref, voice, style never change; each scene starts on the previous last frame."""

def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {out} ({len(FORMULA)} chars)")

if __name__ == "__main__":
    main()
