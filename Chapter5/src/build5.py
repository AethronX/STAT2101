"""Build the Chapter 5 study set: 7 pages -> HTML -> manifest for make-pdf.js."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/Chapter3/src")
sys.path.insert(0, HERE)
import figs5  # patches the Arabic LTR isolation before anything else is built
from ch3lib import head, markup
from calc5 import *
import qb5

OUT = "/home/user/STAT2101/Chapter5"; HTML = os.path.join(OUT, "html")
FIGS = figs5.build()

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
@media (max-width:640px){.opts{grid-template-columns:1fr}}
</style>"""
R_CSS = """<style>
span.g{text-transform:none}
pre.rout{font-family:var(--mono);font-size:.78rem;line-height:1.45;background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--ink-4);border-radius:3px;padding:7px 10px;margin:6px 0 8px;white-space:pre-wrap;break-inside:avoid;color:var(--fg)}
</style>"""

SERIES = [("00-Exam-Brief", "Chapter 5 Exam Brief", "00 · Exam brief"),
          ("01-Lesson-5-1-Probability-Distributions", "Lesson 5-1 Probability Distributions", "01 · Lesson 5-1: random variables and distributions"),
          ("02-Lesson-5-2-Mean-Variance-Expectation", "Lesson 5-2 Mean, Variance, Expectation", "02 · Lesson 5-2: μ, σ², σ and E(X)"),
          ("03-Lesson-5-3-Binomial", "Lesson 5-3 Binomial Distribution", "03 · Lesson 5-3: the binomial distribution"),
          ("04-Revision-Pack", "Chapter 5 Revision Pack", "04 · Revision pack"),
          ("05-Questions", "Chapter 5 Exam Questions", "05 · Exam-style questions"),
          ("06-Answers", "Chapter 5 Full Answers", "06 · Full worked answers")]
CHIPS = [["<strong>Lessons</strong> 5-1 · 5-2 · 5-3", "<strong>Final</strong> 45%"], ["<strong>Slides</strong> + Textbook"], ["<strong>Slides</strong> + Textbook"], ["<strong>Lab 7</strong> R"],
         ["<strong>Revision</strong>", "<strong>R</strong> Lab 7"], ["<strong>Exam-style</strong>", "<strong>No answers</strong>"], ["<strong>Every</strong> step shown"]]
PARTS = {"A": ("Part A · Concepts and quick computations (multiple choice)", "Give the letter and a one-line reason, as in a written exam.", "1"),
         "B": ("Part B · Short exam problems", "Forward, reverse and find-the-mistake problems by lesson.", "2"),
         "C": ("Part C · Long structured questions", "Final-exam style, multi-part. Marks in brackets.", "3"),
         "D": ("Part D · True / false with justification", "The justification is the mark.", "4"),
         "E": ("Part E · R for the lab quiz (Lab 7)", "Write the command, or read the output.", "1"),
         "F": ("Part F · Final-exam section simulation (32 marks · 35 minutes)", "Closed book, calculator and Table B allowed.", "A")}

def suit_rows():
    xs, ps = [19, 20, 21, 22, 23], [.2, .2, .3, .2, .1]; st = dist_stats(xs, ps)
    r = "".join(f'<tr><td class="num">{x}</td><td class="num">{p}</td><td class="num">{x * p:.1f}</td><td class="num">{x * x * p:.1f}</td></tr>' for x, p in zip(xs, ps))
    return r + f'<tr><td></td><td class="num">1.0</td><td class="num"><strong>{st["mu"]:.1f}</strong></td><td class="num"><strong>{st["ex2"]:.1f}</strong></td></tr>'
def ex17_rows():
    out = []
    for lab, (n, p) in zip("abcd", ((100, .75), (300, .3), (20, .5), (10, .8))):
        s = bstats(n, p)
        out.append(f'<tr><td>({lab})</td><td class="num">{n}</td><td class="num">{p}</td><td class="num"><strong>{s["mu"]:g}</strong></td><td class="num"><strong>{s["var"]:.2f}</strong></td><td class="num"><strong>{s["sd"]:.2f}</strong></td></tr>')
    return "".join(out)
def rout():
    a = binom(10, 3, .2); b = 1 - sum(binom(5, k, .3) for k in range(3)); c = sum(binom(15, k, .7) for k in range(10, 16)); d = 1 - binom(10, 0, .1) - binom(10, 1, .1)
    return (f"&gt; dbinom(3, size = 10, prob = 0.2)      # Ex 5-17\n[1] {a:.7f}\n&gt; 1 - pbinom(2, 5, 0.3)                  # Ex 5-18, at least 3\n[1] {b:.5f}\n"
            f"&gt; sum(dbinom(10:15, 15, 0.7))            # Ex 5-21\n[1] {c:.7f}\n&gt; 1 - pbinom(1, 10, 0.1)                 # Exercise 7a\n[1] {d:.7f}")

