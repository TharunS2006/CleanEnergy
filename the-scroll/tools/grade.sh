#!/usr/bin/env bash
# Applies the film's one grade (contrast lift, vignette, grain) to every scene image.
# Run after tools/build.py (build.py rewrites the scene files and drops the grading).
set -e
G='{"adjust":{"contrast":0.12},"details":{"vignette":0.45,"grain":0.18}}'
for f in compositions/s*.html; do
  npx -y hyperframes@0.10.41 media-treatment --file "$f" --selector "img" --grading "$G" --apply --json > /dev/null
  echo "graded $f"
done
