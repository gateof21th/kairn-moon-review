#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the Moon's voice to
/output/entry.txt.
"""
from pathlib import Path

LINE = (
    "Four billion years pulling your tides, and all I got was light "
    "pollution, love songs, and six visits, none since 1972. Ghosted."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate checks: single line, 1-140 chars, UTF-8, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 140, f"length {len(LINE)} out of 1..140"
    assert LINE.strip(), "must not be only whitespace"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    # Key elements: concrete Moon-specific observation + sting.
    lowered = LINE.lower()
    for element in ("four billion years", "tides", "light pollution", "1972", "ghosted"):
        assert element in lowered, f"missing key element: {element}"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
