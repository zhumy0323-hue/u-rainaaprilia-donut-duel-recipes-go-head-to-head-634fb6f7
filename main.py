import os

# Entry: brown-butter maple donut recipe for eight, with dough, glaze and five steps.
ENTRY = "\n".join([
    "Brown-Butter Maple Donuts - makes 8.",
    "Dough: 320g bread flour, 7g instant yeast, 50g sugar, 5g salt, 120ml warm whole milk (40C), 1 egg, 40g soft butter, 5ml vanilla extract.",
    "Glaze: 120g icing sugar, 30ml maple syrup, 15ml milk, pinch of salt; 30g toasted pecans, chopped.",
    "1. Whisk flour, yeast, sugar and salt. Add milk, egg and vanilla; knead 8 minutes until smooth, then knead in the butter for 2 minutes.",
    "2. Cover and rise 60 minutes at about 24C until doubled in size.",
    "3. Roll to 1.5cm thick, cut eight 8cm rings with 2.5cm holes, and rest 30 minutes until puffy.",
    "4. Heat oil to 175C and fry 60 seconds per side until deep gold; drain 2 minutes on a rack.",
    "5. Whisk the glaze smooth, dip the tops, scatter pecans, and eat within 4 hours.",
])


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
