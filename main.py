#!/usr/bin/env python3
"""Write the one-line cat entry to /output/entry.txt.

Deterministic, standard library only.
"""

from pathlib import Path

LINE = "Miso steals one sock a day, hides it under the couch, and at 4 a.m. yowls at the bedroom door like a landlord collecting rent he invented."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1..200 chars, got {len(LINE)}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly LINE with no trailing newline.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
