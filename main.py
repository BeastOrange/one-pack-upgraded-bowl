import os
from pathlib import Path

RECIPE = """Brown-Butter Tomato & Cider Noodles

1 pack (85g) instant noodles, 3/4 packet.
Broth boost: 1 tbsp butter, 1 tbsp tomato paste, 2 minced garlic cloves, 1 tsp grated ginger, 1/4 tsp chili flakes, 400ml water, 1.5 tsp cider vinegar.
Protein: 85g ground pork.
Veg: 60g cabbage, 50g mushrooms (sliced).
Egg: 1 large.
Toppings: 2 tbsp scallions, 1 tbsp crushed peanuts.

1. Med-high: melt butter; brown pork & mushrooms 3m.
2. Med: fry paste, garlic, ginger, chili 1m till dark.
3. High: add water, cabbage, 3/4 packet; boil 2m.
4. Med-high: boil noodles 2m; lift to bowl.
5. Low: crack egg in broth; cover 2.5m.
6. Off heat: stir vinegar in; pour on noodles & top.

Variations: 1) Veg: 100g tofu + 1/2 tsp smoked paprika. 2) Peanut-lime: 1 tbsp peanut butter in broth + 2 tsp lime juice.
Tips: 1) Pull noodles 30s early before egg, never soggy. 2) Stir vinegar off heat to balance richness. 3) Skip 1/4 packet & top last for savoury crunch."""


def write_entry(text: str) -> None:
    """Write the entry text to /tmp first, then attempt /output/entry.txt."""
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise ValueError(f"Invalid entry length: {len(text)}")

    sandbox_path = Path("/tmp/entry.txt")
    sandbox_path.write_text(text, encoding="utf-8")

    try:
        os.makedirs("/output", exist_ok=True)
        Path("/output/entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    write_entry(RECIPE)
