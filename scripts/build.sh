#!/usr/bin/env bash
# Render every edition listed in languages.json into docs/, plus the
# language picker at docs/index.html. Each edition renders to HTML and
# to a PDF (LaTeX). Install TinyTeX first: quarto install tinytex
#
#   scripts/build.sh          # all languages
#   scripts/build.sh es en    # only these
set -euo pipefail
cd "$(dirname "$0")/.."

# Prefer Quarto's TinyTeX over a system TeX Live, which cannot install
# the missing LaTeX packages the PDF needs.
for bin in "$HOME"/.TinyTeX/bin/*; do
  [ -d "$bin" ] && PATH="$bin:$PATH"
done

if [ "$#" -gt 0 ]; then
  langs=("$@")
else
  mapfile -t langs < <(python3 -c 'import json
for l in json.load(open("languages.json")): print(l["code"])')
fi

for lang in "${langs[@]}"; do
  echo "==> Rendering ${lang}"
  quarto render --profile "${lang}"
done

cp landing/index.html languages.json images/cover.jpg images/favicon.png docs/
touch docs/.nojekyll
