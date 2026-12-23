#!/usr/bin/env python3
"""Render the owner's photographs through the exact released CUBE files."""
from pathlib import Path
import json
import hashlib
import sys
from PIL import Image, ImageCms

ROOT = Path(__file__).resolve().parents[1]
RENDER_EDGE = 1920
sys.path.insert(0, str(ROOT / "src"))
from filmprofiles.cli import load_srgb, apply_image
from filmprofiles.lut import read_cube
from stable_jpeg import save_jpeg


def main():
    manifest = json.loads((ROOT / "research/bake-manifest.json").read_text())
    sources = json.loads((ROOT / "research/example-sources.json").read_text())["images"]
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    rows, source_images = [], {}
    for item in sources:
        image = load_srgb(ROOT / item["path"]).convert("RGB")
        # Rendered examples are web previews: at most RENDER_EDGE px.
        image.thumbnail((RENDER_EDGE, RENDER_EDGE), Image.Resampling.LANCZOS)
        source_images[item["id"]] = image
    # "Before" images: Canon's own Standard rendering, prepared by develop_examples.py.
    baseline = [{"source": x["id"], "output": x["standard_path"], "sha256": x["standard_sha256"]} for x in sources]
    for look in manifest["looks"]:
        lut = read_cube(ROOT / look["cube"])
        folder = ROOT / "examples/rendered" / look["id"]
        folder.mkdir(parents=True, exist_ok=True)
        for name, image in source_images.items():
            out = apply_image(image, lut)
            target = folder / (name + ".jpg")
            save_jpeg(out, target, quality=88, optimize=True, icc_profile=icc)
            rows.append({"look": look["id"], "source": name,
                         "lut_sha256": look["cube_sha256"],
                         "output": str(target.relative_to(ROOT)),
                         "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
    (ROOT / "research/example-renders.json").write_text(json.dumps({
        "method": "Tetrahedral interpolation of the exact released CUBE; no extra grading, grain, sharpening or per-image auto settings.",
        "scope": "Desktop LUT previews; not physical film scans or camera JPEGs.",
        "baseline": {"description": "Comparison images: Canon DPP Standard exports of the same RAW files.",
                     "renders": baseline},
        "renders": rows
    }, indent=2) + "\n")
    print("Rendered", len(rows), "photo examples.")


if __name__ == "__main__": main()
