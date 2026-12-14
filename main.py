"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    'FORMULA (swap [PRODUCT]+[FINISH] only): "Studio e-commerce photo of '
    '[PRODUCT] in [FINISH], front facing camera, centered, [FRAME: square, '
    'fills 75%], on [BACKGROUND: curved matte warm-white backdrop], '
    '[ANGLE: 45° three-quarter at product height], [LENS: 85mm f/8, '
    'sharp], [LIGHTING: 5500K softbox upper-left, fill card right, 2:1, '
    'no glare], [STYLE: minimal catalog], soft contact shadow, true '
    'color, no hands/props/text."\n'
    'EXAMPLE: "Studio e-commerce photo of ceramic mug in matte sage, '
    'handle turned 30° right, centered, square, fills 75%, on curved '
    'matte warm-white backdrop, 45° three-quarter at mug height, 85mm '
    'f/8, sharp, 5500K softbox upper-left, fill card right, 2:1, no '
    'glare, minimal catalog style, soft contact shadow, true color, no '
    'hands/props/text."'
)


def validate_entry(entry: str) -> None:
    """Fail loudly if the entry violates the bounty length limits."""
    char_count = len(entry)
    word_count = len(entry.split())
    if not 1 <= char_count <= 780:
        raise ValueError(
            f"entry must be 1-780 characters, got {char_count}"
        )
    if word_count >= 120:
        raise ValueError(
            f"entry must be under 120 words, got {word_count}"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
