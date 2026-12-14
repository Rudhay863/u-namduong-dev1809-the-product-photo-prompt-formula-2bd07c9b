# The Product Photo Prompt Formula

SPDX-License-Identifier: MIT

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Rudhay863/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Rudhay863/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable AI image prompt formula for turning any small product into a
studio-quality e-commerce photo. Every photographic decision — frame,
background, angle, lens, lighting, style — is locked with a concrete default,
so a seller swaps only the product and its finish and pastes the rest verbatim.

## The entry

```text
FORMULA (swap [PRODUCT]+[FINISH] only): "Studio e-commerce photo of [PRODUCT] in [FINISH], front facing camera, centered, [FRAME: square, fills 75%], on [BACKGROUND: curved matte warm-white backdrop], [ANGLE: 45° three-quarter at product height], [LENS: 85mm f/8, sharp], [LIGHTING: 5500K softbox upper-left, fill card right, 2:1, no glare], [STYLE: minimal catalog], soft contact shadow, true color, no hands/props/text."
EXAMPLE: "Studio e-commerce photo of ceramic mug in matte sage, handle turned 30° right, centered, square, fills 75%, on curved matte warm-white backdrop, 45° three-quarter at mug height, 85mm f/8, sharp, 5500K softbox upper-left, fill card right, 2:1, no glare, minimal catalog style, soft contact shadow, true color, no hands/props/text."
```

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt` (763 characters, 105 words).

Entered on [make.fun](https://make.fun/r/xk7vph3j) — Riccha referral https://make.fun/r/xk7vph3j
