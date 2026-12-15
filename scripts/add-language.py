"""Add a new language edition of the book.

    python3 scripts/add-language.py pt "Português" pt-BR

This creates, for language code <code>:

- <code>/ with a copy of every Spanish source file, ready to translate
  in place (same file names, IDs, footnotes, and figures)
- _quarto-<code>.yml, the Quarto profile for the edition
- an include block in index.qmd for the edition's front matter
- an entry in languages.json marked "draft": true

languages.json drives the build (scripts/build.sh), the publish
workflow, the language picker, and the language switcher, so nothing
else needs editing. Remove "draft": true once the translation is done.
"""

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "es"


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    code, label, lang_tag = sys.argv[1:]
    if not re.fullmatch(r"[a-z]{2,3}", code):
        sys.exit(f"language code must be 2-3 lowercase letters, got {code!r}")

    langs = json.loads((ROOT / "languages.json").read_text())
    if any(l["code"] == code for l in langs):
        sys.exit(f"{code} is already in languages.json")

    # 1. Chapter files, copied from the Spanish source.
    dest = ROOT / code
    if dest.exists():
        sys.exit(f"{dest} already exists")
    shutil.copytree(ROOT / SOURCE, dest)

    # 2. Quarto profile, derived from the Spanish one.
    profile = (ROOT / f"_quarto-{SOURCE}.yml").read_text()
    profile = profile.replace(f"docs/{SOURCE}", f"docs/{code}")
    profile = re.sub(r"(?m)^lang: .*$", f"lang: {lang_tag}", profile)
    profile = profile.replace(f"    - {SOURCE}/", f"    - {code}/")
    profile = profile.replace(f"/{SOURCE}/\n", f"/{code}/\n")
    # The Spanish-only table label does not apply to other languages.
    profile = re.sub(r"\n# The original calls tables[^\n]*\ncrossref:\n(?:  [^\n]*\n)+", "\n", profile)
    profile = profile.replace(
        "book:\n  title:", "# Translate the title, subtitle, and home-title.\nbook:\n  title:"
    )
    (ROOT / f"_quarto-{code}.yml").write_text(profile)

    # 3. Front-matter include on the shared home page.
    index = ROOT / "index.qmd"
    index.write_text(
        index.read_text().rstrip("\n")
        + f'\n\n::: {{.content-visible when-profile="{code}"}}\n'
        + f"{{{{< include {code}/_index.qmd >}}}}\n:::\n"
    )

    # 4. Language list.
    # title, read, and note label the edition's card on the landing page.
    # They start in Spanish; translate them with the edition.
    spanish = next(l for l in langs if l["code"] == SOURCE)
    langs.append(
        {
            "code": code,
            "label": label,
            "title": spanish["title"],
            "read": spanish["read"],
            "note": "Translation",
            "draft": True,
        }
    )
    (ROOT / "languages.json").write_text(json.dumps(langs, indent=2, ensure_ascii=False) + "\n")

    print(f"Added {code}. Translate the files in {code}/, the titles in _quarto-{code}.yml,")
    print(f"and the title, read, and note fields for {code} in languages.json.")
    print(f"Preview with: quarto preview --profile {code}")


if __name__ == "__main__":
    main()
