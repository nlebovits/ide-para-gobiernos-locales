#!/usr/bin/env bash
# Render every edition listed in languages.json into docs/, plus the
# language picker at docs/index.html.
#
#   scripts/build.sh          # all languages
#   scripts/build.sh es en    # only these
set -euo pipefail
cd "$(dirname "$0")/.."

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
