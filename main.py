"""Entry for the make.fun 2 AM Three-Ingredient Snack Recipe Contest.

Writes one recipe (567 characters, inside the 1-600 gate, exactly three
ingredients) to /output/entry.txt and prints it. Deterministic, no network.
"""

import os

ENTRY = """Spam-Fat Egg Rice (one pan, 7 minutes)
Ingredients: 1/2 can Spam, 1 egg, 1 cup cold cooked rice.
1. Dice the Spam small and fry it in a dry pan over medium-high heat for 3 minutes, until the edges go dark and crisp and the fat renders out.
2. Push it to one side, crack in the egg, and scramble it in the Spam fat for 30 seconds, still glossy.
3. Add the cold rice, break up the clumps, and toss everything for 2 minutes so the grains fry in the fat and pick up the crispy bits.
Eat straight from the pan: salty, crisp-edged, rich, and done before you're fully awake."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
