"""Brown Butter, Lemon Zest — one-line recipe for the perfect pancakes.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt for the make.fun judge.
"""

import os

LINE = "250g flour to 300ml buttermilk, 2 tsp baking powder + 1/2 tsp soda, 2 eggs, 30g melted butter; rest 10 min, medium pan, flip when bubbles pop and edges set, 1 min more; brown butter, lemon zest."

def output_dir():
    """Pick the first usable output directory, in judge-preference order."""
    candidates = [
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "output"),
        os.getcwd(),
    ]
    for candidate in candidates:
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return os.getcwd()


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
