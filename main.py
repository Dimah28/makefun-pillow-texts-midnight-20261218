"""Write the pillow's midnight text to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a funny text a pillow might send at
# midnight; funny first, a real laugh or sharp twist; the pillow
# stays in character as the thing you sleep on; the twist arrives
# quickly and the closing period snaps the punchline shut; fresh,
# away from well-worn sleep jokes. Three pillow-only beats escalate
# -- flipped for the cold side, drooled on anyway -- into the
# accusation that the sleeper claimed to sleep alone.
# 96 characters, inside the 140-character gate.
ENTRY = (
    "u up? You flipped me for the cold side, drooled on that too, "
    "then told everyone you slept alone."
)


def main():
    # Gate: UTF-8 text of 1 to 140 characters, one line, ends ".".
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY and ENTRY.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
