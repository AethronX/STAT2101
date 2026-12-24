#!/bin/bash
# usage: fitsheet.sh sheet.py sheet.json pdf  -> largest Z (1.0..1.6) that keeps one page
best=""; for Z in 1.60 1.55 1.50 1.45 1.40 1.35 1.30 1.25 1.20 1.15 1.10 1.05 1.00 0.95 0.90; do
  Z=$Z python3 "$1" >/dev/null && node /home/user/STAT2101/common/one.js "$2" && n=$(pdfinfo "$3" | awk '/Pages/{print $2}')
  if [ "$n" = "1" ]; then best=$Z; break; fi; done; echo "Z=$best"
