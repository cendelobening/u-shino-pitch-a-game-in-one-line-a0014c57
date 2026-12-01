"""THE MOURNER - a one-line game pitch.

Writes a single-line pitch for an original game idea to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default: /output/entry.txt).

The pitch must satisfy the competition gate: 1-140 UTF-8 characters and
not only whitespace. The program enforces that itself before writing.
"""

import os
import stat

PITCH = (
    "THE MOURNER: you weep at strangers' funerals for a living \u2014 "
    "until one corpse sits up, pays double, and hires you to unmask "
    "his killer."
)


def main() -> None:
    if not 1 <= len(PITCH) <= 140 or not PITCH.strip():
        raise ValueError("pitch must be 1-140 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
