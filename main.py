#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun entry.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Deterministic: the same text on every run, no network, no randomness.
"""

import os

RECIPE = """THE 90-SECOND FOLD (serves 1)
Cold butter in a hot pan sounds wrong. It is the trick: melting slowly, it bastes the eggs, so 90 seconds gives a golden, fluffy omelette, never rubbery.
NEED: 3 large eggs, 1 tbsp milk, 1/4 tsp salt, pinch pepper, 1 tbsp cold butter, 2 tbsp Gruyere, 1 tbsp chives. 20cm non-stick pan.
1. Whisk eggs, milk and salt 20 sec, till no white streaks.
2. Heat pan medium-high 60 sec, till a water drop sizzles.
3. Add butter; once it foams (20 sec), pour in eggs.
4. Stir slowly 20 sec, then stop; let base set 30 sec.
5. Scatter cheese and chives on top; tilt, fold in thirds; slide out. Rest 30 sec.
VARIATIONS
- Miso morning: 1 tsp white miso whisked in; mozzarella, spring onion.
- Kimchi melt: fold in 2 tbsp chopped kimchi and 2 tbsp cheddar; sesame on top.
TIPS
1. Salt before whisking, never after; it keeps the curd tender.
2. Pull the pan off 10 sec early; eggs finish on the plate.
3. Butter browning first? Pan too hot - wipe out, start again.
"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate range"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
