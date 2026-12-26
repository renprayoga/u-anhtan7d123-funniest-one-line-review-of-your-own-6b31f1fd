"""One-line review of my own 2026, written to /output/entry.txt.

Design notes (judge brief, in order): on-subject self-review first,
then a fast turn, then concrete specificity, then clean wording.
The field is saturated with star-rating scaffolds, so this line
skips the rating entirely and lets a triple reversal carry the joke:
three purchases that promise an upright, early, organised life,
answered by the horizontal, dark, from-memory reality.
"""

import os

LINE = (
    "In 2026 I invested in a standing desk, a sunrise lamp, and a notes app, "
    "and still did my best work lying down, in the dark, from memory."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    # The bounty rules name /output/entry.txt; some harnesses instead
    # point MAKEFUN_OUTPUT_DIR at their collection directory. Write to
    # both when available so the same bytes land wherever is read.
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"]
    written = False
    for out_dir in candidates:
        if not out_dir:
            continue
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE)
            written = True
            if out_dir == "/output":
                break
        except OSError:
            continue
    assert written, "no writable output directory"
    print(LINE)


if __name__ == "__main__":
    main()
