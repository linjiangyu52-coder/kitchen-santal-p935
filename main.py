#!/usr/bin/env python3
"""Write a beginner Santal 33-inspired perfume recipe to /output/entry.txt.

The angle: build the woody base first and add the bright, volatile
cardamom last, so a first-time maker can smell what each layer does.
All amounts are grams for one 100 g batch; dilute materials are named
with their strength so the bottle a beginner buys matches the recipe.
The formula prints as one compact line to keep the entry well inside
the 1000-character gate without cutting any step or warning.
"""

import os
import sys

TITLE = "Cardamom Last: A 100 g Kitchen Santal"

# (ingredient as bought, grams) -- must total exactly 100 g.
INGREDIENTS = [
    ("perfumer's alcohol (96%)", 85.0),
    ("sandalwood oil", 5.0),
    ("ambrox (10% in DPG)", 2.5),
    ("cedarwood oil", 1.8),
    ("leather accord", 1.6),
    ("iris butter (10% in DPG)", 1.5),
    ("papyrus/cypriol oil", 1.0),
    ("violet leaf absolute (1% in DPG)", 1.0),
    ("cardamom oil", 0.6),
]

NOTES = [
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
]

STEPS = (
    "With a 0.1 g scale, glass bottle and pipette: 1) Pour in the "
    "alcohol; stir in ambrox and iris until clear -- this powdery base "
    "is the Santal 33 signature. 2) Swirl in sandalwood, cedarwood, "
    "leather and papyrus. 3) Add violet, then cardamom last so its "
    "green sparkle stays on top. Cap, shake 30 seconds. Macerate "
    "4 weeks in a dark cupboard, shaking gently every few days; judge "
    "it on a paper strip, not from the bottle. If cloudy, rest 48 hours "
    "and filter through a coffee filter into a spray bottle. "
    "Safety: patch-test before wearing -- one drop on the inner elbow, "
    "wait 24 hours, and skip it if you get itching or redness. Keep "
    "away from flames and eyes; stop if irritation appears."
)


def build_entry():
    formula = "; ".join(
        "%s %.1f g" % (name, grams) for name, grams in INGREDIENTS
    )
    return "%s\n\nWeigh for 100 g: %s.\n\n%s\n" % (TITLE, formula, STEPS)


def validate(text):
    total = sum(grams for _, grams in INGREDIENTS)
    assert abs(total - 100.0) < 1e-9, "ingredients total %s g" % total
    assert 1 <= len(text) <= 1000, "entry is %d characters" % len(text)
    assert text.strip(), "entry is blank"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, "missing note: " + note
    for name, grams in INGREDIENTS:
        assert "%.1f g" % grams in text, "missing amount for " + name
    # The base must be built before the cardamom goes in.
    assert text.index("ambrox and iris") < text.index("cardamom last")
    assert "4 weeks" in text, "curing time missing"
    assert "patch-test" in lowered, "patch-test warning missing"
    assert "24 hours" in text and "inner elbow" in text
    return len(text)


def main(argv):
    text = build_entry()
    count = validate(text)
    if "--check" in argv:
        print("ok: %d characters, ingredients total 100.0 g" % count)
        print(text)
        return 0
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, count))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
