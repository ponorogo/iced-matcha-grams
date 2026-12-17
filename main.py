#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry deterministically (stdlib only)."""
import os
from pathlib import Path

ENTRY = """The Perfect Iced Matcha Latte in Grams

One 350 ml glass. Ratio: 4 g matcha : 60 g water : 150 g milk : 12 g syrup.

- 4 g ceremonial-grade matcha, sifted
- 60 g water at 75°C (167°F)
- 150 g cold whole milk
- 12 g simple syrup (1:1), or 10 g agave
- 120 g large ice cubes

Whisk
1. Sift matcha into a bowl. Add 15 g water; whisk to a smooth paste.
2. Add remaining 45 g water. Whisk briskly in an M/W motion 20-30 seconds, until glossy with fine foam.

Layer
3. Stir syrup into milk in the glass; add ice.
4. Pour matcha slowly over a large cube (or spoon back) so it floats green over white. Stir once before drinking.

Sharp tip: never use boiling water. At 75°C matcha stays sweet and vivid; at 100°C it turns bitter and dull — no syrup fixes that. Large cubes chill with less melt, so the last sip tastes like the first.

Adjust: stronger = 5 g matcha + 70 g water; less sweet = 6 g syrup; richer = swap 30 g milk for 30 g cream.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
