#!/usr/bin/env bash
set -euo pipefail

out=${1:?usage: site/build.sh OUTPUT_DIR}
root=$(git rev-parse --show-toplevel)
cd "$root"

site/check-summary.sh

src=$(mktemp -d)
trap 'rm -rf "$src"' EXIT
git ls-files -z | tar --null -T - -cf - | tar -x -C "$src"
rm -rf "$src/.github"
python3 site/charts.py site/performance.json "$src/docs/performance"
mkdir -p "$out"
mdbook build "$src" --dest-dir "$(realpath "$out")"
python3 site/seo.py "$out"
rm -rf "$out/book.toml" "$out/site/build.sh" "$out/site/check-summary.sh" \
  "$out/site/charts.py" "$out/site/test_charts.py" \
  "$out/site/seo.py" "$out/site/test_seo.py" \
  "$out/site/performance.json" \
  "$out/site/theme" "$out/site/style.css"
