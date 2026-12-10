#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at home
from its public notes to /output/entry.txt.

The recipe is a fixed, deterministic string: no randomness, no time, no
network, no input files. Running this program twice produces byte-identical
output.

Formula (10 ml concentrate, 200 drops; percentages sum to 100):
  Ambroxan 10%              3.1 ml (62 drops)  31%  - ambergris/amberwood spine
  Cedarwood Atlas           1.5 ml (30 drops)  15%  - dry woody anchor
  Fir balsam absolute 10%   1.0 ml (20 drops)  10%  - balsamic base
  Jasmine absolute 10%      1.0 ml (20 drops)  10%  - top floral
  Ethyl maltol 10%          1.0 ml (20 drops)  10%  - burnt-sugar sweetness
  Amberwood 10%             0.8 ml (16 drops)   8%  - heart amber
  Saffron tincture 10%      0.6 ml (12 drops)   6%  - leathery top spice
  Ambergris tincture 3%     0.6 ml (12 drops)   6%  - salty amber heart
  Oakmoss absolute 10%      0.4 ml (8 drops)    4%  - mossy base
  Total                    10.0 ml (200 drops) 100%

Dilution: 2 ml concentrate + 8 ml perfumer's alcohol = 20% eau de parfum.
Oakmoss in the finished spray: 0.4 ml x 10% / 10 ml x 20% = 0.08%,
under the IFRA Category 4 leave-on limit of 0.1%.
"""

import os

ENTRY = """Baccarat Rouge 540 - Home Recipe (inspired-by, not the commercial formula)

CONCENTRATE (10 ml): Ambroxan 10% 3.1 ml (62 drops); cedarwood Atlas 1.5 ml (30); fir balsam absolute 10% 1.0 ml (20); jasmine absolute 10% 1.0 ml (20); ethyl maltol 10% - the burnt-sugar note - 1.0 ml (20); amberwood 10% 0.8 ml (16); saffron tincture 10% 0.6 ml (12); ambergris tincture 3% 0.6 ml (12); oakmoss absolute 10%, low-atranol, 0.4 ml (8). Total 10.0 ml / 200 drops. Source: perfumery suppliers (Perfumer's Apprentice, Pell Wall).

MIX in listed order into amber glass, swirling after each. DILUTE: 2 ml concentrate + 8 ml perfumer's alcohol = 20% eau de parfum. MACERATE 4-6 weeks, cool and dark, shaking weekly; chill 48 h, filter, rest 48 h.

WEAR: 1-2 sprays on pulse points - it is potent, start with one. Ready when the alcohol edge is gone and saffron has softened into sweet woods on a test strip. STORE in amber glass, cool and dark; patch-test first. Oakmoss stays under the 0.1% IFRA leave-on limit."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
