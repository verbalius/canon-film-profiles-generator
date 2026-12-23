#!/usr/bin/env python3
"""Turn Canon DPP exports of the example photos into web-size sRGB JPEGs.

Each photo needs two full-size sRGB exports from Digital Photo Professional
that differ only in Picture Style: IMG_1234_n (Neutral) and IMG_1234_s
(Standard). The Neutral one is the input every look expects; the Standard one
is the "Original" side of the comparison. Metadata is not copied, so no serial
numbers or location reach the published JPEGs. The exports stay local.
"""
from __future__ import annotations
import hashlib
import io
import json
from pathlib import Path

from PIL import Image, ImageCms, ImageOps

from stable_jpeg import save_jpeg

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "examples/source"
STANDARD = ROOT / "examples/standard"
LONG_EDGE = 1920
QUALITY = 90
CAMERA = "Canon PowerShot G7 X Mark III"
SUFFIXES = {".jpg", ".jpeg", ".tif", ".tiff"}
# One entry per photo: file name without _n/_s, title, role (one "main", one
# "colour", the rest "gallery") and crop (centre fraction kept per side).
CONFIG = ROOT / "examples/photos.json"
RECORD = ROOT / "research/example-sources.json"


def photo_id(photo):
    """File and link name: IMG_9549 -> img-9549."""
    return photo["photo"].lower().replace("_", "-")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def find_export(name, style):
    """The local DPP export of a photo, style "n" (Neutral) or "s" (Standard), or None."""
    wanted = f"{name}_{style}".lower()
    found = [p for p in SOURCE.iterdir() if p.stem.lower() == wanted and p.suffix.lower() in SUFFIXES]
    if len(found) > 1:
        raise SystemExit(f"Keep only one of: {', '.join(p.name for p in found)}")
    return found[0] if found else None


def load(path):
    with Image.open(path) as source:
        icc = source.info.get("icc_profile")
        if not icc or "srgb" not in ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(icc))).lower():
            raise SystemExit(f"{path.name} is not sRGB. Export it from DPP again with the sRGB colour space.")
        return ImageOps.exif_transpose(source).convert("RGB")


def reduce(image, keep):
    if keep < 1:
        w, h = image.size
        dw, dh = round(w * (1 - keep) / 2), round(h * (1 - keep) / 2)
        image = image.crop((dw, dh, w - dw, h - dh))
    image.thumbnail((LONG_EDGE, LONG_EDGE), Image.Resampling.LANCZOS)
    return image


def main():
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    records = []
    previous = {x["id"]: x for x in json.loads(RECORD.read_text())["images"]} if RECORD.exists() else {}
    STANDARD.mkdir(parents=True, exist_ok=True)
    for photo in json.loads(CONFIG.read_text(encoding="utf-8")):
        image_id, name, keep = photo_id(photo), photo["photo"], photo["crop"]
        out, standard_out = SOURCE / f"{image_id}.jpg", STANDARD / f"{image_id}.jpg"
        neutral, standard = find_export(name, "n"), find_export(name, "s")
        old = previous.get(image_id, {})
        same = (out.exists() and standard_out.exists() and old.get("output_sha256") == sha(out)
                and old.get("standard_sha256") == sha(standard_out) and old["centre_crop_fraction"] == keep)
        # A checkout without the exports keeps using the committed JPEGs.
        if same and ((not neutral and not standard) or (
                neutral and standard and old["neutral_export_sha256"] == sha(neutral)
                and old["standard_export_sha256"] == sha(standard))):
            records.append({**old, "name": photo["title"], "role": photo["role"]})
            continue
        if not neutral or not standard:
            raise SystemExit(f"{name} needs both DPP exports in {SOURCE.relative_to(ROOT)}: {name}_n.JPG and {name}_s.JPG")
        images = [load(neutral), load(standard)]
        original = images[0].size
        if images[1].size != original:
            raise SystemExit(f"{neutral.name} and {standard.name} have different sizes. Export both at full size.")
        images = [reduce(image, keep) for image in images]
        for image, target in zip(images, (out, standard_out)):
            save_jpeg(image, target, quality=QUALITY, optimize=True, icc_profile=icc)
        records.append({
            "id": image_id, "name": photo["title"], "role": photo["role"], "camera": CAMERA,
            "neutral_export": neutral.name, "neutral_export_sha256": sha(neutral),
            "standard_export": standard.name, "standard_export_sha256": sha(standard),
            "exports_redistributed": False, "export_dimensions": list(original), "centre_crop_fraction": keep,
            "path": str(out.relative_to(ROOT)), "output_dimensions": list(images[0].size),
            "output_sha256": sha(out), "output_bytes": out.stat().st_size,
            "standard_path": str(standard_out.relative_to(ROOT)), "standard_sha256": sha(standard_out),
        })
        print(out.name, images[0].size, flush=True)
    RECORD.write_text(json.dumps({
        "schema_version": 3,
        "purpose": "Identical-input comparisons of every look on G7 X Mark III RAW files.",
        "development": "Canon Digital Photo Professional exports of each RAW in sRGB, once in the Neutral and once in the "
                       "Standard Picture Style. Neutral is the input for the looks; Standard is the comparison image. "
                       f"Reduced to {LONG_EDGE} px longest edge, JPEG quality {QUALITY}, embedded sRGB, no metadata. "
                       "DPP renderings, not JPEGs made by the camera.",
        "images": records,
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
