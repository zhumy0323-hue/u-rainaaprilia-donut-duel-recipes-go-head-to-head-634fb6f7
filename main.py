#!/usr/bin/env python3
"""Write the competition entry to the output directory.

The entry text is embedded in this file. It is written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). A local copy next to
this script is attempted on a best-effort basis only.
"""

import os

ENTRY = """Brown-Butter Maple Donuts - makes 8.
Dough: 320g bread flour, 7g instant yeast, 50g sugar, 5g salt, 120ml warm whole milk (40C), 1 egg, 40g soft butter, 5ml vanilla extract.
Glaze: 120g icing sugar, 30ml maple syrup, 15ml milk, pinch of salt; 30g toasted pecans, chopped.
1. Whisk flour, yeast, sugar and salt. Add milk, egg and vanilla; knead 8 minutes until smooth, then knead in the butter for 2 minutes.
2. Cover and rise 60 minutes at about 24C until doubled in size.
3. Roll to 1.5cm thick, cut eight 8cm rings with 2.5cm holes, and rest 30 minutes until puffy.
4. Heat oil to 175C and fry 60 seconds per side until deep gold; drain 2 minutes on a rack.
5. Whisk the glaze smooth, dip the tops, scatter pecans, and eat within 4 hours."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Best-effort local copy: the grading sandbox mounts the repo read-only,
    # so a failed local write must never fail the run.
    # Failures here are silently skipped; the run still exits 0.
    try:
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
