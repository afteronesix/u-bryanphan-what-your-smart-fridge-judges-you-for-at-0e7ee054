"""Write the smart fridge's 2 AM group-chat line to entry.txt.

Voice choice: the fridge as a dry group-chat narrator reporting on its
human like a nature documentary. The betting-pool escalation gives the
leftovers agency and makes the cheese's win the punchline, so the
judgment feels observed rather than stated. One line, one read.
"""

import os

LINE = (
    "Fourth visit at 2 AM and you still haven't chosen — "
    "the leftovers started a betting pool, and the cheese just won."
)


def main():
    # Guard the one-line gate: non-empty, single line, within length.
    assert 0 < len(LINE) <= 200 and "\n" not in LINE, "entry must be one short line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
