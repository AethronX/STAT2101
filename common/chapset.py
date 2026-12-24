"""Shared builder for chapter study sets (lessons -> questions -> answers -> one-page sheet)."""
import os, sys, json, re, math
for p in ("/home/user/STAT2101/Chapter3/src", "/home/user/STAT2101/Chapter5/src", "/home/user/STAT2101/Chapter7/src", "/home/user/STAT2101/Final-Review/src"):
    sys.path.insert(0, p)
import figs5  # bidi patch + keep_case
from ch3lib import head, markup
from calc7 import phi, tcrit, tcdf
from calc5 import binom

def zt(z): return round(phi(round(z, 2)), 4)                    # Table E lookup, z to 2 dp
def zinv(area):                                                   # nearest Table E z for a left area
    best = min((abs(phi(k / 100) - area), k / 100) for k in range(-349, 350)); return best[1]
def f4(x): return f"{x:.4f}"
def g(x, d=3): return f"{x:.{d}f}"
def mcq(opts): return '<ul class="opts">' + "".join(f"<li>({k}) {v}</li>" for k, v in zip("abcd", opts)) + "</ul>"

QA_CSS = """<style>
h3.grp,p.lead{break-after:avoid;page-break-after:avoid}
.q{background:var(--surface);border:1px solid var(--rule);border-radius:4px;padding:10px 13px;margin:0 0 9px;display:flex;gap:11px;align-items:flex-start;break-inside:avoid}
.q .id,.a .id{font-family:var(--mono);font-size:.74rem;font-weight:600;color:#fff;background:var(--sec,var(--fg));padding:3px 7px;border-radius:3px;flex:none;min-width:2.6em;text-align:center}
.q .bd{min-width:0;flex:1}.q .bd p{margin:6px 0 0}
.tag{font-family:var(--mono);font-size:.64rem;letter-spacing:.06em;text-transform:uppercase;color:var(--sec,var(--fg));border:1px solid currentColor;border-radius:20px;padding:0 7px;display:inline-block;font-weight:600}
.opts{list-style:none;margin:6px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:3px 16px}.opts li{margin:0;font-size:.9rem}
.subs{margin:6px 0 0;padding-left:1.3em}.subs li{margin-bottom:3px}
.a{background:var(--surface);border:1px solid var(--rule);border-left:4px solid var(--sec,var(--fg));border-radius:4px;padding:10px 13px;margin:0 0 9px}
.a:not(.long){break-inside:avoid}
.a .ahead{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:6px}
.a p{margin:0 0 6px}.a p:last-child{margin-bottom:0}
.why{font-size:.88rem;color:var(--fg-soft);border-top:1px dashed var(--rule);padding-top:6px;margin-top:6px}
.lead{color:var(--fg-soft);font-size:.92rem;margin:0 0 10px}
.mk{font-family:var(--mono);font-size:.78rem;color:var(--fg-soft)}
.ans-line{border-bottom:1px dotted var(--rule);height:1.6em}
</style>"""
R_CSS = """<style>
span.g{text-transform:none}
pre.rout{font-family:var(--mono);font-size:.78rem;line-height:1.45;background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--ink-4);border-radius:3px;padding:7px 10px;margin:6px 0 8px;white-space:pre-wrap;break-inside:avoid;color:var(--fg)}
.steps{counter-reset:s;list-style:none;padding:0;margin:6px 0}.steps li{counter-increment:s;padding-left:2em;position:relative;margin-bottom:4px}
.steps li:before{content:counter(s);position:absolute;left:0;top:0;font-family:var(--mono);font-size:.74rem;font-weight:700;color:#fff;background:var(--sec,var(--accent));border-radius:50%;width:1.45em;height:1.45em;display:flex;align-items:center;justify-content:center}
</style>"""

