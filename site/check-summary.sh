#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
missing=0
while read -r page; do
  if ! grep -qF "($page)" SUMMARY.md; then
    echo "ERROR: $page is not listed in SUMMARY.md" >&2
    missing=1
  fi
done < <(git ls-files --cached --others --exclude-standard '*.md' \
  ':!:SUMMARY.md' ':!:.github/*')
exit "$missing"
