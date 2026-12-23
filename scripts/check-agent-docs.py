#!/usr/bin/env python3
"""Fail on broken local links or heading anchors in the agent entry point."""
from pathlib import Path
from urllib.parse import unquote
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
for destination in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
    path, _, anchor = unquote(destination).partition("#")
    target = ROOT / path
    if not target.exists():
        errors.append(f"Missing target: {destination}")
        continue
    if anchor:
        headings = re.findall(r"^#{1,6} +(.+)$", target.read_text(encoding="utf-8"), re.M)
        slugs = {re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in headings}
        if anchor not in slugs:
            errors.append(f"Missing heading: {destination}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print("Agent document routes: OK")
