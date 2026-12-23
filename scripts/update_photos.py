#!/usr/bin/env python3
"""Add, change or remove example photos and rebuild the page in one step.

Export each photo from Canon DPP twice, as IMG_1234_n (Neutral) and IMG_1234_s
(Standard), put both in examples/source and run:

    .venv/bin/python scripts/update_photos.py

Titles, order and crop live in examples/photos.json.
Instructions: docs/ADD_PHOTOS.md
"""
from __future__ import annotations
import json
from pathlib import Path
import re

from PIL import Image

import check_docs
import develop_examples
import examples
import validate
from develop_examples import CONFIG, ROOT, SOURCE, SUFFIXES, find_export, photo_id

CAMERA = "PowerShot G7 X Mark III"
EXPORT_NAME = re.compile(r"(IMG_\d{4})_n", re.IGNORECASE)
CREDITS = ROOT / "examples/source/CREDITS.md"
START, END = "<!-- photos:start -->", "<!-- photos:end -->"


def load_page_generator():
    """Load scripts/site.py by path: its name is also a standard library module."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("page_generator", ROOT / "scripts/site.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def camera_model(path: Path) -> str:
    with Image.open(path) as image:
        return str(image.getexif().get(272, "")).strip()


def update_list(photos):
    """Drop removed photos, append new exports and keep the main and colour roles filled."""
    kept = []
    for photo in photos:
        if find_export(photo["photo"], "n") or (SOURCE / f"{photo_id(photo)}.jpg").exists():
            kept.append(photo)
        else:
            print(f"- Removed {photo['title']} ({photo['photo']}: its exports and JPEG are gone)")
    known = {p["photo"].lower() for p in kept}
    for path in sorted(SOURCE.iterdir()):
        match = EXPORT_NAME.fullmatch(path.stem)
        if not match or path.suffix.lower() not in SUFFIXES or match[1].lower() in known:
            continue
        name = match[1].upper()
        if not find_export(name, "s"):
            print(f"  Skipped {path.name}: its Standard export {name}_s is missing")
            continue
        try:
            model = camera_model(path)
        except OSError as error:
            print(f"  Skipped {path.name}: cannot read it ({error})")
            continue
        if CAMERA not in model:
            print(f"  Skipped {path.name}: taken with {model or 'an unknown camera'}, not a G7 X Mark III")
            continue
        title = "Photo " + name[-4:]
        kept.append({"photo": name, "title": title, "role": "gallery", "crop": 1.0})
        print(f'+ Added {name} as "{title}"')
    if len(kept) < 2:
        raise SystemExit("At least two photos are needed: the page opens with a main and a colour scene.")
    for role in ("main", "colour"):
        holders = [p for p in kept if p["role"] == role]
        for extra in holders[1:]:
            extra["role"] = "gallery"
        if not holders:
            chosen = next(p for p in kept if p["role"] == "gallery")
            chosen["role"] = role
            print(f"  {chosen['title']} is now the {role} scene")
    return kept


def write_list(photos):
    CONFIG.write_text("[\n" + ",\n".join("  " + json.dumps(p, ensure_ascii=False) for p in photos) + "\n]\n",
                      encoding="utf-8")


def remove_outputs(photo_ids):
    for name in photo_ids:
        for path in [SOURCE / f"{name}.jpg", ROOT / f"examples/standard/{name}.jpg",
                     *(ROOT / "examples/rendered").glob(f"*/{name}.jpg")]:
            path.unlink(missing_ok=True)


def write_credits(photos):
    lines = []
    for p in photos:
        notes = [{"main": "main comparison scene", "colour": "colour comparison scene"}.get(p["role"])]
        notes += ["centre crop" if p["crop"] < 1 else None]
        notes = ", ".join(n for n in notes if n)
        lines.append(f"- `{photo_id(p)}.jpg`: {p['title']}" + (f" ({notes})" if notes else ""))
    text = CREDITS.read_text(encoding="utf-8")
    head, rest = text.split(START)
    CREDITS.write_text(head + START + "\n" + "\n".join(lines) + "\n" + END + rest.split(END)[1], encoding="utf-8")


def main():
    record = ROOT / "research/example-sources.json"
    before = {x["id"] for x in json.loads(record.read_text())["images"]}
    photos = update_list(json.loads(CONFIG.read_text(encoding="utf-8")))
    write_list(photos)
    develop_examples.main()
    remove_outputs(before - {photo_id(p) for p in photos})
    print("Rendering every look; this takes a moment.", flush=True)
    examples.main()
    write_credits(photos)
    load_page_generator().main()
    validate.validate()
    check_docs.check()
    print(f"\nDone: {len(photos)} photos. Open index.html to check the page, then commit and push to publish it.")
    if any(p["title"].startswith("Photo ") for p in photos):
        print("New photos have placeholder titles. Edit examples/photos.json and run this again to name them.")


if __name__ == "__main__":
    main()
