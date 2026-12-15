# Agent notes for ide-para-gobiernos-locales

A Quarto book with one edition per language. Spanish (`es/`) is the
original; every other language is a translation of it.

## Rules

- `es/` holds the author's text as published. Do not edit its wording.
  Fix only conversion errors, checked against `source/*.pdf`.
- Every edition uses the same file names as `es/`. Keep heading levels,
  heading attributes (`{#sec-...}`, `{.unnumbered}`), footnote labels,
  figure and table IDs, image paths, cross-references, citation keys, and
  link URLs identical across languages. `python3 scripts/check-structure.py`
  enforces this.
- Footnote labels carry their chapter number (`[^c2-1]` is chapter 2,
  note 1). The PDF joins every chapter into one document, where plain
  `[^1]` labels would collide.
- Each translation follows `translation/style-guide-<lang>.md` and uses
  the terms in `translation/glossary-es-<lang>.md` (English: `en`,
  Brazilian Portuguese: `pt`). Translate from the Spanish. Add new terms
  to the glossary instead of choosing a rendering in one chapter only.
- Diagrams with Spanish text have a translated version per edition in
  `images/<lang>/`, with the same file name. Other figures with Spanish
  text, mostly screenshots, keep the Spanish image and get a
  `::: {.figure-lang-note}` block in non-Spanish editions. Both lists are
  in `translation/figures-with-spanish-text.md`.
- The language list lives in `languages.json`. Add a language with
  `scripts/add-language.py`, not by hand.

## Commands

- Build: `scripts/build.sh [lang ...]`
- Preview: `quarto preview --profile <lang>`
- Checks: `pre-commit run --all-files` and
  `python3 scripts/check-structure.py`
