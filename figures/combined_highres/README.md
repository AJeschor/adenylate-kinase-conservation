# Figure 3 at 3× resolution — poster assets

Generated 2026-12-03. **These files are not yet covered by a run record.**
They are a re-render, not the figures cited in the thesis; `figures/F3*.png`
remain the versions recorded under RUN-027. If anything here is used in a
document that cites the manifest, add a run record first.

## What changed

Only the pixel count. The scene is unchanged: the camera in
`figures/F3_render.pml` comes from `orient polymer` followed by
`zoom polymer, 3`, both deterministic functions of the input coordinates, not a
hand-set view matrix. The input structures (`F3_4AKE_chainA_conservation.pdb`,
`F3_4AKE_chainA_rsa.pdb`) are unchanged, as are all render settings
(`antialias 2`, `ray_shadows 0`, `ray_opaque_background 1`).

| File | Was | Now | At 300 dpi |
| --- | --- | --- | --- |
| `F3a_domains.png` | 1800 × 1800 | 5400 × 5400 | 18.0 in |
| `F3b_conservation.png` | 1800 × 1800 | 5400 × 5400 | 18.0 in |
| `F3c_rsa.png` | 1800 × 1800 | 5400 × 5400 | 18.0 in |
| `F3_structures.png` | 2192 × 807 | 6498 × 2419 | 21.7 in wide |
| `F3_structures.pdf` | — | 521 × 194 pt, 3 embedded rasters | vector layout, raster panels |

## How it was made

1. `ray 1800, 1800` → `ray 5400, 5400` in a working copy of
   `figures/F3_render.pml` (three occurrences; nothing else altered), then
   `pymol -cq F3_render.pml`. 35 s.
2. Composite rebuilt with a working copy of `scripts/goal9_figures.py` with
   `DPI = 300` → `DPI = 900`, run in the project environment as
   `goal9_figures.py --root <repo> --outdir <workdir> --no-manuscript`.
   Layout is defined in inches and points, so raising DPI scales everything
   together and changes no proportion.

## Reproducibility, measured not assumed

Re-rendering at the original 1800 × 1800 and comparing against the committed
panels gave a maximum per-channel difference of 1–2 of 255, over 0.004–0.008%
of pixels. The scene reproduces; the residue is ray-tracer rounding.

The composite is **not** a pure upscale of the old one: `savefig(bbox="tight")`
computes the trim box in pixels, so it lands a little differently at 900 dpi and
the aspect ratio shifts by about 1% (2.716 → 2.686). All rendered content is
identical — every legend count matches (CORE 141, NMP 30, LID 38; conservation
bins 37/65/50/57; buried 61, partial 35, exposed 113).

## Limits

`F3_structures.pdf` is a vector layout wrapping three raster panels, because
PyMOL cartoon renders are raster by nature. 5400 px is the practical ceiling
for a single panel at reasonable render cost; beyond that, re-render at the
size actually needed rather than scaling these.
