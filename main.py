"""Entry program for u-jackxyz72-lock-the-character-lock-the-look-5384e976.

Writes the reusable AI-video character-consistency formula to
entry.txt under MAKEFUN_OUTPUT_DIR (default /output). Gate: 1 to
1000 characters, so the formula is dense numbered steps with
defaults and checkable rules. Deterministic, standard library
only, no network.
"""
import hashlib
import os
import sys

# Coverage per the brief, compressed to fit 1000 characters:
# reference sheet + identity
# anchors, shot template, continuity rules, voice/sound, QC and
# export, troubleshooting. Original character: Pip, a round
# teal-hooded fox kit with one white ear tip -- an anchor that
# survives any angle. Revised once: the white ear tip was added
# because a single asymmetric marker is the cheapest identity
# check a creator can eyeball frame by frame.
ENTRY = (
    "LOCK THE CHARACTER (Pip, teal-hooded fox kit, one white ear "
    "tip). 1) Reference sheet: front/side/back, 6 expressions, 4 "
    "poses, palette hexes, proportions (head = 1/3 body); freeze "
    "as character_v1.png, never regenerate. 2) Anchors in every "
    "prompt: 'same Pip, round face, amber eyes, teal hoodie, "
    "white left ear tip, cream muzzle, flat 2D storybook'. "
    "3) Shot: [anchor]+[action]+[locked 35mm, eye level]+"
    "[lighting]+[background plate]; negative: 'no extra fingers, "
    "outfit change, style drift, text'. 4) Continuity: same seed "
    "per scene, reference image every shot (LoRA if supported), "
    "wardrobe/props in a log, match cuts on movement. 5) Sound: "
    "one voice profile (warm child, slight lisp), all dialogue "
    "in one session, lip-sync to waveform, room tone throughout, "
    "music -12dB under speech. 6) QC per shot: ear tip, hoodie "
    "and eye colour; upscale 2x, 24fps, deflicker, H.264 1080p. "
    "7) Drift fix: re-anchor, lower motion, shorten shot, never "
    "re-roll the character."
)
LIMIT = 1000


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def audit(text: str) -> dict:
    """Small deterministic audit of the entry's shape."""
    words = text.split()
    return {
        "chars": len(text),
        "words": len(words),
        "steps": sum(1 for n in range(1, 8) if f"{n})" in text),
        "digest": digest(text),
    }


def main(argv: list[str]) -> int:
    text = entry_text()
    if "--selftest" in argv:
        again = entry_text()
        assert again == text and digest(again) == digest(text)
        report = audit(text)
        assert report["chars"] == len(text) and report["steps"] == 7
        print(f"selftest ok: {len(text)}/{LIMIT} chars, "
              f"{report['words']} words, digest {digest(text)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)}/{LIMIT} chars, digest {digest(text)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
