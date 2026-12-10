#!/usr/bin/env bash
set -euo pipefail

out=${1:?usage: BOBINE_RELEASES=DIR site/build.sh OUTPUT_DIR}
releases=$(realpath "${BOBINE_RELEASES:?docs/releases of a Bobine checkout with its full history}")
root=$(git rev-parse --show-toplevel)
cd "$root"

site/check-summary.sh

src=$(mktemp -d)
dates=$(mktemp)
trap 'rm -rf "$src" "$dates"' EXIT
git ls-files -z | tar --null -T - -cf - | tar -x -C "$src"
rm -rf "$src/.github"
python3 site/charts.py site/performance.json "$src/docs/performance"
python3 site/releases.py "$releases" "$src" > "$dates"
mkdir -p "$out"
mdbook build "$src" --dest-dir "$(realpath "$out")"
python3 site/seo.py "$out" "$src" "$dates"
rm -rf "$out/book.toml" "$out/site/build.sh" "$out/site/check-summary.sh" \
  "$out/site/charts.py" "$out/site/test_charts.py" \
  "$out/site/seo.py" "$out/site/test_seo.py" \
  "$out/site/releases.py" "$out/site/test_releases.py" \
  "$out/site/performance.json" \
  "$out/site/theme" "$out/site/style.css"
