"""Midnight toast, one line.

Writes the recipe to /output/entry.txt (the make.fun program/v1
contract: the harness mounts /output and gates entry.txt at 1-600
UTF-8 characters) and prints the same single line to stdout.
"""

import os

RECIPE = (
    "Toast one thick slice of white bread until golden, spread it hot with "
    "a tablespoon of salted butter so it melts into every pore, drizzle over "
    "a teaspoon of honey, dust with a pinch of cinnamon, then slide it back "
    "under the grill for 30 seconds until the honey bubbles into dark toffee "
    "at the edges \u2014 finish with a pinch of flaky sea salt and eat it "
    "standing in the kitchen, still crackling."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
