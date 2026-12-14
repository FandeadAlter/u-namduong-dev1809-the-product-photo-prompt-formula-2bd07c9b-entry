"""Print the product-photo prompt formula and write it to entry.txt.

The entry is a reusable fill-in AI image prompt: ten photographic decisions
locked as bracketed slots with sensible defaults, so a seller swaps only
[PRODUCT] and [ACCENT], plus one filled example (a jar of chili crisp)
that resolves the slots in the same order. 105 words, under the 120-word
brief and the 780-character gate.
"""

import os

ENTRY = (
    'FORMULA\u2014swap [PRODUCT]+[ACCENT]: "Studio e-commerce photo of '
    "[PRODUCT: name/material/hero detail], centered on low matte "
    "[ACCENT: terracotta] pedestal; [BACKGROUND: seamless pale accent]; "
    "[ANGLE: eye-level three-quarter]; [LENS: 85mm f/8]; "
    "[LIGHT: warm soft window, left]; [SHADOW: soft, right]; "
    "[PROP: one, far edge]; [STYLE: minimal, true colors]; "
    '[FRAME: square, fills 70%]; no text/hands/clutter."\n'
    'EXAMPLE: "Small amber jar of chili crisp, glossy red oil, chili flakes, '
    "gold lid, blank cream label, centered on low matte terracotta pedestal; "
    "peach background; eye-level three-quarter angle; 85mm lens f/8; "
    "warm soft window light, left; soft shadow, right; three dried red "
    "chilies at far edge; minimal style, true colors; square frame, jar "
    'fills 70%; no text/hands/clutter."'
)


def main() -> None:
    assert len(ENTRY.split()) < 120, "entry must stay under 120 words"
    assert len(ENTRY) <= 780, "entry must fit the 780-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
