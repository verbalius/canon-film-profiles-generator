#!/usr/bin/env python3
"""Bake fixed, pointwise spectral models; generate original PF3 files."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from filmprofiles import __version__
from filmprofiles.lut import LUT, identity, read_cube, write_cube
from filmprofiles.pf3 import build_profile, calibrate_identity, parse_profile
from filmprofiles.adaptation import calibrate_display_shaper, creative_grade, neutral_print_timing

ENGINE_COMMIT = "3a789c436716c902654f248166ebb4f580611146"
# Every plain look uses the same two settings, so the differences between them
# come from the film data, not from per-stock tuning: 70% of the stock's own tone
# curve and half of its own grey tint. They carry no creative grade.
PLAIN_SHARE, PLAIN_TIMING = .30, .5
LOOKS = [
    # A "+" look is the same stock with a fixed creative grade (see creative_grade).
    # Reversal stock viewed directly: its clear base limits the reachable white
    # (model gray mean ~0.93 at exposure coordinate 2), so white sits below it.
    {"id": "kodachrome64", "name": "Kodachrome 64", "title": "Kodachrome 64", "filename": "Kodachrome-64.PF3", "identity_share": PLAIN_SHARE, "black": .015, "white": .920, "timing_strength": PLAIN_TIMING,
     "sharpness": 5,
     "native_canon_validated": False,
     "extra_comments": ["Reversal (slide) stock: viewed as a direct positive; fixed film-base white placement."]},
    {"id": "kodachrome64plus", "name": "Kodachrome 64+", "title": "Kodachrome 64+", "filename": "Kodachrome-64+.PF3", "stock": "kodachrome64", "identity_share": 0.15, "black": 0.012, "white": 0.92, "timing_strength": 0.5, "sharpness": 5, "native_canon_validated": False, "grade": {"midtones": 0.89, "saturation": 1.09, "hues": [[30, 25, 1.12, 0], [260, 30, 1.09, -3]], "highlights": [0.0024, 0.0072], "shadows": [-0.0018, -0.0036]}, "extra_comments": ["Reversal (slide) stock: viewed as a direct positive; fixed film-base white placement."]},
    {"id": "portra400", "name": "Portra 400", "title": "Portra 400", "filename": "Portra-400.PF3", "identity_share": PLAIN_SHARE, "black": .035, "white": .960, "timing_strength": PLAIN_TIMING, "sharpness": 5, "native_canon_validated": False},
    {"id": "portra400plus", "name": "Portra 400+", "title": "Portra 400+", "filename": "Portra-400+.PF3", "stock": "portra400", "identity_share": 0.2, "black": 0.03, "white": 0.96, "timing_strength": 0.35, "sharpness": 5, "native_canon_validated": False, "grade": {"saturation": 0.965, "hues": [[140, 35, 0.86, -8], [55, 25, 1.055, 0]], "highlights": [0.0042, 0.0126], "shadows": [-0.0042, -0.0028]}},
    {"id": "gold200", "name": "Gold 200", "title": "Gold 200", "filename": "Gold-200.PF3", "identity_share": PLAIN_SHARE, "black": .025, "white": .960, "timing_strength": PLAIN_TIMING, "sharpness": 5, "native_canon_validated": False},
    {"id": "gold200plus", "name": "Gold 200+", "title": "Gold 200+", "filename": "Gold-200+.PF3", "stock": "gold200", "identity_share": 0.15, "black": 0.025, "white": 0.96, "timing_strength": 0.3, "sharpness": 5, "native_canon_validated": False, "grade": {"midtones": 0.98, "saturation": 1.04, "hues": [[100, 30, 1.08, -2], [260, 35, 0.94, 0]], "highlights": [0.0032, 0.012], "shadows": [0.0016, 0.0048]}},
    {"id": "ektar100", "name": "Ektar 100", "title": "Ektar 100", "filename": "Ektar-100.PF3", "identity_share": PLAIN_SHARE, "black": .020, "white": .965, "timing_strength": PLAIN_TIMING, "sharpness": 5, "native_canon_validated": False},
    {"id": "ektar100plus", "name": "Ektar 100+", "title": "Ektar 100+", "filename": "Ektar-100+.PF3", "stock": "ektar100", "identity_share": 0.25, "black": 0.018, "white": 0.965, "timing_strength": 0.5, "sharpness": 5, "native_canon_validated": False, "grade": {"saturation": 1.12, "hues": [[30, 25, 1.1, 0], [255, 30, 1.12, 0]], "shadows": [-0.004, -0.012]}},
    {"id": "pro400h", "name": "Pro 400H", "title": "Pro 400H", "filename": "Pro-400H.PF3", "identity_share": PLAIN_SHARE, "black": .040, "white": .960, "timing_strength": PLAIN_TIMING, "sharpness": 5, "native_canon_validated": False},
    {"id": "pro400hplus", "name": "Pro 400H+", "title": "Pro 400H+", "filename": "Pro-400H+.PF3", "stock": "pro400h", "identity_share": 0.25, "black": 0.035, "white": 0.96, "timing_strength": 0.4, "sharpness": 5, "native_canon_validated": False, "grade": {"midtones": 0.945, "fade": 0.007, "saturation": 0.895, "hues": [[150, 40, 0.965, 10]], "shadows": [-0.0084, -0.0056], "highlights": [0.0028, -0.0014]}},
    {"id": "trix400", "name": "Tri-X 400", "title": "Tri-X 400", "filename": "Tri-X-400.PF3", "identity_share": PLAIN_SHARE, "black": .015, "white": .960, "timing_strength": PLAIN_TIMING, "sharpness": 5, "native_canon_validated": False},
    {"id": "trix400plus", "name": "Tri-X 400+", "title": "Tri-X 400+", "filename": "Tri-X-400+.PF3", "stock": "trix400", "identity_share": .10, "black": .010, "white": .965, "sharpness": 5, "native_canon_validated": False, "grade": {"midtones": 0.88}},
    {"id": "hp5plus400", "name": "HP5 Plus", "title": "HP5 Plus", "filename": "HP5-Plus.PF3", "identity_share": PLAIN_SHARE, "black": .020, "white": .960, "timing_strength": PLAIN_TIMING, "sharpness": 5, "native_canon_validated": False,
     "extra_comments": ["Monochrome negative stock, ILFOTEC HC 1+31 development record."]},
    {"id": "hp5plus400plus", "name": "HP5 Plus+", "title": "HP5 Plus+", "filename": "HP5-Plus+.PF3", "stock": "hp5plus400", "identity_share": .10, "black": .010, "white": .965, "sharpness": 5, "native_canon_validated": False, "grade": {"midtones": 0.88},
     "extra_comments": ["Monochrome negative stock, ILFOTEC HC 1+31 development record."]},
    # The model's densest black sits near 0.08 encoded. The negative fade is a
    # fixed black-point correction applied after the model, not a colour grade.
    {"id": "infraredcolor", "name": "Infrared Color", "title": "Infrared Color", "filename": "Infrared-Color.PF3", "identity_share": PLAIN_SHARE, "black": .085, "white": .950, "timing_strength": PLAIN_TIMING, "sharpness": 5, "native_canon_validated": False, "grade": {"fade": -0.12},
     "extra_comments": ["False-colour look from visible RGB only: the camera records no infrared, so foliage and fabrics do not show true infrared reflectance.",
                        "Creative Fotufilm reversal stock, not a named commercial film; fixed black-point correction after the model."]},
    {"id": "infraredcolorplus", "name": "Infrared Color+", "title": "Infrared Color+", "filename": "Infrared-Color+.PF3", "stock": "infraredcolor", "identity_share": .20, "black": .085, "white": .955, "sharpness": 5, "native_canon_validated": False, "grade": {"fade": -0.16, "midtones": 0.915, "saturation": 1.1, "hues": [[25, 30, 1.2, -4], [205, 35, 1.07, 5.5]]},
     "extra_comments": ["False-colour look from visible RGB only: the camera records no infrared, so foliage and fabrics do not show true infrared reflectance.",
                        "Creative Fotufilm reversal stock, not a named commercial film; fixed black-point correction after the model."]}
]

def finish(raw, gray, item):
    """Fixed post-model finishing for one look: timing, creative grade, then any personal grade."""
    timed = neutral_print_timing(raw, gray)
    strength = item.get("timing_strength", 1.0)
    out = timed if strength == 1.0 else raw + strength * (timed - raw)
    if item.get("grade"):
        out = creative_grade(out, item["grade"])
    if item.get("personal_grade"):
        out = personal_grade(item["personal_grade"]).apply(out.reshape(-1, 3)).reshape(out.shape)
    return out


_GRADES = {}


def personal_grade(spec):
    """Load a fixed grade table from a local PF3 that is never stored here."""
    if spec["sha256"] not in _GRADES:
        path = os.environ.get(spec["env"])
        if not path:
            raise SystemExit(f"Set {spec['env']} to the grade PF3 (SHA-256 {spec['sha256']}) to bake this look")
        raw = Path(path).expanduser().read_bytes()
        if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
            raise SystemExit(f"{path} is not the expected grade PF3")
        calibration = calibrate_identity((ROOT / "resources/neutral-calibration.pf3").read_bytes())
        _GRADES[spec["sha256"]] = LUT("grade", parse_profile(raw, calibration).lut_array())
    return _GRADES[spec["sha256"]]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def evaluate(engine, stock, rgb, name, *, width=None):
    folder = ROOT / ".cache/bakes"
    folder.mkdir(parents=True, exist_ok=True)
    points = np.asarray(rgb, dtype="<f4").reshape(-1, 3)
    width = width or len(points)
    if len(points) % width:
        raise ValueError("Point count must divide the selected width")
    source, target = folder / f"{name}-input.f32", folder / f"{name}-output.f32"
    points.tofile(source)
    request = {"stock": stock, "input": str(source), "output": str(target),
               "width": width, "height": len(points) // width, "grade": 2, "exposureEV": 0}
    path = folder / f"{name}-request.json"
    path.write_text(json.dumps(request, indent=2) + "\n")
    proc = subprocess.run([str(engine), str(path)], text=True, capture_output=True, check=True)
    (folder / f"{name}-stdout.txt").write_text(proc.stdout)
    (folder / f"{name}-stderr.txt").write_text(proc.stderr)
    # Native engine can emit optional diagnostic lines before the receipt.
    text = proc.stdout
    receipt = json.loads(text[text.index("{"):])
    values = np.fromfile(target, dtype="<f4")
    if values.size != points.size:
        raise ValueError("Baker output has wrong byte count")
    output = values.reshape(np.asarray(rgb).shape).astype(np.float64)
    if not np.isfinite(output).all() or output.min() < 0 or output.max() > 1:
        raise ValueError("Baker produced non-finite or out-of-range output")
    for field in ("input", "output"):
        receipt.pop(field, None)
    return output, receipt


def build(engine, size=65, only=None):
    if size not in {33, 65}:
        raise ValueError("Use 33 or 65 samples per axis")
    calibration = calibrate_identity((ROOT / "resources/neutral-calibration.pf3").read_bytes())
    records = []
    for item in LOOKS:
        if only and item["id"] not in only:
            continue
        print("Sampling", item["name"], flush=True)
        gray_axis = np.linspace(0, 2, 4097)
        stock = item.get("stock", item["id"])
        gray, _ = evaluate(engine, stock, np.stack([gray_axis] * 3, -1), item["id"] + "-gray")
        shaper = calibrate_display_shaper(gray_axis, gray,
            identity_share=item["identity_share"], black=item["black"], white=item["white"],
            midtone_gamma=item.get("midtone_gamma", 1.0))
        grid = identity(size)
        table, receipt = evaluate(engine, stock, shaper.apply(grid), item["id"] + f"-{size}", width=size * size)
        table = finish(table, gray, item)
        shaper_path = ROOT / "research/shapers" / (item["id"] + ".json")
        shaper_path.parent.mkdir(exist_ok=True, parents=True)
        shaper_path.write_text(json.dumps({
            "input_axis": shaper.axis.tolist(), "internal_exposure_coordinate": shaper.exposure.tolist(),
            "target_neutral_mean": shaper.target_neutral.tolist(),
            "model_gray_rgb": gray.tolist(),
            "neutral_timing": "Fixed model-gray crossover subtraction; encoded RGB soft containment knee .90 ceiling .995",
            "identity_share": item["identity_share"], "black": item["black"], "white": item["white"],
            **({"midtone_gamma": item["midtone_gamma"]} if "midtone_gamma" in item else {}),
            **({k: item[k] for k in ("timing_strength", "grade") if k in item}),
            "model_exposure_domain": [0, 2], "public_input_domain": [0, 1],
            "note": "Authored display-input adaptation, not measured film/Canon calibration. No inverse clamping."
        }, indent=2) + "\n")
        cube = ROOT / "luts" / (item["id"] + ".cube")
        reversal = json.loads((ROOT / f"data/film-profiles/{stock}.json").read_text())["isReversal"]
        # The engine calls this rendering "Graded Print" for slides too, where no print is made.
        medium = "slide film viewed directly, no print stage (engine setting: Graded Print, grade 2)" if reversal else "Graded Print, grade 2"
        write_cube(cube, LUT(item["title"], table), comments=[
            f"Film Profiles for Canon {__version__} - manufacturer-data-based film-inspired color and tone",
            "INPUT / OUTPUT: encoded SDR sRGB IEC61966-2-1, D65, range 0..1. NOT LOG.",
            f"Fixed 5500 K simulated light; {medium}; no auto levels or spatial effects.",
            f"Authored display-input pre-shaper: identity share {item['identity_share']}, black {item['black']}, white {item['white']}.",
            *([f"Fotufilm stock: {stock}."] if stock != item["id"] else []),
            "Derived from Fotufilm film profiles, Copyright 2026 MUAStudio Inc. https://fotufilm.com",
            "Profile-derived LUT/PF3 data: CC BY-SA 4.0. Modified/baked by Film Profiles for Canon contributors, based on G7X Film Lab.",
            f"Fotufilm engine/profile revision {ENGINE_COMMIT}.",
            "No grain/halation in a 3D LUT. No claim of matching a measured camera/film scan pair.",
            "Authored neutral print timing and soft gamut delivery; no per-image automatic correction.",
            *(["Fixed authored creative grade (Oklab lightness, hue and tint controls), the same for every photo."] if item.get("grade") else []),
        ] + item.get("extra_comments", []))
        lut = read_cube(cube)
        camera = lut.table[::2, ::2, ::2] if size == 65 else lut.table
        pf3 = ROOT / "profiles" / item["filename"]
        pf3.parent.mkdir(parents=True, exist_ok=True)
        encoded = build_profile(camera, item["title"], calibration, sharpness=item.get("sharpness", 0))
        pf3.write_bytes(encoded)
        decoded = parse_profile(encoded, calibration)
        np.testing.assert_allclose(decoded.lut_array(), camera, atol=.5 / 4095 + 1e-10)
        records.append({**item,
            "cube": str(cube.relative_to(ROOT)), "cube_size": size, "cube_sha256": sha(cube),
            "pf3": str(pf3.relative_to(ROOT)), "pf3_size": len(encoded), "pf3_sha256": sha(pf3),
            "pf3_grid": 33, "pf3_channel_bits": 12,
            "display_shaper": str(shaper_path.relative_to(ROOT)),
            "pf3_table_sha256": hashlib.sha256(decoded.fields[0x1070].data).hexdigest(),
            "model": receipt,
        })
        print("Wrote", cube.name, pf3.name, flush=True)
    manifest = ROOT / "research/bake-manifest.json"
    if only and manifest.exists():
        old = json.loads(manifest.read_text())
        retained = [x for x in old["looks"] if x["id"] not in only]
        records = sorted(retained + records, key=lambda x: [y["id"] for y in LOOKS].index(x["id"]))
    data = {"version": __version__, "upstream": "https://github.com/DhaliwalX/fotufilm-engine",
            "upstream_commit": ENGINE_COMMIT, "data_license": "CC-BY-SA-4.0",
            "input_contract": "encoded SDR sRGB IEC61966-2-1; Neutral-like rendering; fixed white balance",
            "camera_registration_tested": True, "camera_registration_evidence": "research/camera-registration-evidence.json",
            "camera_jpeg_match_tested": False,
            "looks": records}
    manifest.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--engine", type=Path, default=ROOT / "tools/FilmBake/.build/release/film-bake")
    p.add_argument("--size", type=int, default=65)
    p.add_argument("--only", choices=[x["id"] for x in LOOKS], action="append")
    args = p.parse_args()
    build(args.engine.resolve(), args.size, args.only)
