"""Build Final-00 Start Here (curated file list + 4-day plan)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "/home/user/STAT2101/Chapter3/src")
import buildF
from ch3lib import markup
buildF.SERIES.insert(0, ("00-Start-Here", "Start Here Plan", "00 · Start here"))
buildF.CHIPS = {0: ["<strong>Files</strong> to use", "<strong>4-day</strong> plan"], **{k + 1: v for k, v in buildF.CHIPS.items()}}
m = buildF.page(0, markup(open("frag/00.html", encoding="utf-8").read(), buildF.FIGS))
s = open(m["src"], encoding="utf-8").read().replace("STAT 2101 final review: 4 files.", "STAT 2101 final review.")
open(m["src"], "w", encoding="utf-8").write(s)
json.dump([m], open("manifest0.json", "w"), indent=1)
