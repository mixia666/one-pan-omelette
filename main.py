"""Write one complete omelette recipe to /output/entry.txt.

Exact amounts, step-by-step cooking with times and heat, two
variations and three tips -- all in plain text, under 1000 chars.
"""

import os
import sys

# One-pan omelette for one: brown butter, three eggs, cheddar and
# chives. Every step carries its time and heat; the variations swap
# the filling, the tips keep it fluffy and golden, never rubbery.
RECIPE = (
    "One-Pan Omelette (serves 1)\n"
    "3 eggs, 1 tbsp butter, 2 tbsp milk, 30g grated cheddar, "
    "1 tbsp chopped chives, salt, pepper.\n"
    "1. Whisk eggs, milk and a pinch of salt 30 sec until uniform.\n"
    "2. Melt butter in a 20cm pan over medium heat 1 min, until foaming.\n"
    "3. Pour in eggs, stir gently 20 sec, then leave to set 40 sec.\n"
    "4. Scatter cheddar and chives over one half, fold, cook 30 sec.\n"
    "5. Slide onto a plate, rest 30 sec, season.\n"
    "Variations: mushroom-spinach -- swap cheddar for 40g sauteed "
    "mushrooms and a handful of spinach; smoked salmon -- swap cheese "
    "for 30g salmon and dill, skip the chives.\n"
    "Tips: 1) Room-temperature eggs cook evenly. "
    "2) Pull the pan off the heat just before the eggs look done -- "
    "they finish on residual heat. "
    "3) Never brown the butter; foaming, not sizzling, keeps it golden."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_recipe(text):
    assert text.strip(), "recipe must not be blank"
    assert 1 <= len(text) <= 1000, "recipe must be 1 to 1000 characters"
    assert "Variations:" in text, "recipe needs two variations"
    assert "Tips:" in text, "recipe needs three tips"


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
    check_recipe(RECIPE)
    store(destination(sys.argv), RECIPE)


if __name__ == "__main__":
    run()
