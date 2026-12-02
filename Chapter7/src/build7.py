"""Build the Chapter 7 study set: 7 pages -> HTML -> manifest for make-pdf.js."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/Chapter3/src")
import figs7  # patches the Arabic LTR isolation before anything else is built
from ch3lib import head, markup
from calc7 import tcrit, ZB
import qb7

OUT = "/home/user/STAT2101/Chapter7"; HTML = os.path.join(OUT, "html")
FIGS = figs7.build()

QA_CSS = """<style>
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

SERIES = [("00-Exam-Brief", "Chapter 7 Exam Brief", "00 · Exam brief"),
          ("01-Lesson-7-1-Mean-Sigma-Known", "Lesson 7-1 Mean, Sigma Known", "01 · Lesson 7-1: CI for μ, σ known + sample size"),
          ("02-Lesson-7-2-Mean-Sigma-Unknown", "Lesson 7-2 Mean, Sigma Unknown", "02 · Lesson 7-2: CI for μ, σ unknown (t)"),
          ("03-Lesson-7-3-Proportions", "Lesson 7-3 Proportions", "03 · Lesson 7-3: CI and sample size for p"),
          ("04-Revision-Pack", "Chapter 7 Revision Pack", "04 · Revision pack"),
          ("05-Questions", "Chapter 7 Exam Questions", "05 · Exam-style questions"),
          ("06-Answers", "Chapter 7 Full Answers", "06 · Full worked answers")]
CHIPS = [["<strong>Week</strong> 10", "<strong>CLO</strong> 6 · 7 · 8", "<strong>Final</strong> 45%"],
         ["<strong>Week</strong> 10", "<strong>CLO</strong> 7 · 8"], ["<strong>Week</strong> 10", "<strong>CLO</strong> 7"], ["<strong>Week</strong> 10", "<strong>CLO</strong> 7"],
         ["<strong>Revision</strong>", "<strong>R</strong> Lab 8"], ["<strong>Exam-style</strong>", "<strong>No answers</strong>"], ["<strong>Every</strong> step shown"]]
PARTS = {"A": ("Part A · Concept and interpretation (multiple choice)", "Give the letter and a one-line reason, as in a written exam.", "1"),
         "B": ("Part B · Short exam problems", "Forward, reverse and find-the-mistake problems by lesson.", "2"),
         "C": ("Part C · Long structured questions", "Final-exam style, multi-part. Marks in brackets.", "3"),
         "D": ("Part D · True / false with justification", "The justification is the mark.", "4"),
         "E": ("Part E · R for the lab quiz (outline CLO7-E, CLO8-C)", "Write the command, or read the output.", "1"),
         "F": ("Part F · Final-exam section simulation (25 marks · 30 minutes)", "Closed book, calculator and tables allowed.", "A")}

def tf_rows(dfs):
    out = []
    for d in dfs:
        out.append(f'<tr><td class="num"><strong>{d}</strong></td>' + "".join(f'<td class="num">{tcrit(d, c):.3f}</td>' for c in (80, 90, 95, 98, 99)) + "</tr>")
    out.append('<tr><td class="num"><strong>(z) ∞</strong></td><td class="num">1.282</td><td class="num">1.645</td><td class="num">1.960</td><td class="num">2.326</td><td class="num">2.576</td></tr>')
    return "".join(out)
def tf_rows_lesson(dfs):
    out = []
    for d in dfs:
        hl = d == 21
        cells = "".join(f'<td class="num">{"<strong>" if hl and c == 95 else ""}{tcrit(d, c):.3f}{"</strong>" if hl and c == 95 else ""}</td>' for c in (80, 90, 95, 98, 99))
        out.append(f'<tr><td class="num"><strong>{d}</strong></td><td></td>{cells}</tr>')
    out.append('<tr><td class="num"><strong>(z) ∞</strong></td><td></td><td class="num">1.282</td><td class="num">1.645</td><td class="num">1.960</td><td class="num">2.326</td><td class="num">2.576</td></tr>')
    return "".join(out)
FULL_DF = sorted(qb7.TF_USED | {6, 21})

def page(k, body, extra_css=""):
    slug, title, _ = SERIES[k]; n = len(SERIES)
    chips = "".join(f'<span class="chip">{x}</span>' for x in CHIPS[k]) + f'<span class="chip"><strong>File</strong> {k + 1} / {n}</span>'
    series = " · ".join(f'<strong style="color:var(--accent)">{s[2]}</strong>' if i == k else s[2] for i, s in enumerate(SERIES))
    doc = f"""{head(title)}{R_CSS}{extra_css}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Chapter 7: Confidence Intervals and Sample Size</p>
  <div class="meta-strip">{chips}</div>
</header>
{body}
<footer>
  <p><strong>Chapter 7 study set: {n} files + a one-page sheet.</strong> Built from Dr. Yasir's 2026 Chapter 7 lecture deck, aligned to the SQU STAT 2101 course outline (Fall 2026). Textbook: Bluman, <em>Elementary Statistics</em>, 10th ed. Every number was computed by code from the question data; t values are computed and match Table F.</p>
  <p>{series}</p>
</footer>
</div>
"""
    i = doc.index('<div class="wrap">'); doc = doc[:i] + figs7.keep_case(doc[i:])
    p = os.path.join(HTML, slug + ".html"); open(p, "w", encoding="utf-8").write(doc)
    return dict(src=p, out=os.path.join(OUT, f"STAT2101-Ch7-{slug}.pdf"), title=title)

