import os
from pathlib import Path

ENTRY = (
    "Name: Pocket Volcano\n"
    "Hook: You are a young volcano god who slides tectonic plates to pour lava into villages begging for fertile soil, without roasting their temple.\n"
    "Core loop: In the first thirty seconds you slide three plates to bend a lava stream around the temple into a village's fields, watch it plant and cheer, then a second village begs from the far shore as the wind rises.\n"
    "Why replay: Every run deals a fresh island, new village requests and a new wind, and villages you save unlock stranger plates — a trampoline plate, a magnet plate — so run one hundred still poses a puzzle run one never did."
)


def check_entry(text):
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError(f"entry must have exactly 4 lines, got {len(lines)}")
    if len(text) > 800:
        raise ValueError(f"entry must be at most 800 characters, got {len(text)}")
    words = len(text.split())
    if words > 120:
        raise ValueError(f"entry must be at most 120 words, got {words}")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")


def main():
    check_entry(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