def page(k, body, extra_css=""):
    slug, title, _ = SERIES[k]; n = len(SERIES)
    chips = "".join(f'<span class="chip">{x}</span>' for x in CHIPS[k]) + f'<span class="chip"><strong>File</strong> {k + 1} / {n}</span>'
    series = " · ".join(f'<strong style="color:var(--accent)">{s[2]}</strong>' if i == k else s[2] for i, s in enumerate(SERIES))
    doc = f"""{head(title)}{R_CSS}{extra_css}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Chapter 5: Discrete Probability Distributions</p>
  <div class="meta-strip">{chips}</div>
</header>
{body}
<footer>
  <p><strong>Chapter 5 study set: {n} files + a one-page sheet.</strong> Built from Dr. Yasir's 2026 Chapter 5 lecture deck (including the handwritten board work). Textbook: Bluman, <em>Elementary Statistics</em>. Section 5-4 is not on the slides and is left out. Every number was computed by code from the question data; binomial values match Table B.</p>
  <p>{series}</p>
</footer>
</div>
"""
    i = doc.index('<div class="wrap">'); doc = doc[:i] + figs5.keep_case(doc[i:])
    p = os.path.join(HTML, slug + ".html"); open(p, "w", encoding="utf-8").write(doc)
    return dict(src=p, out=os.path.join(OUT, f"STAT2101-Ch5-{slug}.pdf"), title=title)

def qa(answers):
    Q = qb5.Q; out = []
    tags = lambda q: "".join(f'<span class="tag">{t}</span> ' for t in q["tags"]) + f'<span class="tag" style="--sec:var(--fg-faint)">{q["clo"]}</span>'
    if answers:
        out.append("""<section style="--sec:var(--accent);--wash:var(--accent-wash)"><div class="sec-head"><span class="sec-num">ANS</span><h2>Chapter 5 full worked answers<span class="ar">الإجابات الكاملة: افتحه بعد حل ملف الأسئلة</span></h2></div>
<p>Each answer gives the result, the working a marker looks for, and in the <span class="v">why</span> lines the trap the question was built on. Every number was computed by code from the question data; binomial values agree with Table B.</p></section>""")
    else:
        cover = {}
        for q in Q:
            for t in q["tags"]: cover[t] = cover.get(t, 0) + 1
        out.append(f"""<section style="--sec:var(--accent);--wash:var(--accent-wash)"><div class="sec-head"><span class="sec-num">Q</span><h2>Chapter 5 exam-style questions<span class="ar">أسئلة امتحانية: هل هو توزيع؟ أسئلة عكسية، اكتشاف أخطاء، تفسير، ذو الحدين، و R</span></h2></div>
<p>{len(Q)} questions built from the Chapter 5 slides. Every question carries its lesson tag and skill tag; a wrong answer points to the lesson file to reopen. Answers are in a <strong>separate file</strong>.</p>
<div class="tbl-wrap"><table><thead><tr><th>Lesson</th>{''.join(f'<th class="num">{l}</th>' for l in ('5-1', '5-2', '5-3'))}</tr></thead><tbody><tr><td>Questions touching the lesson</td>{''.join(f'<td class="num">{cover.get(l, 0)}</td>' for l in ('5-1', '5-2', '5-3'))}</tr></tbody></table></div>
<ar t="طريقة الاستخدام">الأسئلة على نمط النهائي وكويز المختبر: <b>هل الجدول توزيع؟</b> وإيجاد احتمال مجهول، <b>المتوسط والتباين</b> بطريقة الأعمدة، <b>القيمة المتوقعة</b> وأسئلة اليانصيب والتأمين، <b>ذو الحدين</b> مع ترجمة الكلمات، <b>أسئلة عكسية</b> (من μ و σ² إلى n و p)، و<b>اكتشاف خطأ طالب</b>. حلّها بالآلة الحاسبة وجدول B فقط، ثم صحّح من ملف الإجابات. الجزء F محاكاة لسؤال الفصل الخامس في النهائي.</ar></section>""")
    for p, (title, lead, tone) in PARTS.items():
        sec = "var(--accent)" if tone == "A" else f"var(--ink-{tone})"; wash = "var(--accent-wash)" if tone == "A" else f"var(--ink-{tone}-wash)"
        cards = []
        for q in [q for q in Q if q["part"] == p]:
            mk = f' <strong>[{q["marks"]} marks]</strong>' if q["marks"] else ""
            if answers:
                cards.append(f'<div class="a{" long" if q["marks"] else ""}"><div class="ahead"><span class="id">{q["id"]}</span>{tags(q)}{mk}</div>{q["a"]}</div>')
            else:
                cards.append(f'<div class="q"><span class="id">{q["id"]}</span><div class="bd">{tags(q)}{mk}{q["q"]}</div></div>')
        out.append(f'<section style="--sec:{sec};--wash:{wash}"><h3 class="grp">{title}</h3><p class="lead">{lead}</p>{"".join(cards)}</section>')
    return markup("\n".join(out), FIGS)

manifest = []
os.makedirs(HTML, exist_ok=True)
frags = []
for k in range(5):
    frag = open(os.path.join(HERE, "frag5", f"{k:02d}.html"), encoding="utf-8").read()
    frag = frag.replace("SUITROWS", suit_rows()).replace("EX17ROWS", ex17_rows()).replace("ROUT_BINOM", rout())
    frags.append(frag)
    manifest.append(page(k, markup(frag, FIGS)))
manifest.append(page(5, qa(False), QA_CSS))
manifest.append(page(6, qa(True), QA_CSS))
used = set(re.findall(r'<fig id="([a-z0-9_]+)"', "".join(frags)))
print(f"questions {len(qb5.Q)}, figures used {len(used)}/{len(FIGS)}, unused {sorted(set(FIGS) - used) or 'none'}")
json.dump(manifest, open(os.path.join(HERE, "manifest.json"), "w"), indent=1)
for m in manifest: print(os.path.basename(m["src"]), os.path.getsize(m["src"]) // 1024, "KB")
