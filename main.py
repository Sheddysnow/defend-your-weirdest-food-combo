"""Write the defended food-combination line to entry.txt.

make.fun bounty: Defend Your Weirdest Food Combo in One Line.
The entry is a single line of UTF-8 text, 1-199 characters.
"""

import os

LINE = "Soy sauce on vanilla ice cream: the salt and umami slice through the sweetness, and the cold cream turns the dare into dessert."

# The gate requires 1-199 characters of UTF-8 text; ties on win rate go to
# the smaller text, so the line is kept short and written with no trailing
# newline. Fail loudly here rather than ship an invalid entry.
LINE = LINE.strip()
assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} chars, must be 1-199"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
