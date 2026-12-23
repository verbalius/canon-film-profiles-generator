#!/usr/bin/env python3
"""Verify all released data and deterministically reconstruct every PF3."""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from bake import LOOKS
from filmprofiles.lut import read_cube
from filmprofiles.pf3 import Field, build_profile, calibrate_identity, encode_fields, parse_profile


def validate():
    manifest = json.loads((ROOT / "research/bake-manifest.json").read_text())
    looks = {x["id"] for x in LOOKS}
    assert len(manifest["looks"]) == len(looks)
    assert {x["id"] for x in manifest["looks"]} == looks
    assert len(list((ROOT / "luts").glob("*.cube"))) == len(looks)
    assert len(list((ROOT / "profiles").glob("*.PF3"))) == len(looks)
    calibration = calibrate_identity((ROOT / "resources/neutral-calibration.pf3").read_bytes())
    for item in manifest["looks"]:
        for key in ("cube", "pf3"):
            assert hashlib.sha256((ROOT / item[key]).read_bytes()).hexdigest() == item[key + "_sha256"]
        cube = read_cube(ROOT / item["cube"])
        assert cube.size == 65
        expected = cube.table[::2, ::2, ::2]
        raw = (ROOT / item["pf3"]).read_bytes()
        profile = parse_profile(raw, calibration)
        assert profile.title == item["title"] and profile.base_style == 0x84
        assert profile.fields[0x1070] == profile.fields[0x1071]
        np.testing.assert_allclose(profile.lut_array(), expected, atol=.5/4095 + 1e-10)
        projection = json.loads((ROOT / item["camera_projection"]).read_text())
        extra = {int(key, 16): Field(value["kind"], bytes.fromhex(value["data_hex"]))
                 for key, value in projection["fields"].items()}
        reconstructed = dict(parse_profile(build_profile(expected, item["title"], calibration, sharpness=item.get("sharpness", 0)), calibration).fields)
        reconstructed.update(extra)
        assert encode_fields(reconstructed, calibration) == raw
        assert cube.table.min() > 1e-9 and cube.table.max() < 1 - 1e-9, "Hard-clipped colours in " + item["id"]
        gray = np.linspace(0, 1, 8193)
        response = cube.apply(np.stack([gray] * 3, axis=-1))
        assert np.min(np.diff(response.mean(axis=-1))) > 0, "Flat or reversed gray interval"
        if item["id"] in {"trix400", "trix400plus", "hp5plus400", "hp5plus400plus"}:
            assert np.ptp(cube.table, axis=-1).max() < 2e-5
    examples = json.loads((ROOT / "research/example-renders.json").read_text())
    sources = json.loads((ROOT / "research/example-sources.json").read_text())["images"]
    for item in sources:
        assert hashlib.sha256((ROOT / item["path"]).read_bytes()).hexdigest() == item["output_sha256"]
    # The "Original" side of the comparison page.
    baseline = examples["baseline"]["renders"]
    assert {x["source"] for x in baseline} == {x["id"] for x in sources} and len(baseline) == len(sources)
    assert {p.stem for p in (ROOT / "examples/standard").glob("*.jpg")} == {x["id"] for x in sources}
    for row in baseline:
        assert hashlib.sha256((ROOT / row["output"]).read_bytes()).hexdigest() == row["sha256"]
    assert len(examples["renders"]) == len(sources) * len(looks)
    for row in examples["renders"]:
        assert hashlib.sha256((ROOT / row["output"]).read_bytes()).hexdigest() == row["sha256"]
        look = next(x for x in manifest["looks"] if x["id"] == row["look"])
        assert row["lut_sha256"] == look["cube_sha256"]
    # Canon's native reports cover earlier versions of five looks, so no released
    # file may claim them.
    native_text = (ROOT / "research/canon-native-validation.json").read_text()
    for row in manifest["looks"]:
        assert row["native_canon_validated"] is False and row["pf3_sha256"] not in native_text
    print(f"Verified {len(looks)} LUTs, exact PF3 reconstruction, gray continuity and {len(examples['renders'])} linked examples.")


if __name__ == "__main__": validate()
