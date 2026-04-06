# Art QA Checklist

Review every sticker design against this checklist before publishing. Do not skip steps. If any item fails, return the file to the artist with specific notes.

---

## Artboard and Dimensions

- [ ] Artboard matches the provider template dimensions exactly (width x height in pixels or inches).
- [ ] Artwork is created at the correct scale (1:1 with final print size).
- [ ] Orientation (portrait vs. landscape) matches the intended product listing.

## Resolution

- [ ] File resolution is 300 DPI or higher at final print size.
- [ ] No upscaled raster elements (zoom to 100% and inspect for pixelation).
- [ ] Vector elements remain as vectors where possible (not flattened to low-res raster).

## Safe Margins

- [ ] All critical artwork (text, logos, key details) sits inside the safe margin zone.
- [ ] Nothing essential is closer than 1/8" (3 mm) to the trim edge.
- [ ] Verify safe margin compliance at every listed size variant (S, M, L).

## Bleed

- [ ] Background art or color extends to the full bleed boundary.
- [ ] No white or unintended edges visible when bleed is trimmed.
- [ ] Bleed extension is at least 1/16" (1.5 mm) beyond the trim line, per provider specs.

## Transparency

- [ ] Background is fully transparent where required (no hidden white fill layer).
- [ ] Confirm in a checkered-background preview that no stray opaque pixels remain.
- [ ] Semi-transparent effects (drop shadows, glows) render cleanly on the sticker material.

## Cut Path / Contour

- [ ] Custom die-cut path follows the artwork outline smoothly.
- [ ] No overly tight concave curves that the cutter cannot follow (minimum 2 mm radius).
- [ ] Cut path has a consistent offset from artwork edge (typically 1-2 mm).
- [ ] Path is a single closed shape with no stray anchor points.
- [ ] If the provider generates the cut path automatically, preview it and verify accuracy.

## Text Legibility

- [ ] All text is legible at the smallest listed size variant.
- [ ] Minimum stroke width for text is 1 pt at final print size.
- [ ] Fine serif fonts or script fonts have been tested at actual printed dimensions.
- [ ] Spelled correctly. No orphaned letters or broken ligatures.

## Color Review

- [ ] Colors have been soft-proofed against CMYK gamut (no neon/out-of-gamut reliance).
- [ ] Dark tones are not built from 100% of all four CMYK channels (risk of over-inking).
- [ ] White ink layer is defined if printing on clear or holographic material.
- [ ] Overall palette looks intentional and consistent with brand/collection.

## File Export and Naming

- [ ] Exported as PNG (raster) or PDF (vector) per provider requirements.
- [ ] Filename follows the standard convention:
  `[collection]-[design-name]-[size]-[version].[ext]`
  Example: `ocean-series-happy-whale-3in-v2.png`
- [ ] No spaces in filename. Use hyphens.
- [ ] Version number incremented from previous revision.

---

## Sign-Off

| Role | Name | Date | Pass/Fail |
|------|------|------|-----------|
| Artist | | | |
| QA Reviewer | | | |

If any item is marked Fail, document the issue and return to the artist before re-review.
