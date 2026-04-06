# Artist Asset Preparation Guide

This guide covers everything you need to prepare artwork files for our sticker products. Following these specs avoids revision cycles and ensures accurate prints.

---

## File Formats

| Priority | Format | When to Use |
|----------|--------|-------------|
| Preferred | **PNG** (raster) | Final print-ready files for Printful upload. Must be high resolution. |
| Preferred | **PDF** (vector) | When the design is fully vector-based. Preserves scalability. |
| Accepted | **AI / EPS** | Source files for archival. Not uploaded directly to Printful. |
| Accepted | **SVG** | Useful for cut paths and web use. Not used as the primary print file. |
| Not accepted | JPG / JPEG | Lossy compression degrades print quality. Do not deliver final art as JPG. |

Always deliver the **editable source file** (AI, PSD, or equivalent) alongside the print-ready export.

---

## Resolution and Dimensions

- **Minimum DPI:** 300 at final print size. 600 DPI is welcome for extra sharpness.
- **Color depth:** 8-bit per channel minimum. 16-bit is acceptable.

### Standard Sizes and Pixel Dimensions (at 300 DPI)

| Print Size | Pixels (W x H) |
|------------|-----------------|
| 2" x 2" | 600 x 600 px |
| 3" x 3" | 900 x 900 px |
| 4" x 4" | 1200 x 1200 px |
| 5.5" x 5.5" | 1650 x 1650 px |

For non-square designs, calculate pixel dimensions as: `inches x 300 = pixels` per side.

If designing at a larger canvas size (e.g., 12" x 12" at 300 DPI), that is fine. We will scale down. Do not design small and scale up.

---

## Transparency

- **Background must be transparent** for die-cut and kiss-cut stickers.
- Export as PNG with alpha channel enabled.
- Do not use a white rectangle behind the design -- the printer needs to distinguish between "white as a color" and "no background."
- If the design intentionally includes white elements (white text, white fills), that is fine. Just ensure the background layer itself is transparent.
- Before delivering, open the file in a viewer that shows transparency as a checkerboard pattern and verify no stray opaque pixels exist outside the artwork boundary.

---

## Color Profile

- **Design in sRGB.** This is the standard for Printful and most POD providers.
- If you work in Adobe RGB or CMYK, convert to sRGB before exporting the final PNG.
- Be aware that neon, fluorescent, and highly saturated colors may not reproduce accurately in CMYK printing. Avoid relying on colors that sit outside the CMYK gamut for critical design elements.
- When in doubt, soft-proof your design in Photoshop or Illustrator using a CMYK proof profile to preview how it will print.

### Colors to Watch

| On Screen | In Print |
|-----------|----------|
| Neon green / electric blue | Will print duller. Shift toward a more achievable hue. |
| Vibrant purple | CMYK struggles with deep purples. Test with a sample order. |
| Pure black (#000000) | Prints fine. Use rich black (C:40 M:30 Y:30 K:100) for large black areas in vector work to avoid a washed-out look. |
| White | Requires a dedicated white ink layer on clear/holographic material. Flag this in your delivery notes. |

---

## Bleed and Safe Margins

- **Bleed:** Extend all background art at least **0.0625" (1/16" or ~1.5 mm)** beyond the trim line on all sides.
- **Safe margin:** Keep all critical elements (text, faces, key details) at least **0.125" (1/8" or ~3 mm)** inside the trim line.
- If the provider template specifies different bleed or margin values, use those instead.

```
+-------------------------------+
|          Bleed zone           |
|   +-----------------------+   |
|   |     Safe margin       |   |
|   |   +---------------+   |   |
|   |   | Critical art  |   |   |
|   |   +---------------+   |   |
|   +-----------------------+   |
+-------------------------------+
```

---

## Cut Path (Die-Cut Contour)

If you are providing a custom cut path:

- Create it on a **separate layer** named "Cut Path" or "Die Line."
- Use a **solid stroke, no fill** (magenta or another color that does not appear in the artwork).
- Offset the cut path **1-2 mm** from the artwork edge.
- Minimum concave radius: **2 mm.** Tighter curves will not cut cleanly.
- The path must be a **single, closed shape.** No open endpoints, no stray anchors.
- Simplify the path. Fewer anchor points = smoother cut.

If you are not providing a cut path, the provider will auto-generate one. In that case, ensure the artwork edges are clean and the background is fully transparent so the auto-trace is accurate.

---

## File Naming Convention

Use this format for all delivered files:

```
[collection]-[design-name]-[size]-[version].[ext]
```

**Rules:**
- All lowercase.
- Hyphens between words. No spaces, no underscores.
- Size is the print dimension (e.g., `3in`, `4in`).
- Version starts at `v1` and increments with each revision.

**Examples:**
- `ocean-series-happy-whale-3in-v1.png`
- `ocean-series-happy-whale-3in-v2.png` (after revisions)
- `retro-vibes-sunset-van-4in-v1.png`
- `retro-vibes-sunset-van-4in-v1.ai` (source file)

---

## Delivery Checklist

Before handing off files, confirm:

- [ ] Print-ready PNG at 300+ DPI for each size variant.
- [ ] Transparent background (verified visually).
- [ ] sRGB color profile.
- [ ] Bleed and safe margins respected.
- [ ] Custom cut path on a separate layer (if applicable).
- [ ] Editable source file included (AI, PSD, etc.).
- [ ] Filename follows the naming convention.
- [ ] Brief delivery note if the design requires white ink, special cut handling, or has known color concerns.

---

## Delivery Method

Upload all files to the shared asset folder: `[INSERT SHARED DRIVE LINK]`

Organize by collection:
```
/assets
  /ocean-series
    ocean-series-happy-whale-3in-v1.png
    ocean-series-happy-whale-3in-v1.ai
  /retro-vibes
    retro-vibes-sunset-van-4in-v1.png
    retro-vibes-sunset-van-4in-v1.ai
```

Notify the team when files are uploaded so QA review can begin.
