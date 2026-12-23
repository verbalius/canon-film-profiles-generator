# Film Profiles for Canon

**Sixteen film-inspired looks for Canon cameras**, as ready-made Picture Styles and sRGB LUTs: seven film-stock looks, one false-colour infrared look and eight slightly stronger, lightly graded "+" versions. Includes installation instructions, photo comparisons for every look, and reproducible source.

**Based on** [**Nielk74/g7x-film-lab**](https://github.com/Nielk74/g7x-film-lab), the original project, which created the first five looks and the tools that build them. Used under its [MIT license](LICENSE).

**Camera support:** tested on the **PowerShot G7 X Mark III**. The camera files use Canon's standard PF3 Picture Style format and are not tied to one model, so they should work on any Canon camera that supports PF3. Other models have not been tested, and colours may differ slightly between cameras. PowerShot cameras use the registration tool below; EOS cameras use Canon's **EOS Utility**. See [Canon's list of Picture Style cameras](https://app.ssw.imaging-saas.canon/app/en/pse.html), which covers both the PF2 and PF3 formats.

[**Download the ready-to-use files**](https://github.com/verbalius/canon-film-profiles-generator/releases/latest) · [Install instructions](docs/INSTALL.md) · [Validation](docs/VALIDATION.md) · [Model and data sources](docs/FILM_MODELS.md)

**See the examples:** compare every look with Canon Standard, or with another look, on the [**example page**](https://verbalius.github.io/canon-film-profiles-generator/). Offline, open `index.html` from the download.

Earlier versions of five looks passed Canon’s actual parser and its G7 X III model compiler offline; the current versions use the same file format but have not been through those checks. The looks model published film responses with an explicit display-input adaptation; matching a particular Portra scan still requires a controlled film/camera comparison. Grain and halation are not carried by a color LUT.

## Install without building anything

1. Download and extract the ZIP from the [latest release](https://github.com/verbalius/canon-film-profiles-generator/releases/latest). Double-click **index.html** to compare the looks offline, or use the [online page](https://verbalius.github.io/canon-film-profiles-generator/).
2. Install Canon’s **Picture Style File Registration Tool**: [Mac](https://sg.canon/en/support/0200746802) or [Windows](https://sg.canon/en/support/0200746702).
3. Connect the camera (these steps are for the G7 X III) over a USB-C data cable in **P** mode. Select the camera, choose a **User Def.** slot, browse to one of the ready-made files in `profiles`, and click **Register**.
4. Select that User Def. Picture Style on camera. Try RAW + JPEG and fixed white balance for the first comparison.

The camera stores **three** user styles at once; choose any three. Suggested first set: Portra 400, Gold 200, Tri-X 400. No Python or source build is needed. Canon’s Mac registration-tool page lists macOS 13–15. On macOS 27.3 Canon's installer crashes, but the tool itself installs by hand and registers looks over USB; see [the workaround](docs/INSTALL.md#if-canons-mac-installer-crashes). See [the complete guide](docs/INSTALL.md) for labels, restore/swap guidance and troubleshooting.

## The looks

Each plain look keeps 70% of the film model's own contrast and half of its colour cast, with the same settings for every stock and no creative grade, so the differences between them come from the film data. Its **+** version goes a small step further: a little more of the film's contrast and cast, and a light, fixed creative grade. Infrared Color is a creative false-colour look rather than a model of a named film.

| Look | Intended rendering | Camera file | Desktop LUT |
| --- | --- | --- | --- |
| Kodachrome 64 inspired | Slide-film contrast, deep blacks and dense, saturated reds | [Kodachrome-64.PF3](profiles/Kodachrome-64.PF3) | [kodachrome64.cube](luts/kodachrome64.cube) |
| Kodachrome 64+ | Brighter, with rich reds, deep blues and warm highlights | [Kodachrome-64+.PF3](profiles/Kodachrome-64+.PF3) | [kodachrome64plus.cube](luts/kodachrome64plus.cube) |
| Kodak Portra 400 inspired | Film contrast with natural skin and near-neutral greys | [Portra-400.PF3](profiles/Portra-400.PF3) | [portra400.cube](luts/portra400.cube) |
| Kodak Portra 400+ | Warm, creamy highlights, soft shadows and softened greens | [Portra-400+.PF3](profiles/Portra-400+.PF3) | [portra400plus.cube](luts/portra400plus.cube) |
| Kodak Gold 200 inspired | Warm color separation with slightly warm highlights | [Gold-200.PF3](profiles/Gold-200.PF3) | [gold200.cube](luts/gold200.cube) |
| Kodak Gold 200+ | Light golden warmth with slightly richer yellows | [Gold-200+.PF3](profiles/Gold-200+.PF3) | [gold200plus.cube](luts/gold200plus.cube) |
| Kodak Ektar 100 inspired | More color and contrast, with soft gamut containment | [Ektar-100.PF3](profiles/Ektar-100.PF3) | [ektar100.cube](luts/ektar100.cube) |
| Kodak Ektar 100+ | More contrast, rich reds and blues, cool shadows | [Ektar-100+.PF3](profiles/Ektar-100+.PF3) | [ektar100plus.cube](luts/ektar100plus.cube) |
| Fujifilm Pro 400H inspired | Moderate color, with cool shadows and slightly warm highlights | [Pro-400H.PF3](profiles/Pro-400H.PF3) | [pro400h.cube](luts/pro400h.cube) |
| Fujifilm Pro 400H+ | Lighter midtones, softer color and cooler shadows | [Pro-400H+.PF3](profiles/Pro-400H+.PF3) | [pro400hplus.cube](luts/pro400hplus.cube) |
| Kodak Tri-X 400 inspired | Panchromatic black and white, referenced to D-76 development | [Tri-X-400.PF3](profiles/Tri-X-400.PF3) | [trix400.cube](luts/trix400.cube) |
| Kodak Tri-X 400+ | More contrast, with deeper blacks and lifted midtones | [Tri-X-400+.PF3](profiles/Tri-X-400+.PF3) | [trix400plus.cube](luts/trix400plus.cube) |
| Ilford HP5 Plus inspired | Black and white with darker reds and lighter blues than Tri-X | [HP5-Plus.PF3](profiles/HP5-Plus.PF3) | [hp5plus400.cube](luts/hp5plus400.cube) |
| Ilford HP5 Plus+ | Punchier black and white: deeper blacks and brighter highlights | [HP5-Plus+.PF3](profiles/HP5-Plus+.PF3) | [hp5plus400plus.cube](luts/hp5plus400plus.cube) |
| Infrared Color | False colour: green and autumn foliage turns red, blues turn teal | [Infrared-Color.PF3](profiles/Infrared-Color.PF3) | [infraredcolor.cube](luts/infraredcolor.cube) |
| Infrared Color+ | Stronger false colour: vivid red foliage, blue-teal skies and more contrast | [Infrared-Color+.PF3](profiles/Infrared-Color+.PF3) | [infraredcolorplus.cube](luts/infraredcolorplus.cube) |

The `.cube` files are 65³ **encoded SDR sRGB → sRGB**, range 0–1. They are not log conversion LUTs. Develop RAW or convert log/HDR into the declared input space first. The PF3 camera tables sample the same look at Canon’s 33³ / 12-bit representation. The file also contains an approximate parametric representation for Canon desktop preview; that preview is separately measured and can differ from the full table.

## Examples of every LUT

The [example page](https://verbalius.github.io/canon-film-profiles-generator/) (`index.html` offline) compares **Canon Standard**, the camera's default style, with the exact released desktop LUT on every example photo. The links below open it at each look. Every photo is a G7 X Mark III RAW file exported twice from Canon's Digital Photo Professional in sRGB: once in the Standard Picture Style for the comparison, and once in Neutral, to which each look's LUT is applied, as the camera applies the Picture Style to its Neutral rendering. The images are reduced to 1920 px (Full HD). They are digital previews, not film scans or out-of-camera JPEGs. To add your own, see [Adding example photos](docs/ADD_PHOTOS.md). [Photo credits](examples/source/CREDITS.md).

### Kodachrome 64

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=kodachrome64)

Kodachrome 64 is a slide film viewed directly, so its whites stop at the film base and it has slightly warm highlights. Its curves were checked against Kodak's E-55 datasheet: [datasheet comparison](research/kodachrome64-datasheet-check.json).

### Kodachrome 64+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=kodachrome64plus)

Same stock, keeping more of the slide film's contrast and cast, with brighter midtones, rich reds, deep blues and warm highlights. It has been [registered and used on a G7 X Mark III](research/camera-registration-evidence.json), but its PF3 has not been through the offline Canon checks.

### Portra 400

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=portra400)

### Portra 400+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=portra400plus)

Warm, creamy highlights, soft shadows, natural skin and softened greens. It has been [registered and used on a G7 X Mark III](research/camera-registration-evidence.json), but its PF3 has not been through the offline Canon checks.

### Gold 200

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=gold200)

### Gold 200+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=gold200plus)

Light golden warmth, strongest in the highlights, with slightly richer yellows. Its PF3 has not been checked with native Canon software.

### Ektar 100

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=ektar100)

### Ektar 100+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=ektar100plus)

Ektar's vivid colour with more contrast, slightly richer reds and blues, and cool shadows. Its PF3 has not been checked with native Canon software.

### Pro 400H

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=pro400h)

### Pro 400H+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=pro400hplus)

Lighter midtones, softer colour and cooler shadows. Its PF3 has not been checked with native Canon software.

### Tri-X 400

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=trix400)

### Tri-X 400+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=trix400plus)

Same stock with more of the film's own contrast: deeper blacks, brighter highlights and lifted midtones. It stays pure black and white. Its PF3 has not been checked with native Canon software.

### HP5 Plus

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=hp5plus400)

