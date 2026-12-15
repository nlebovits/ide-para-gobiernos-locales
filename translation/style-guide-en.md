# English translation style guide

The English must read as if a fluent English-speaking practitioner wrote it. It is not a literal translation. Translators should restructure sentences, split long Spanish sentences, drop redundant intensifiers, and pick the natural English idiom, while keeping every claim, example, and nuance of the original and the author's first-person voice and register. Nothing is added or removed in substance.

## Voice and usage

- Write for elected officials and technical staff in US English. Use *I* where Gazaba speaks for himself and preserve *we* where he includes colleagues or the reader. Keep his direct questions, practical judgments, and shifts between conversational and technical language.
- Split long sentences within the same paragraph. Turn nominalizations into verbs where the actor is clear. For example, *realizar un relevamiento de los datos existentes* can become “inventory the data you already have” when the author is advising the reader directly. Cut repeated intensifiers while retaining meaningful qualifiers, obligations, and emphasis.
- Use the fixed English titles in the [glossary](glossary-es-en.md) verbatim, including when a link explicitly names that chapter or section. Use sentence case for headings and run-in labels, retaining capitalization for proper names and acronyms. Preserve all bold and italic spans, including run-ins and standalone bold labels. Move the emphasis with the same idea when you restructure a sentence.
- Use “double quotation marks” for Spanish «guillemets» and ‘single quotation marks’ for quotes nested inside them. Use US punctuation placement in prose. Preserve literal strings, identifiers, and code as written.
- Use US number and date conventions, such as `1,000`, `2.5`, `100%`, `10 m`, and `November 19, 2026`. Keep the source units and magnitudes. In tables that reproduce a data dictionary, keep numeric values and their precision, codes, field names, and literal identifiers as given. Translate headings, descriptions, unit names, and illustrative domain labels consistently with the prose. For example, `2.00 a 30.00` becomes `2.00 to 30.00`, and `Metros` becomes `Meters`.
- At the first prose use in each chapter, give the English expansion followed by the acronym. Use English acronyms for generic concepts, such as *spatial data infrastructure (SDI)*, *geographic information system (GIS)*, and *coordinate reference system (CRS)*. Retain the established acronym of an Argentine body or named program, such as *Argentina’s Spatial Data Infrastructure (IDERA)*. Follow the glossary for local identifiers and the feature catalog. An acronym in a heading or figure does not count as a prose introduction.
- Translate official Spanish quotations, including IDERA’s definitions. Keep quotation formatting, attribution, and citations. Treat the English as a translation of the cited Spanish wording and make no claim that it is an official English version.
- Correct obvious Spanish typos silently in the translation. Record the filename, location, source form, and correction in the translator’s notes file. Examples include `OpenIA` → `OpenAI`, `instituticiones` → `instituciones`, `plataformaos` → `plataformas`, and `catálago` → `catálogo`. Flag possible factual or caption discrepancies in those notes for the coordinator’s decision.

## Quarto Markdown

- Use the same filenames, heading levels, paragraph boundaries, and list structure. Copy existing heading IDs and attributes exactly, including `{#sec-...}` and `{.unnumbered}`. Keep bold labels in their original Markdown form.
- Keep footnote labels such as `[^1]` at the same point in the text, attached to the corresponding translated phrase or claim. Keep their definitions at the end of the file, in source order.
- Keep figure and table IDs such as `{#fig-2-1}` and `{#tbl-3-1}`, cross-references such as `@sec-osm` and `[-@sec-osm]`, and citation keys such as `@sabatier1986` unchanged. Preserve table structure and translate captions and any existing alt text.
- Keep image paths and link URLs exactly as written, including relative paths, anchors, and destinations in Spanish. Translate descriptive link text. Keep product names and URLs used as visible link text. Carry over an explicit source language note such as `(en inglés)` as `(in English)`, or `(en español)` as `(in Spanish)`, only where it still helps the reader. Leave unmarked links unmarked.
- Preserve the `::: {#fig-... layout-ncol=N}` fence, panel order, individual image entries, and caption position for multipanel figures.
- Figures listed under "Translated figures" in the [figure inventory](figures-with-spanish-text.md) point to `/images/en/<figure>.png` and get no note. For every other `Yes` in the **Spanish text?** column, put the following exact block on its own lines immediately after the figure, separated by a blank line. For a multipanel figure, add it once, after the closing `:::`, if any panel is marked `Yes`.

  ```markdown
  ::: {.figure-lang-note}
  The text in this figure is in Spanish.
  :::
  ```

## Rules added after the first draft

- The Spanish puts guillemets around software and product names for
  emphasis («QGIS», «Python», «GeoLibre»). Drop those quotation marks in
  English. Keep quotation marks for real quotations, the author's coined
  phrases, maxims, labels and attribute values (“Off”, “Out of service”),
  and terms the author introduces as terms.
- §4.3, footnote 14 context: the SDI coordination office asks the
  department that owns a layer for formal authorization to publish or
  unpublish it. The layer belongs to that department, not to the office.
- Use *Open Data Kit (ODK)* for OpenDataKit, and *Rust* for RUST.
- Keep the source's technical claims as written, even where they are
  broad or debatable. Record doubts in your notes. Do not soften or
  correct them in the English.
