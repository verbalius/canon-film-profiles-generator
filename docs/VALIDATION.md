# What was tested

The release has five distinct evidence layers. Each answers a different
question; the limits are kept with the results.

| Layer | Result | What it establishes |
| --- | --- | --- |
| Independent format/code checks | Passing | CUBE ordering/interpolation, PF3 bounds/checksums, typed fields and exact profile reconstruction |
| Direct-model holdouts | 8,192 seeded colors per look, plus permutation checks | The 65³ LUT reproduces the specified numeric model and authored finishing; no hidden frame metering or spatial dependence |
| Neutral and clipping checks | All looks, 8,193-point neutral ramps and every LUT node | Greys rise without flat or reversed steps, no colour is hard-clipped, and black and white looks stay neutral |
| Canon native parser and G7 X III compiler | Earlier versions of five looks pass; five distinct compiled color-data tails | Canon can read this file format and its model `0x808` implementation consumes the dense look data |
| Native Canon RAW rendering | The same five earlier versions render in Canon's desktop path; repeat passes stable | The parametric editing fields produce an approximate look there |

**The two Canon rows cover earlier versions, not the released files.** They were
run on Portra 400, Gold 200, Ektar 100, Pro 400H and Tri-X 400 before those looks
were given more of the film's own contrast and colour, at sharpness strength 0 and
with titles starting with "G7X". The current files use the same format and code,
and pass the format and direct-model checks above, but none has been read by
Canon's parser, compiled for the G7 X III or rendered by Canon's desktop engine.
Kodachrome's stock curves were [compared with Kodak's E-55
datasheet](../research/kodachrome64-datasheet-check.json).

The Canon reports were made when the files had short names. They map to
the current looks like this:

| Name in the reports | Current name |
| --- | --- |
| `G7P400.PF3` | `Portra-400.PF3` |
| `G7G200.PF3` | `Gold-200.PF3` |
| `G7E100.PF3` | `Ektar-100.PF3` |
| `G7F400.PF3` | `Pro-400H.PF3` |
| `G7TX400.PF3` | `Tri-X-400.PF3` |

**Used on a real camera:** Portra 400+ and Kodachrome 64+ have been registered
over USB and used to take photographs on a G7 X Mark III. The camera recorded
their names in the RAW files; see the [registration evidence](../research/camera-registration-evidence.json).
This shows that the camera accepts and uses the looks. Those photographs may use
earlier bakes. The owner has since loaded current files and reports that they
work on the same camera model; which looks were loaded was not recorded.

**Not yet measured:** how closely the camera's JPEGs match the LUTs, or
accuracy against a controlled physical-film/scanner reference pair.

## The full look and the Canon desktop preview

The camera file contains the complete 33³ look in two dense records. Canon's
correctly initialized camera compiler reads those records. The exact input
tables and hashes are checked in
[canon-camera-compiler-validation.json](../research/canon-camera-compiler-validation.json).

Canon's tested DPP path instead builds its desktop appearance from parametric
curves and polynomial color fields. An arbitrary dense LUT cannot be represented
exactly by those limited fields, so the file carries a fitted approximation for
that preview path. It must not be mistaken for the full camera table. The
approximation can differ more in saturated colors. Do not open/re-save a
downloaded profile in an editor expecting it to preserve every independent
representation; register the supplied file as downloaded.

The native comparison used one CC0 G7 X III RAW, the same WB and exposure,
and the same native Canon baseline for every look. It demonstrates desktop
software behavior, not a photo captured with the profile installed on camera.

## Measured reports

- [Direct-model and 33/65-grid interpolation errors](../research/quality.json).
- [Native Canon parser, table readback and RAW comparisons](../research/canon-native-validation.json).
- [Native G7 X III compiler and dense-table controls](../research/canon-camera-compiler-validation.json), with [how they were investigated](../research/dense-lut-camera-route.md).
- [Exact film profile sources and conditions](../research/film-sources.json).
- [Every example linked to its exact LUT hash](../research/example-renders.json).

The reported Delta E values compare software representations of this project's
look. They are not claimed film-match scores. In the native RAW comparison of
the earlier versions, the parametric Canon desktop approximation has a mean Delta E76 around
0.4–1.9 on the selected landscape. Its random full-gamut holdout error is
larger; see each `research/camera-fits` report for distribution and extremes.

## How to validate on a camera

Register one profile into a chosen replaceable User Def. slot using Canon's
PowerShot tool. With fixed lighting, WB and exposure, shoot RAW + JPEG of
skin, gray/white patches, foliage, blue sky and a bright highlight. Compare
against Neutral with otherwise identical settings. Record firmware, tool/OS
version and actual camera results before claiming camera-output fidelity.
Film matching needs a further same-scene reference with a declared film,
exposure, development and scan/print process.
