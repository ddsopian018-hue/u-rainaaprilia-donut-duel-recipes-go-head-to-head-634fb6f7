#!/usr/bin/env python3
"""Donut Duel entry: writes a complete, beginner-proof donut recipe.

The grader runs this program and reads /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The recipe must be 1-1000 characters.
"""

import os

RECIPE = """Brown-Butter Cardamom Donuts with Espresso Glaze - makes 12.

Dough: 500g bread flour, 7g instant yeast (2 1/4 tsp), 60g sugar, 8g salt, 1 1/2 tsp ground cardamom, 2 eggs, 200ml warm whole milk (40C), 60g brown butter, cooled, 1 tsp vanilla extract.
Glaze: 120g icing sugar, 30ml strong espresso, cooled, 15g melted butter, pinch of salt.

1. Brown the butter 3 min until nutty; cool 10 min.
2. Mix flour, yeast, sugar, salt and cardamom. Add eggs, milk, vanilla and butter; knead 8 min until smooth and elastic.
3. Cover and rise 60-75 min until doubled in size.
4. Roll 1.5cm thick; cut 12 rings with an 8cm cutter and a 3cm hole. Rest 30-40 min until puffy (poke test: the dent springs back slowly).
5. Heat oil to 175C. Fry 3 at a time, 60-75 sec per side, until deep gold. Hold the oil at 175-180C: cooler makes greasy donuts, hotter leaves raw centres.
6. Drain 2 min on a wire rack.
7. Whisk the glaze smooth; dip the tops of the warm donuts and let set 10 min. Best eaten the same day."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
