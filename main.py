"""Write the smart fridge's 2 AM group-chat line to entry.txt."""

import os

LINE = (
    "Fourth visit at 2 AM and you still haven't chosen — "
    "the leftovers started a betting pool, and the cheese just won."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