def build(c):
    """c keys: num, name, out, series[(slug,title,label)], chips[list], frags[html str], figs, Q, parts{P:(title,lead,tone)},
    lessons[list of tags], q_intro (html), footer (html), prefix (file prefix)"""
    HTML = os.path.join(c["out"], "html"); os.makedirs(HTML, exist_ok=True)
    S = c["series"]; n = len(S)
    def page(k, body, extra=""):
        slug, title, _ = S[k]
        chips = "".join(f'<span class="chip">{x}</span>' for x in c["chips"][k]) + f'<span class="chip"><strong>File</strong> {k + 1} / {n}</span>'
        series = " · ".join(f'<strong style="color:var(--accent)">{s[2]}</strong>' if i == k else s[2] for i, s in enumerate(S))
        doc = f"""{head(title)}{R_CSS}{extra}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Chapter {c['num']}: {c['name']}</p>
  <div class="meta-strip">{chips}</div>
</header>
{body}
<footer>
  <p>{c['footer']}</p>
  <p>{series}</p>
</footer>
</div>
"""
        i = doc.index('<div class="wrap">'); doc = doc[:i] + figs5.keep_case(doc[i:])
        p = os.path.join(HTML, slug + ".html"); open(p, "w", encoding="utf-8").write(doc)
        return dict(src=p, out=os.path.join(c["out"], f"{c['prefix']}-{slug}.pdf"), title=title)

    def qa(answers):
        Q = c["Q"]; out = []
        tags = lambda q: "".join(f'<span class="tag">{t}</span> ' for t in q["tags"]) + f'<span class="tag" style="--sec:var(--fg-faint)">{q["clo"]}</span>'
        if answers:
            out.append(f"""<section style="--sec:var(--accent);--wash:var(--accent-wash)"><div class="sec-head"><span class="sec-num">ANS</span><h2>Chapter {c['num']} full worked answers<span class="ar">الإجابات الكاملة: افتحه بعد حل ملف الأسئلة فقط</span></h2></div>
<p>Each answer gives the result, the working a marker looks for, and in the <span class="v">why</span> lines the trap the question was built on. Every number was computed by code from the question data; table values agree with Tables E and F.</p></section>""")
        else:
            cover = {}
            for q in Q:
                for t in q["tags"]: cover[t] = cover.get(t, 0) + 1
            L = c["lessons"]
            out.append(f"""<section style="--sec:var(--accent);--wash:var(--accent-wash)"><div class="sec-head"><span class="sec-num">Q</span><h2>Chapter {c['num']} exam-style questions<span class="ar">أسئلة على نمط النهائي: غير مباشرة، عكسية، واكتشاف أخطاء</span></h2></div>
<p>{len(Q)} questions built from the Chapter {c['num']} slides. Each carries its lesson tag and skill tag; a wrong answer points to the lesson to reopen. Answers are in a <strong>separate file</strong>.</p>
<div class="tbl-wrap"><table><thead><tr><th>Lesson</th>{''.join(f'<th class="num">{l}</th>' for l in L)}</tr></thead><tbody><tr><td>Questions touching the lesson</td>{''.join(f'<td class="num">{cover.get(l, 0)}</td>' for l in L)}</tr></tbody></table></div>
{c['q_intro']}</section>""")
        for p, (title, lead, tone) in c["parts"].items():
            sec = "var(--accent)" if tone == "A" else f"var(--ink-{tone})"; wash = "var(--accent-wash)" if tone == "A" else f"var(--ink-{tone}-wash)"
            cards = []
            for q in [q for q in Q if q["part"] == p]:
                mk = f' <strong>[{q["marks"]} marks]</strong>' if q["marks"] else ""
                if answers: cards.append(f'<div class="a{" long" if q["marks"] else ""}"><div class="ahead"><span class="id">{q["id"]}</span>{tags(q)}{mk}</div>{q["a"]}</div>')
                else: cards.append(f'<div class="q"><span class="id">{q["id"]}</span><div class="bd">{tags(q)}{mk}{q["q"]}</div></div>')
            out.append(f'<section style="--sec:{sec};--wash:{wash}"><h3 class="grp">{title}</h3><p class="lead">{lead}</p>{"".join(cards)}</section>')
        return markup("\n".join(out), c["figs"])

    man = []; nf = len(c["frags"])
    for k, frag in enumerate(c["frags"]): man.append(page(k, markup(frag, c["figs"])))
    man.append(page(nf, qa(False), QA_CSS)); man.append(page(nf + 1, qa(True), QA_CSS))
    used = set(re.findall(r'<fig id="([a-z0-9_]+)"', "".join(c["frags"])))
    print(f"questions {len(c['Q'])}, figures used {len(used)}, missing {sorted(used - set(c['figs'])) or 'none'}")
    mp = os.path.join(c["out"], "src", "manifest.json"); json.dump(man, open(mp, "w"), indent=1)
    return mp

SHEET_CSS = open("/home/user/STAT2101/Chapter4/Sections-4-3-4-5/src/sheet43.py", encoding="utf-8").read().split('CSS = """')[1].split('"""')[0].replace("</style>", """
.c1{--sec:var(--ink-1);--wash:var(--ink-1-wash)} .c2{--sec:var(--ink-2);--wash:var(--ink-2-wash)} .c3{--sec:var(--ink-3);--wash:var(--ink-3-wash)} .c4{--sec:var(--ink-4);--wash:var(--ink-4-wash)}
span.g{text-transform:none} .box h2 .lc{text-transform:none} pre.r{font-family:var(--mono);font-size:8.3px;line-height:1.33;margin:2px 0;white-space:pre-wrap;background:var(--wash);padding:2px 4px;border-radius:2px}
</style>""")

def sheet(out_html, out_pdf, title, body, json_path):
    Z = os.environ.get("Z", "1.0")
    doc = head(title) + SHEET_CSS.replace("zoom:ZOOM", "zoom:" + Z) + figs5.keep_case(markup(body, {}))
    os.makedirs(os.path.dirname(out_html), exist_ok=True); open(out_html, "w", encoding="utf-8").write(doc)
    json.dump([dict(src=out_html, out=out_pdf, title=title)], open(json_path, "w"))
