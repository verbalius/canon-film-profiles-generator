# Film Profiles for Canon: working notes

Canon Picture Styles (PF3, tested on the G7 X Mark III) and sRGB LUTs (CUBE) baked from the
Fotufilm spectral film model. Based on `Nielk74/g7x-film-lab`; `origin` is
`verbalius/canon-film-profiles-generator`. To add or change a look, follow the
`new-film-look` skill in `.claude/skills/new-film-look/SKILL.md`.

## Pipeline

1. `scripts/bake.py`: the `LOOKS` list is the registry. For each look it
   samples the film model through the display shaper, applies `finish()`
   (neutral timing, then an optional personal grade) and writes `luts/<id>.cube` (65³) and `profiles/<FILE>.PF3`
   (33³, 12-bit). It also writes `research/shapers/<id>.json` and
   `research/bake-manifest.json`. The "+" looks (`<stock>plus`, name ending in "+",
   `stock` set to the plain look's stock) carry a `grade` dict: a fixed Oklab creative grade (`creative_grade` in `adaptation.py`) applied
   after timing.
2. `scripts/fit_camera.py`: fits the PF3's parametric DPP preview fields.
   Writes `research/camera-fits/<id>.json`.
3. `scripts/quality.py`: compares each LUT with the direct model on 8192
   random points, plus permutation and grey checks. Writes
   `research/quality.json`.
4. `scripts/develop_examples.py`: reduces the owner's Canon DPP exports
   (`IMG_1234_n` Neutral, `IMG_1234_s` Standard) to `examples/source/img-1234.jpg`,
   the input for the looks, and `examples/standard/img-1234.jpg`, the "Original"
   side of the site. Never export looks from DPP: it renders only the PF3's
   parametric approximation.
5. `scripts/examples.py`: renders 7 photos per look into
   `examples/rendered/<id>/`.
6. `scripts/site.py`: regenerates `index.html`, the example page (GitHub Pages
   and offline). It holds each look's one-line `SUMMARY`.
7. Checks:
   ```sh
   .venv/bin/python -m unittest discover -s tests
   .venv/bin/python scripts/validate.py
   .venv/bin/python scripts/check_docs.py
   .venv/bin/python scripts/package.py
   ```

`bake.py`, `fit_camera.py` and `quality.py` accept `--only <id>`, which can be
repeated. With `--only`, records of other looks are kept, sorted by `LOOKS`
order. Before renaming or removing a look id, purge it from
`research/bake-manifest.json`, `research/quality.json` (`looks`) and
`research/example-renders.json` (`renders`). Otherwise sorting fails on the
missing id.

## Environment

- Python: `.venv/bin/python`. Packages include colour-science, scipy,
  pymupdf and Pillow.
- Engine: `tools/FilmBake/.build/release/film-bake`. Build it with
  `HALIDE_ROOT=.cache/halide-dl/Halide-21.0.0-arm-64-osx swift build -c release --package-path tools/FilmBake`.
  Fotufilm is pinned at `3a789c436716c902654f248166ebb4f580611146` and
  checked out in `.cache/fotufilm-engine`.
- PF3 decoding uses the `resources/neutral-calibration.pf3` calibration:
  `parse_profile(raw, calibrate_identity(...))`, then `.lut_array()`,
  `.controls`, `.base_style` and `.title`.
- `gh` is not installed.

## Rules and constraints

- **PF3 limits:** titles are 1 to 31 printable ASCII characters. Filenames
  are the look name with hyphens (`Portra-400+.PF3`), the owner's preference. `build_profile` only supports the
  Neutral base (`0x84`); every look expects Canon Neutral as camera input.
- **Counts:** scripts take the looks from `LOOKS` or the manifest. Only the
  headlines of `README.md` and `RELEASE_NOTES.md` state a look count (and its
  breakdown); `check_docs.py` checks the total and the README table. Do not type
  look counts elsewhere. Validation expects one render per look per example source.
- **Example sources:** `scripts/update_photos.py` is the one command for
  photos: it adds new `IMG_1234_n`/`IMG_1234_s` DPP export pairs from `examples/source/`
  (git-ignored, never packaged), drops removed ones, and rebuilds renders,
  credits and site. Titles, order, roles (`main`, `colour`,
  `gallery`) and crop are in `examples/photos.json`. User
  instructions: `docs/ADD_PHOTOS.md`. Do not type photo counts or scene
  names into docs. Renders are 1920 px (`RENDER_EDGE`).
  Use only the owner's own photos as examples; other RAWs in that folder
  (Photography Life samples, 273A6915) must not be published.
- **Checking images:** do not load full renders or sheets into the chat. Use
  pixel statistics or one small contact sheet.
- **Example re-renders:** `save_jpeg` in `scripts/stable_jpeg.py` keeps a
  file whose pixels did not change, so unchanged photos cause no git churn.
- **Native checks:** Canon's native reports in `research/canon-*.json` cover earlier
  versions of the original five looks only. Every look is
  `native_canon_validated: False` until the current files are checked again.
- **Plain looks:** all use `PLAIN_SHARE` and `PLAIN_TIMING` in `scripts/bake.py`
  and no creative grade (owner's request). The + looks are a modest step beyond
  them, not a heavy stylisation: a mean ΔE76 of about 3 to 5 from the plain look.
- **Sharpness:** every PF3 uses sharpness 5, fineness 2, threshold 4, the
  owner's preference (`"sharpness": 5` in `LOOKS`).
- **Never commit or redistribute reference material:** the DPReview G7 X III CR3, the E-55 PDF, published Kodachrome scans,
  or the owner's personal Picture Style. Record only SHA-256 hashes and derived measurements in
  `research/`.
- **Owner preferences:** ask before touching user-added files (for example
  `examples/source/flowers.jpg`, `IMG_9367.CR3`). Downloads need explicit
  approval. Commit only when asked.

## What was learned

- Kodachrome 64 is a reversal stock: white is capped near 0.93 by the clear
  base, so `white` is 0.920. Tone share (`identity_share`) changes contrast
  but barely changes colour. Exposure placement before the model
  (`midtone_gamma`) does change colour density.
- Published film scans are enhanced; a v2 tuned to them was removed.
- The owner wants Kodachrome made like the other looks: no chart matching,
  no ColorChecker references, no engine-only mode. A slide-fitted Vintage
  look (K64V) was built and then removed at the owner's request.
- Hue-selective grades, such as personal Picture Styles, cannot be
  approximated by curves plus a matrix. Apply the dense table itself via
  `personal_grade`.
