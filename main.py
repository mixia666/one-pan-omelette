"""Write one complete omelette recipe to /output/entry.txt.

Exact amounts, step-by-step cooking with times and heat, two
variations and three tips -- all in plain text, under 1000 chars.
"""

import os
import sys

# One-pan omelette for one: brown butter, three eggs, cheddar and
# chives. The recipe is kept as data -- header, ingredients, timed
# steps, filling swaps and tips -- and assembled at the end, so each
# part can be checked on its own.
TITLE = "One-Pan Omelette (serves 1)"

INGREDIENTS = [
    "3 eggs",
    "1 tbsp butter",
    "2 tbsp milk",
    "30g grated cheddar",
    "1 tbsp chopped chives",
    "salt",
    "pepper",
]

STEPS = [
    "Whisk eggs, milk and a pinch of salt 30 sec until uniform.",
    "Melt butter in a 20cm pan over medium heat 1 min, until foaming.",
    "Pour in eggs, stir gently 20 sec, then leave to set 40 sec.",
    "Scatter cheddar and chives over one half, fold, cook 30 sec.",
    "Slide onto a plate, rest 30 sec, season.",
]

# Each variation swaps the filling; the base method stays the same.
VARIATIONS = [
    ("mushroom-spinach",
     "swap cheddar for 40g sauteed mushrooms and a handful of spinach"),
    ("smoked salmon",
     "swap cheese for 30g salmon and dill, skip the chives"),
]

TIPS = [
    "Room-temperature eggs cook evenly.",
    "Pull the pan off the heat just before the eggs look done -- "
    "they finish on residual heat.",
    "Never brown the butter; foaming, not sizzling, keeps it golden.",
]

FALLBACK_TARGET = "/output/entry.txt"


def build_recipe():
    lines = [TITLE, ", ".join(INGREDIENTS) + "."]
    lines += [f"{i + 1}. {step}" for i, step in enumerate(STEPS)]
    lines.append("Variations: " + "; ".join(
        f"{name} -- {swap}" for name, swap in VARIATIONS) + ".")
    lines.append("Tips: " + " ".join(
        f"{i + 1}) {tip}" for i, tip in enumerate(TIPS)))
    return "\n".join(lines)


def check_recipe(text):
    assert text.strip(), "recipe must not be blank"
    assert 1 <= len(text) <= 1000, "recipe must be 1 to 1000 characters"
    assert "Variations:" in text, "recipe needs two variations"
    assert "mushroom-spinach" in text and "smoked salmon" in text, \
        "recipe needs both variations by name"
    assert "Tips:" in text, "recipe needs three tips"
    assert all(f"{i})" in text for i in (1, 2, 3)), \
        "recipe needs all three numbered tips"
    steps = [ln for ln in text.splitlines() if ln[:2] in
             ("1.", "2.", "3.", "4.", "5.")]
    assert len(steps) == 5, "recipe needs exactly five numbered steps"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    recipe = build_recipe()
    check_recipe(recipe)
    store(destination(sys.argv), recipe)


if __name__ == "__main__":
    run()