def qa(answers):
    Q = qb7.Q; out = []
    tags = lambda q: "".join(f'<span class="tag">{t}</span> ' for t in q["tags"]) + f'<span class="tag" style="--sec:var(--fg-faint)">{q["clo"]}</span>'
    if answers:
        out.append("""<section style="--sec:var(--accent);--wash:var(--accent-wash)"><div class="sec-head"><span class="sec-num">ANS</span><h2>Chapter 7 full worked answers<span class="ar">الإجابات الكاملة: افتحه بعد حل ملف الأسئلة</span></h2></div>
<p>Each answer gives the result, the working a marker looks for, and in the <span class="v">why</span> lines the trap the question was built on. Every number was computed by code from the question data (z values as on the slides; t values from the t distribution, equal to Table F).</p></section>""")
    else:
        cover = {}
        for q in Q:
            for t in q["tags"]: cover[t] = cover.get(t, 0) + 1
        out.append(f"""<section style="--sec:var(--accent);--wash:var(--accent-wash)"><div class="sec-head"><span class="sec-num">Q</span><h2>Chapter 7 exam-style questions<span class="ar">أسئلة امتحانية حقيقية: اختيار الطريقة، أسئلة عكسية، اكتشاف أخطاء، تفسير، ومخرجات R</span></h2></div>
<p>{len(Q)} questions built from the outline's Chapter 7 outcomes. Every question carries its lesson tag and outcome tag; a wrong answer points to the lesson file to reopen. Answers are in a <strong>separate file</strong>.</p>
<div class="tbl-wrap"><table><thead><tr><th>Lesson</th>{''.join(f'<th class="num">{l}</th>' for l in ('7-1', '7-2', '7-3'))}</tr></thead><tbody><tr><td>Questions touching the lesson</td>{''.join(f'<td class="num">{cover.get(l, 0)}</td>' for l in ('7-1', '7-2', '7-3'))}</tr></tbody></table></div>
<div><div class="tbl-wrap"><table><caption>Tables you may use (as in the exam)</caption><thead><tr><th>d.f.</th><th class="num">80%</th><th class="num">90%</th><th class="num">95%</th><th class="num">98%</th><th class="num">99%</th></tr></thead><tbody>{tf_rows(FULL_DF)}</tbody></table></div>
<div><div class="tbl-wrap"><table><thead><tr><th>Confidence</th><th class="num">80%</th><th class="num">90%</th><th class="num">95%</th><th class="num">98%</th><th class="num">99%</th></tr></thead><tbody><tr><td>z<sub>α/2</sub></td>{''.join(f'<td class="num">{ZB[c]}</td>' for c in (80, 90, 95, 98, 99))}</tr></tbody></table></div>
<ar t="طريقة الاستخدام">الأسئلة على نمط النهائي وكويز المختبر: <b>اختيار الطريقة</b> (z أو t أو نسبة) مع التبرير، <b>أسئلة عكسية</b> (من الفترة إلى x̄ و E و σ ومستوى الثقة)، <b>اكتشاف خطأ طالب</b>، <b>التفسير</b>، و<b>قراءة مخرجات R</b>. حلّها مغلق الكتاب باستخدام الجدولين هنا فقط، ثم صحّح من ملف الإجابات. الجزء F محاكاة لسؤال الفصل السابع في الامتحان النهائي.</ar></div></div></section>""")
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

def r77():
    from calc7 import mean, stdev, qt, tcdf
    import math
    d = [5460, 5900, 6090, 6310, 7160, 8440, 9930]; xb, s = mean(d), stdev(d); se = s / math.sqrt(7); tq = qt(0.995, 6)
    t = xb / se; p = 2 * (1 - tcdf(t, 6))
    return (f"fires &lt;- c(5460, 5900, 6090, 6310, 7160, 8440, 9930)\nt.test(fires, conf.level = 0.99)\n\n\tOne Sample t-test\n\ndata:  fires\n"
            f"t = {t:.5g}, df = 6, p-value = {p:.4g}\nalternative hypothesis: true mean is not equal to 0\n99 percent confidence interval:\n"
            f" {xb - tq * se:.7g} {xb + tq * se:.7g}\nsample estimates:\nmean of x \n {xb:.7g} ")

manifest = []
os.makedirs(HTML, exist_ok=True)
frags = []
for k in range(5):
    frag = open(os.path.join(HERE, "frag7", f"{k:02d}.html"), encoding="utf-8").read()
    frag = frag.replace("TFROWS_FULL", tf_rows(FULL_DF)).replace("TFROWS", tf_rows_lesson([6, 11, 14, 21])).replace("ROUT_77", r77())
    frags.append(frag)
    manifest.append(page(k, markup(frag, FIGS)))
manifest.append(page(5, qa(False), QA_CSS))
manifest.append(page(6, qa(True), QA_CSS))
used = set(re.findall(r'<fig id="([a-z0-9_]+)"', "".join(frags)))
print(f"questions {len(qb7.Q)}, figures used {len(used)}/{len(FIGS)}, unused {sorted(set(FIGS) - used) or 'none'}")
json.dump(manifest, open(os.path.join(HERE, "manifest.json"), "w"), indent=1)
for m in manifest: print(os.path.basename(m["src"]), os.path.getsize(m["src"]) // 1024, "KB")
