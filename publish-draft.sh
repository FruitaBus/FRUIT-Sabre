#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo=FruitaBus/ZeroK-MacOS
tag=redoubt-v0.3.21
command -v gh >/dev/null || { echo 'Install GitHub CLI first.' >&2; exit 1; }
gh auth status
shasum -a 256 -c SHA256SUMS.txt
if gh release view "$tag" --repo "$repo" >/dev/null 2>&1; then
  echo "Release already exists: $tag. No changes made." >&2; exit 1
fi
gh release create "$tag" \
  Redoubt-v0.3.21.sdz Redoubt-v0.3.21.sdz.sha256 \
  Redoubt-v0.3.21-Source.zip Redoubt-v0.3.21-Source.zip.sha256 \
  MODEL_PREVIEW.png TRACK_COMPARISON.png START_HERE.txt VALIDATION.txt \
  --repo "$repo" --target main \
  --title 'F.R.U.I.T. Redoubt v0.3.21 - Armor Overhaul & Track Refinement' \
  --notes-file RELEASE_NOTES.md --draft --prerelease --latest=false
gh release view "$tag" --repo "$repo" --web
