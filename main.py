"""Last Slice, One Line — entry writer.

Writes a single line in the voice of the last slice of pizza nobody took
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = (
    "Four days in this box. Every time the fridge light comes on, "
    "somebody takes the milk \u2014 tonight the leftovers and I are unionising."
)


def main():
    # Gate: 1-140 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert 1 <= len(written) <= 140, "written length outside 1-140"


if __name__ == "__main__":
    main()
