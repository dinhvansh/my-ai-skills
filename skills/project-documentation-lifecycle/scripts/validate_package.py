#!/usr/bin/env python3
"""Offline structural validation; does not assert project correctness or agent runtime behavior."""
import csv
import json
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "templates/manifest.json").read_text(encoding="utf-8"))
items = manifest["templates"]
errors = []
def check(ok, msg):
    if not ok:
        errors.append(msg)
check(len(items) == manifest["template_count"] == 40, "Expected exactly 40 templates")
counts = Counter(x["phase"] for x in items)
check(len(counts) == manifest["phase_count"] == 8 and set(counts.values()) == {5}, "Expected 8 phases with 5 templates each")
check(set(counts) == {p["id"] for p in manifest["phases"]}, "Phase mismatch")
check(len({x["id"] for x in items}) == len(items), "Duplicate template IDs")
check(len({x["path"] for x in items}) == len(items), "Duplicate paths")
actual = {str(p.relative_to(ROOT)).replace("\\", "/") for p in (ROOT / "templates").glob("*/*") if p.is_file() and p.suffix in (".md", ".csv")}
check(actual == {x["path"] for x in items}, "Template files differ from manifest")
for item in items:
    path = ROOT / item["path"]
    check(path.is_file(), f"Missing {path}")
    if not path.is_file():
        continue
    text = path.read_text(encoding="utf-8")
    if item["format"] == "csv":
        rows = list(csv.reader(text.splitlines()))
        check(len(rows) == 1 and rows[0] == item["fields"] and len(set(rows[0])) == len(rows[0]), f"Invalid CSV schema {path}")
    else:
        check(text.startswith("# ") and "Document control" in text and "Open questions and limitations" in text and "Change and review history" in text, f"Missing document control {path}")
        check(len(re.findall(r"^## \d+\.", text, re.M)) == len(item["fields"]), f"Section count mismatch {path}")
for path in ROOT.rglob("*.md"):
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        if "://" not in target and not target.startswith("#"):
            check((path.parent / target.split("#")[0]).exists(), f"Broken link {path}: {target}")
check((ROOT / "SKILL.md").read_text(encoding="utf-8").startswith("---\nname: project-documentation-lifecycle\n"), "Skill frontmatter missing")
if errors:
    raise SystemExit("\n".join(errors))
print("PASS: 40 templates, 8 phases, unique IDs, CSV schemas, Markdown controls, local links.")
