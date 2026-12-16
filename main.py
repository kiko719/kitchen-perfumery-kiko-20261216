"""Kitchen Perfumery entry: an original inspired-by perfume recipe.

Writes one short recipe to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Standard library only.
"""

import os
from pathlib import Path

# Weights are in grams, in 0.1 g steps a kitchen scale can read.
OILS = [
    ("lemon oil", 0.6),
    ("grapefruit oil", 0.5),
    ("mint oil", 0.3),
    ("ginger oil", 0.4),
    ("cedarwood oil", 0.6),
    ("sandalwood oil", 0.4),
    ("incense oil", 0.2),
]
ALCOHOL_G = 17.0
MAX_CHARS = 800


def build_recipe():
    oil_total = round(sum(weight for _, weight in OILS), 1)
    batch_total = round(oil_total + ALCOHOL_G, 1)
    weighed = ", ".join(f"{name} {weight:.1f}g" for name, weight in OILS)
    lines = [
        "Blue Kitchen, inspired by Bleu de Chanel, not its formula. "
        f"Makes {batch_total:.1f}g.",
        f"Weigh on a 0.1g scale into a clean glass bottle: {weighed} "
        f"(oils {oil_total:.1f}g). Add {ALCOHOL_G:.1f}g perfumer's "
        f"alcohol; total {batch_total:.1f}g.",
        "Mix: alcohol last, cap, label the date, roll gently 1 minute. "
        "Rest dark and cool 14 days, rolling daily the first week, "
        "then spray-test on paper.",
        "Bright citrus-mint first, ginger spark next, dry cedar, "
        "sandalwood and incense last.",
        "Safety: patch-test one dab on your inner arm, wait 24 hours "
        "before wider use, stop if it stings, and keep sprayed skin "
        "out of strong sun.",
    ]
    return "\n".join(lines)


def main():
    text = build_recipe()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, cap is {MAX_CHARS}")
    if not text.strip():
        raise ValueError("recipe is blank")
    oil_total = round(sum(weight for _, weight in OILS), 1)
    if oil_total != 3.0 or round(oil_total + ALCOHOL_G, 1) != 20.0:
        raise ValueError("gram weights do not add up to a 20.0g batch")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
