"""Check that every edition has the same structure as the Spanish source.

For each chapter file in es/, the same file must exist in every other
language listed in languages.json, with the same:

- heading levels and heading attributes ({#sec-...}, {.unnumbered})
- footnote labels, both references and definitions
- figure and table IDs, and image paths
- cross-references (@sec-..., [-@sec-...]) and citations (@key)
- link URLs

Languages marked "draft": true in languages.json are reported but do not
fail the check, so a new translation can be merged while in progress.

Usage: python3 scripts/check-structure.py
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "es"


def heading_shape(text):
    shapes = []
    for line in text.splitlines():
        m = re.match(r"^(#{1,6})\s+.*?(\{[^}]*\})?\s*$", line)
        if m:
            shapes.append(f"{m.group(1)} {m.group(2) or ''}".strip())
    return shapes


def features(text):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    return {
        "headings": heading_shape(body),
        "footnote refs": Counter(re.findall(r"(?<!^)(?<!\n)\[\^([^\]]+)\]", body)),
        "footnote defs": Counter(re.findall(r"^\[\^([^\]]+)\]:", body, re.M)),
        "figure/table IDs": Counter(re.findall(r"#((?:fig|tbl)-[\w-]+)", body)),
        "image paths": Counter(re.findall(r"\]\((/images/[^)\s]+)\)", body)),
        "cross-references": Counter(re.findall(r"@((?:sec|fig|tbl)-[\w-]+)", body)),
        "citations": Counter(
            k for k in re.findall(r"(?<![\w.])@([A-Za-z][\w]*\d{4}[a-z]?)", body)
        ),
        "link URLs": Counter(re.findall(r"\]\((https?://[^)\s]+)\)", body)),
    }


def compare(src, dst):
    problems = []
    for key, want in src.items():
        got = dst[key]
        if want != got:
            if isinstance(want, Counter):
                missing = dict(want - got)
                extra = dict(got - want)
                problems.append(f"{key}: missing {missing or '{}'}, extra {extra or '{}'}")
            else:
                problems.append(f"{key}: expected {want}, got {got}")
    return problems


def main():
    langs = json.loads((ROOT / "languages.json").read_text())
    chapters = sorted(p.name for p in (ROOT / SOURCE).glob("*.qmd"))
    failed = False
    for lang in langs:
        code = lang["code"]
        if code == SOURCE:
            continue
        draft = lang.get("draft", False)
        label = f"{code} (draft)" if draft else code
        issues = []
        for name in chapters:
            src_file = ROOT / SOURCE / name
            dst_file = ROOT / code / name
            if not dst_file.exists():
                issues.append(f"{code}/{name}: file missing")
                continue
            for p in compare(features(src_file.read_text()), features(dst_file.read_text())):
                issues.append(f"{code}/{name}: {p}")
        if issues:
            print(f"== {label}: {len(issues)} problem(s)")
            for i in issues:
                print("  " + i)
            failed = failed or not draft
        else:
            print(f"== {label}: matches {SOURCE}/ ({len(chapters)} files)")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
