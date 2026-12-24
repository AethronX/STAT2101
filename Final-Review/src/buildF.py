"""Build files 02-04 of the final-review set: HTML -> manifest for make-pdf.js."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/Chapter3/src")
import figsF, figs5
from ch3lib import head, markup
OUT = "/home/user/STAT2101/Final-Review"; HTML = os.path.join(OUT, "html")
FIGS = figsF.build()
R_CSS = """<style>
span.g{text-transform:none}
pre.rout{font-family:var(--mono);font-size:.78rem;line-height:1.45;background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--ink-4);border-radius:3px;padding:7px 10px;margin:6px 0 8px;white-space:pre-wrap;break-inside:avoid;color:var(--fg)}
</style>"""
X_CSS = """<style>
.drill td:first-child{width:3%} .drill td{vertical-align:top}
.kv td:first-child{white-space:nowrap;font-weight:600}
.big3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin:8px 0}
.big3 > div{border:1px solid var(--rule);border-top:4px solid var(--sec);border-radius:4px;padding:8px 10px;background:var(--surface);break-inside:avoid}
.big3 h4{margin:0 0 4px;font-family:var(--mono);font-size:12px;color:var(--sec)}
.big3 p{margin:0 0 4px}
.c1{--sec:var(--ink-1)} .c2{--sec:var(--ink-2)} .c3{--sec:var(--ink-3)} .c4{--sec:var(--ink-4)}
</style>"""
SERIES = [("01-Master-Sheet", "Master Sheet", "01 · Master sheet"),
          ("02-Formula-Map", "Formula Map", "02 · Formula map"),
          ("03-Probability-Playbook", "Probability Playbook", "03 · Probability playbook"),
          ("04-Ch6-Ch7-Ch8-Decision-Guide", "Chapters 6, 7, 8 Decision Guide", "04 · Ch 6–7–8 decision guide")]
CHIPS = {1: ["<strong>All chapters</strong>", "<strong>4 families</strong>"], 2: ["<strong>Ch 4 · 5 · 6</strong>", "<strong>Question types</strong>"],
         3: ["<strong>Ch 6 · 7 · 8</strong>", "<strong>Which chapter?</strong>"]}

def page(k, body):
    slug, title, _ = SERIES[k]; n = len(SERIES)
    chips = "".join(f'<span class="chip">{x}</span>' for x in CHIPS[k]) + '<span class="chip"><strong>Final</strong> 29/12 · 45%</span>' + f'<span class="chip"><strong>File</strong> {k + 1} / {n}</span>'
    series = " · ".join(f'<strong style="color:var(--accent)">{s[2]}</strong>' if i == k else s[2] for i, s in enumerate(SERIES))
    doc = f"""{head(title)}{R_CSS}{X_CSS}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Final exam review</p>
  <div class="meta-strip">{chips}</div>
</header>
{body}
<footer>
  <p><strong>STAT 2101 final review: 4 files.</strong> Built from the doctors' lecture slides (Ch 1–8, 10) and the chapter study sets. Every number was computed by code from the stated data; normal areas match Table E (z to two decimals).</p>
  <p>{series}</p>
</footer>
</div>
"""
    i = doc.index('<div class="wrap">'); doc = doc[:i] + figs5.keep_case(doc[i:])
    p = os.path.join(HTML, slug + ".html"); open(p, "w", encoding="utf-8").write(doc)
    return dict(src=p, out=os.path.join(OUT, f"STAT2101-Final-{slug}.pdf"), title=title)

if __name__ == "__main__":
    os.makedirs(HTML, exist_ok=True)
    man = []
    for k in (1, 2, 3):
        frag = open(os.path.join(HERE, "frag", f"{k + 1:02d}.html"), encoding="utf-8").read()
        man.append(page(k, markup(frag, FIGS)))
    used = set(re.findall(r'<fig id="([a-z0-9_]+)"', "".join(open(os.path.join(HERE, "frag", f"{k + 1:02d}.html"), encoding="utf-8").read() for k in (1, 2, 3))))
    print("unused figs:", sorted(set(FIGS) - used) or "none")
    json.dump(man, open(os.path.join(HERE, "manifest.json"), "w"), indent=1)
