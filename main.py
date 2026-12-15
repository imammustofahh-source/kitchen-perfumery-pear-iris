# Kitchen perfumery entry: inspired-by blend with original proportions, weighed in grams.
import os

# Ingredient weights in grams; verified below against the stated total.
weights_g = [0.6, 1.2, 1.5, 0.9, 0.8, 1.0, 1.0, 0.5, 0.5, 22.0]
assert round(sum(weights_g), 1) == 30.0, sum(weights_g)

ENTRY = """Pear, Iris, Praline: 30g Kitchen Blend

Inspired-by only, from public La Vie Est Belle notes; not the proprietary formula.
TOP: blackcurrant 0.6g + pear 1.2g
HEART: iris 1.5g + jasmine 0.9g + orange blossom 0.8g
BASE: praline 1.0g + vanilla 1.0g + patchouli 0.5g + tonka 0.5g
CARRIER: perfumer's alcohol 22.0g
TOTAL: 30.0g (0.6+1.2+1.5+0.9+0.8+1.0+1.0+0.5+0.5+22.0 = 30.0)

METHOD:
1. Put a clean 30ml glass bottle on a 0.1g scale and tare it.
2. Add base, then heart, then top, weighing slowly and swirling gently after each layer.
3. Add perfumer's alcohol last, cap tightly, shake 30 seconds until evenly mixed.
4. Label with the date; store cool and dark, away from sunlight.
MACERATION: rest 14 days, shake daily, test on a paper strip on days 7 and 14; pear softens as iris-praline turns rounder.
SAFETY: patch-test a tiny amount on your inner elbow for 24 hours first; stop if skin itches, reddens, or burns.
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars={len(ENTRY.strip())} grams={sum(weights_g):.1f}")


if __name__ == "__main__":
    main()