Ilford's 400-speed black and white film, from its ILFOTEC HC 1+31 development data. It renders reds and yellows darker and blues lighter than the Tri-X look. Its PF3 has not been checked with native Canon software.

### HP5 Plus+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=hp5plus400plus)

Same stock with more of the film's own contrast: deeper blacks, brighter highlights and lifted midtones. It stays pure black and white. Its PF3 has not been checked with native Canon software.

### Infrared Color

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=infraredcolor)

A false-colour look in the style of colour infrared slide film, from Fotufilm's creative `infraredcolor` stock. Green and autumn foliage turns red, reds turn orange and blues turn teal. The camera records no infrared light, so this is worked out from visible colour alone: a green wall turns red just as a leaf does, and bluish-green leaves change least. Its PF3 has not been checked with native Canon software.

### Infrared Color+

[Compare with Canon Standard](https://verbalius.github.io/canon-film-profiles-generator/#left=original&right=infraredcolorplus)

More contrast, vivid red foliage and bluer teals. The same limit applies: it works from visible colour, not infrared. Its PF3 has not been checked with native Canon software.

All PF3s set camera **sharpness strength 5** (fineness 2, threshold 4). Sharpness is applied by the camera and is not part of the desktop LUTs; adjust it on camera if you prefer.

## How much of this is measured?

Film behavior starts with Fotufilm’s manufacturer-data-based profiles: spectral sensitivity, characteristic density curves and modeled dye behavior. The build uses a fixed 5500 K virtual light, fixed print placement, and no scene metering. An extended gray-ramp inverse adapts the model to already rendered digital inputs; fixed timing halves the model's grey tint, and soft gamut compression prevents hard color-channel clipping. The + looks end with a fixed creative grade in Oklab: brightness, a slight black lift, saturation, hue-specific shifts and shadow/highlight tints, the same for every photo. These finishing choices are authored and disclosed, not additional manufacturer measurements.

The retained [quality report](research/quality.json) measures interpolation against that specified numerical model. Canon parser/readback, native desktop rendering, and model-specific camera compilation are separate gates. None is a measurement of accuracy against physical Portra rolls. [Validation details](docs/VALIDATION.md).

## Optional desktop preview command

Run this from a source checkout of the repository:

```sh
python3 -m pip install .
film-profiles input.jpg --lut luts/portra400.cube --output portra-preview.jpg
```

The command converts an embedded color profile to sRGB, applies the LUT once, and refuses to overwrite the original or an existing output. It does not connect to the camera.

## Build and research

[Rebuild instructions](docs/BUILD.md) explain the pinned Fotufilm model, optional Swift/Halide baker, deterministic PF3 generation, numerical checks and release packaging. Prebuilt profiles, an original mathematical identity calibration asset and source data are included; no Canon software, firmware, private reference profiles or fixed cipher-key arrays are redistributed.

## Sources and references

This project is based on [Nielk74/g7x-film-lab](https://github.com/Nielk74/g7x-film-lab) and published at [verbalius/canon-film-profiles-generator](https://github.com/verbalius/canon-film-profiles-generator). It adds the Kodachrome 64, HP5 Plus and Infrared Color looks, the graded + looks, Canon Standard comparisons, new example photographs, a comparison website and camera sharpness 5.

| Source | Used for | In this repository |
|---|---|---|
| [Fotufilm engine](https://github.com/DhaliwalX/fotufilm-engine/tree/3a789c436716c902654f248166ebb4f580611146), MUAStudio Inc., revision `3a789c4` | Spectral film model and all stock profiles, including [Kodachrome 64](https://github.com/DhaliwalX/fotufilm-engine/blob/3a789c436716c902654f248166ebb4f580611146/Sources/FotufilmCore/Stocks/kodachrome64.json) | Profile data under `data/film-profiles`, CC BY-SA 4.0 |
| Kodak manufacturer datasheets, including Kodachrome E-55 (June 2009) | Characteristic and spectral data digitised by Fotufilm; E-55 curves re-checked here | Not redistributed; [datasheet check](research/kodachrome64-datasheet-check.json) and [film sources](research/film-sources.json) |
| Canon Digital Photo Professional | Neutral and Standard renderings of the example photographs | Reduced JPEGs only |
| [Style Studio format research](https://github.com/LvClFER/Lut-to-Canon-Picture-Style) | Understanding the PF3 container | Independent implementation; nothing vendored |
| [spektrafilm](https://github.com/andreavolpato/spektrafilm/tree/3bb2c2d2801ff68b92019cf1dbcbb133d60832bc) | Comparison reference model | Not vendored |
| [Halide 21.0.0](https://github.com/halide/Halide/releases/tag/v21.0.0), numpy, SciPy, Pillow, PyMuPDF | Bake engine build, fitting, datasheet reading | Build and research dependencies |
| Example photographs (G7 X Mark III RAW) | Before/after comparisons | Developed JPEGs only, all rights reserved; [photo credits](examples/source/CREDITS.md) |

## Credits and licenses

Film modeling uses **Fotufilm**, Copyright 2026 MUAStudio Inc., [fotufilm.com](https://fotufilm.com), pinned at `3a789c436716c902654f248166ebb4f580611146`. Film profile data and derived LUT/PF3 assets are **CC BY-SA 4.0**; project code is **MIT** ([license](LICENSE)). The code is based on [Nielk74/g7x-film-lab](https://github.com/Nielk74/g7x-film-lab), Copyright (c) 2026 G7X Film Lab contributors; that notice and the license are kept unchanged. The example photographs are **all rights reserved** and are not covered by either license. [Data license and modifications](DATA-LICENSE.md) · [Photo credits](examples/source/CREDITS.md).

The independent PF3 implementation was informed by the [Style Studio format research](https://github.com/LvClFER/Lut-to-Canon-Picture-Style); its source and profile files are not vendored. This project is not affiliated with Canon, Kodak, Fujifilm, Ilford or Fotufilm.
