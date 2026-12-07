"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""
import hashlib
import os

ENTRY = """LOCKED-3 FORMULA
CHARACTER: verbatim in every prompt: 'Milo, small orange tabby, big green eyes, blue knitted scarf.' Seed 4177. milo_ref.png = first frame every scene; only action changes.
TEMPLATE: 'Pixar-style 3D, soft warm light, [SHEET] [ACTION+CAMERA]' + seed 4177, 9:16, 24fps, motion 4/10. Never reword it.
TOOLS: Midjourney v6 stills > Runway Gen-4 img-to-video, 5s clips, motion brush Milo+lantern > ElevenLabs 'Warm Kitten' 0.45, 1 voice ID > CapCut 1080x1920, 24fps.
SOUND: rain loop -18dB every scene; same 4-bar piano, 60bpm; Milo's meow = one take reused in S2+S3; SFX frozen pre-render.
WORKFLOW: sheet > stills > clips > voice > mix > QC 0/2.5/5s: eyes, scarf, seed; mismatch: re-roll same seed.
SCENES: S1 rain walk, lantern unlit, low follow, rain only. S2 lantern gold, rain to sparkles, piano in, meow 1. S3 friends, one umbrella, shared light, full motif, same meow.
CARRY-OVER: each clip ends on next clip's first frame; last frame = next reference; log seed+settings/scene."""

EXPECTED_CHARS = 998  # measured run: entry.txt is 998 chars incl. trailing newline
EXPECTED_SHA256 = "80e2323af6438cabe57f99f0788f70c0e660c4f1d4fdd56c3cf426d11fb3881f"


def main():
    text = ENTRY.strip() + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    raw = text.encode("utf-8")
    print("chars:", len(text))
    print("bytes:", len(raw))
    print("sha256:", hashlib.sha256(raw).hexdigest())
    assert 1 <= len(text) <= 1000, "gate: entry must be 1-1000 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    if EXPECTED_CHARS:
        assert len(text) == EXPECTED_CHARS, "char count changed"
    if EXPECTED_SHA256:
        assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256, "hash changed"
    print("OK: entry.txt written and within gate")


if __name__ == "__main__":
    main()
