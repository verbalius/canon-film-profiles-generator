#!/usr/bin/env python3
"""Check local documentation/media targets and the generated site contract."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


NUMBERS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
           "seventeen eighteen nineteen twenty").split()


def check_looks():
    """Only the README and release notes headlines state a look count; both must match the manifest."""
    looks = json.loads((ROOT / "research/bake-manifest.json").read_text())["looks"]
    count = len(looks)
    words = {str(count), NUMBERS[count] if count < len(NUMBERS) else str(count)}
    readme = (ROOT / "README.md").read_text()
    for name, text in (("README.md", readme), ("RELEASE_NOTES.md", (ROOT / "RELEASE_NOTES.md").read_text())):
        stated = re.search(r"([\w-]+) film-inspired looks", text)
        assert stated and stated[1].lower() in words, f"{name} must say how many looks there are: {count}"
    for look in looks:
        for key in ("pf3", "cube"):
            assert f"]({look[key]})" in readme, f"README.md has no link to {look[key]}"


class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.values = []
    def handle_starttag(self, tag, attrs):
        self.values.extend(value for key, value in attrs if key in {"href", "src"} and value)


def check():
    missing = []
    for path in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("examples/**/*.md")]:
        for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text()):
            target = target.split("#", 1)[0]
            if target and "://" not in target and not (path.parent / unquote(target)).exists():
                missing.append((str(path.relative_to(ROOT)), target))
    site = ROOT / "index.html"
    parser = Links(); parser.feed(site.read_text())
    for target in parser.values:
        if target and "://" not in target and not target.startswith("#") and not (ROOT / unquote(target)).exists():
            missing.append((site.name, target))
    assert not missing, missing
    assert "@@DATA@@" not in site.read_text()
    check_looks()
    print("Local documentation, gallery and download-pack links verified.")


if __name__ == "__main__": check()
