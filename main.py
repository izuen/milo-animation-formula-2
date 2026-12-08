#!/usr/bin/env python3
"""Milo Animation Formula entry: writes the formula text to /output/entry.txt."""

import os

TEXT = (
    # Entry text is 981 characters: inside the 1-1000 gate.
    "MILO FORMULA \u2014 one locked template per scene: [MILO] orange tabby kitten, "
    "round face, big amber eyes, white chest patch, short tail \u2014 same design, same "
    "wording [SCENE] <action + place> [LIGHT/CAMERA] <look> [SOUND] <audio>. "
    "S1 Rainy street: Milo shelters under an awning, wide shot, teal-blue night. "
    "S2 Lantern found: close-up, warm amber glow on his face, hum rises. "
    "S3 Lantern lit: push-in, golden light spreads down the street. "
    "S4 Friends gather: medium shot, cats follow the glow. "
    "S5 Finale: crane shot, street lit warm. "
    "SOUND: soft piano in A minor, rain -18dB, lantern hum 220Hz constant, no dialogue. "
    "WORKFLOW: lock character sheet + first frame; generate scenes from the template, "
    "fixed seed, one model; reject frames where Milo's eyes, patch or tail change; "
    "grade with one LUT \u2014 teal shadows, amber highlights; mix sound once, reuse stems. "
    "TOOLS: image-to-video model, 24fps, 16:9, motion 5. "
    "QUALITY: one palette, motivated light, cuts on motion, last frame matches first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
