# Colour Extraction & WCAG Contrast Reference

Docs-only companion for `brand-guideline`. For the standalone Python script (`colours.py`) and the full 14-page `khatta` demo example, see the source repository: <https://github.com/ayushnawghane/brand-guideline-skill>.

## Palette extraction method

1. Normalize EXIF orientation on every moodboard image and composite any transparency over a white background.
2. Resize each image to the same dimensions (e.g. `160x160`) and tile them into a single RGB contact sheet so every image gets equal weight regardless of original size.
3. Quantize the contact sheet into `n` colours (default `8`) using median-cut with k-means refinement.
4. Report each cluster as `HEX`, `rgb(r, g, b)`, and share of total pixels (`%`). Treat averaged clusters as starting points — inspect the images by eye for small high-impact accents.

## WCAG contrast ratio check

Convert each 8-bit sRGB channel `v` (`0..255`) to linear light `c`:

- `s = v / 255`
- If `s <= 0.04045`: `c = s / 12.92`
- Else: `c = ((s + 0.055) / 1.055) ^ 2.4`

Compute relative luminance:

- `L = 0.2126 * R + 0.7152 * G + 0.0722 * B`

Given lighter luminance `L1` and darker luminance `L2`:

- `ratio = (L1 + 0.05) / (L2 + 0.05)`

Round **down** to 2 decimal places (`floor(ratio * 100) / 100`) so a failing pair never prints as a pass:

- `>= 4.50:1` — body text
- `>= 3.00:1` — large text only (`24px+` regular or `19px+` bold)
- `< 3.00:1` — decoration only
