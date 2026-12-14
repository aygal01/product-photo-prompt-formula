#!/usr/bin/env python3
"""Write one reusable studio product-photo prompt formula plus a filled example.

Every photographic decision is a labelled slot with a locked default, so a
seller only swaps the product (and, if wanted, surface/background/prop).
"""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo, [PRODUCT+material/color] centered, "
    "70% square frame, on [SURFACE: matte stone], seamless "
    "[BACKGROUND: warm-white]; [ANGLE: 45° three-quarter, above]; "
    "[LENS: 85mm f/8, sharp front-to-back]; [LIGHTING: big softbox "
    "upper-left, bounce-card right, faint rim]; [STYLE: clean premium minimal]; "
    "[PROPS: one blurred scale prop]; soft contact shadow, true color, "
    "readable label. Negative: hands, text, watermark, glare, clutter, "
    "distortion.\n"
    "EXAMPLE: Amber glass honey jar, gold lid, on oak board, cream "
    "backdrop, 45° three-quarter above, 85mm f/8 sharp front-to-back, "
    "large softbox upper-left, bounce-card right, rim light, clean "
    "premium minimal, blurred honey dipper, soft shadow, true color, "
    "readable label; no hands, text, watermark, glare, clutter."
)


def main() -> None:
    """Write the entry to /output/entry.txt, falling back to stdout."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
