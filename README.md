# Infraestructura de Datos Espaciales para Gobiernos Locales

A roadmap for municipal governments that want to build a spatial data
infrastructure (SDI), by Federico Javier Gazaba. The book is written in
Spanish from his experience running the SDI of the Municipality of
Pergamino, Argentina. This repository publishes it as a multilingual
Quarto book.

- Español: <https://nlebovits.github.io/ide-para-gobiernos-locales/es/>
- English: <https://nlebovits.github.io/ide-para-gobiernos-locales/en/>
- Português: <https://nlebovits.github.io/ide-para-gobiernos-locales/pt/>

The Spanish text is the original, converted from the author's PDF
(`source/`). Other editions are translations of it.

## Layout

| Path | Contents |
|------|----------|
| `es/`, `en/`, `pt/` | One `.qmd` file per chapter. Every language uses the same file names. |
| `index.qmd` | Home page. Pulls in `<lang>/_index.qmd` for the edition being rendered. |
| `_quarto.yml` | Settings shared by every edition. |
| `_quarto-<lang>.yml` | One Quarto profile per edition: title, language, chapter list. |
| `languages.json` | The list of editions. The build, the language picker, and the language switcher read it. |
| `images/` | Figures, shared by every edition. |
| `references.bib`, `apa.csl` | Bibliography and citation style. |
| `translation/` | Glossary, style guide, and the list of figures with Spanish text. |
| `landing/index.html` | Language picker published at the site root. |
| `scripts/` | Build, structure check, and new-language scripts. |

## Build

Requires [Quarto](https://quarto.org) 1.5 or later and Python 3.

```bash
scripts/build.sh            # every edition into docs/
scripts/build.sh es         # one edition
quarto preview --profile en # live preview of one edition
```

Pushing to `main` renders every edition and deploys `docs/` to GitHub
Pages.

## Checks

```bash
pre-commit install
pre-commit run --all-files
python3 scripts/check-structure.py
```

`check-structure.py` compares each edition with the Spanish source. Each
chapter must have the same headings, heading IDs, footnotes, figures,
tables, cross-references, citations, and link URLs. CI runs both checks on
every pull request.

## Add a language

```bash
python3 scripts/add-language.py fr "Français" fr-FR
```

The script copies the Spanish chapters into `fr/`, creates
`_quarto-fr.yml`, adds the edition to `index.qmd`, and lists it in
`languages.json` as a draft. Translate the files in `fr/` in place and
the titles in `_quarto-fr.yml`, plus the `title`, `read`, and `note`
fields for `fr` in `languages.json`, which label its card on the landing
page. Then remove `"draft": true` from
`languages.json`. The build, the deploy, and the language switcher pick up
the new edition from `languages.json`.

Each edition has a glossary and style guide in `translation/`
(`glossary-es-<lang>.md`, `style-guide-<lang>.md`). A new edition
translates from the Spanish and can start from the structure and rules
of an existing one.

## License

[CC BY-SA 4.0](LICENSE), as published by the author. Translations are
adaptations under the same license and credit the original author.
