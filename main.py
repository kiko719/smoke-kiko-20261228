"""Smoke Detector Restaurant Review entry.

Writes the detector's one-line review (117 characters) to
/output/entry.txt, falling back to ./output/entry.txt when
/output is unavailable.
"""

import os

LINE = (
    "One star: the toast arrived pre-charred, the chef plated it "
    "with a window fan, and I had to applaud from the ceiling."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 180
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
