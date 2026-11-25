---
name: grid-sheet-generation
description: Generate many image variations (expressions, options, icons, logo concepts, poses) as ONE gridded sheet and slice it, instead of one generation request per variation. Use whenever an image task asks for a set, variants, options, alternatives or a series.
---

# Grid sheet generation

One request, one image, N x M cells. Never one request per variation.

## Why
- One generation instead of N: quota and time.
- Every cell shares style, lighting, crop and subject, so the set is consistent.
- The whole set reviews on one screen.

## Prompt template

Fill the brackets. Keep the structure; models follow it well.

```
[Using the attached image as the reference,] generate an image. Create ONE new
image, aspect ratio 1:1: a sheet laid out as a <R>x<C> grid of <R*C> equal
square cells. Every cell shows the SAME <subject> [matching the reference in
style, face, costume, lighting]. Same size and position in every cell, with a
clear margin so no two cells' contents touch. The background of every cell is
one flat solid pure chroma green (#00FF00): no gradient, no shadow, no frame,
no grid lines, no borders between cells. Only <what varies> changes from cell
to cell. Cells in reading order, left to right, top to bottom:
1. <label>: <description>; 2. <label>: <description>; ... <R*C>. ...
No text, no letters, no numbers, no labels anywhere in the image.
```

- Up to 16 cells (4x4) per sheet at 2048x2048 is reliable; 3x3 for detailed subjects; 5x4 for small icons.
- Give each cell a one-line description. Strong, distinct descriptions beat subtle ones.
- Chroma green (#00FF00) keys cleanly; use magenta (#FF00FF) when the subject is green.
- Swap "flat solid" for a real background when cells are scenes, not cutouts.
- Attach a reference image for character or product consistency. For long series, build a reference board: the source portrait plus a few already-accepted cutouts, so later sheets match earlier ones.

## Slicing

Equal-cell crop, then chroma key, then trim and pad to the target size. Reference implementation: `tools/art/slice_grid.py` in the runes-of-zun repo (`python tools/art/slice_grid.py <sheet> <id> 4x4 <name,name,...> --preview out.jpg`). Minimal version:

```python
from PIL import Image
import numpy as np
im = Image.open(sheet).convert("RGB"); W, H = im.size; R, C = 4, 4
for i, name in enumerate(names):
    r, c = divmod(i, C)
    cell = im.crop((c*W//C, r*H//R, (c+1)*W//C, (r+1)*H//R))
    a = np.asarray(cell).astype(int)
    key = (a[...,1] > 180) & (a[...,0] < 120) & (a[...,2] < 120)
    out = np.dstack([a, np.where(key, 0, 255)]).astype("uint8")
    Image.fromarray(out, "RGBA").save(f"{name}.png")
```

Despill green fringes: pull G down to max(R, B) on edge pixels before saving.

## Review

Make a contact strip of the sliced cells at the final display size (80 px for avatars, 48 px for icons) and look at it. Reject a sheet when cells drift (different person, size jump, grid lines drawn in, text added) and regenerate the sheet, not the cell.

## Manifest

Write a manifest (JSON) listing the files a sheet produced, so later sheets append and a missing variant is visible.
