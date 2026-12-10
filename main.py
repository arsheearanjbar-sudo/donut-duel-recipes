#!/usr/bin/env python3
"""Write the Donut Duel entry recipe to the output directory."""

import os
import shutil
from pathlib import Path

RECIPE = """Cardamom-Orange Honey Donuts (12)
Dough: 500g bread flour, 240ml milk (40°C), 7g instant yeast, 50g sugar, 6g salt, 1 tsp cardamom, 2 eggs (100g), 1 tsp vanilla, 60g soft butter; ~1L neutral oil.
1. Whisk milk, yeast, sugar; rest 5 min till foamy. Add all but butter/oil; mix shaggy. Knead 5 min, work in butter gradually, knead 5-7 min till smooth, elastic, slightly tacky.
2. Cover; rise warm 60-75 min, till doubled.
3. Roll 1.5cm thick on floured surface. Cut twelve 8cm rings (3cm holes); reroll scraps once. On floured parchment squares, cover, proof 30-40 min till puffy; fingertip dent springs back slowly.
4. Heat 5cm oil to 175°C/350°F. Lower in on parchment, peel off with tongs. Fry 2-3 at once, 60-90 sec/side, deep golden, oil 170-180°C. Drain on rack 2 min. A pale ring round the middle means proofed right.
Glaze: whisk 200g icing sugar, 45ml milk, 20g honey, zest of 1 orange, pinch salt till pourable. Dip warm tops, set 10 min. Eat same day.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for entry in output_dir.iterdir():
        if entry.is_dir() and not entry.is_symlink():
            shutil.rmtree(entry)
        else:
            entry.unlink()
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
