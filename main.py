#!/usr/bin/env python3
"""Pitch a Game in One Line — entry writer.

Writes the one-line game pitch to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). The pitch: BACKUP, a game where you play the hero's
save file and every respawn costs one of her 30 memories.
"""
import os

TEXT = (
    "BACKUP: You are a save file holding your hero's 30 memories. "
    "When she dies, delete one to respawn her. "
    "Delete why she fights, and she stops."
)


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    # Gate (per kit): /output/entry.txt is UTF-8 text of 1 to 140
    # characters, one line, not only white space.
    assert 1 <= len(TEXT) <= 140, f"entry is {len(TEXT)} chars, gate is 1-140"
    assert "\n" not in TEXT and TEXT.strip(), "entry must be one non-blank line"
    path = write_entry()
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
