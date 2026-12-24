"""Shared helpers and renderer for the two mock finals."""
import sys, os, json, math
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import zt, zinv, tcrit, tcdf, binom, head, f4
from statistics import mean, median, stdev
from math import comb as C, perm as P, factorial as F

def fm(x, d=4):
    s = f"{x:.{d}f}".rstrip("0").rstrip("."); return (s if s != "-0" else "0").replace("-", "−")
def quart(x):
    x = sorted(x); n = len(x); h = n // 2
    lo, hi = x[:h], (x[h + 1:] if n % 2 else x[h:])
    return median(lo), median(x), median(hi)
def tb(h, rows):
    return '<table class="xt"><thead><tr>' + "".join(f"<th>{c}</th>" for c in h) + "</tr></thead><tbody>" + \
        "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>"
def reg(x, y):
    n = len(x); sx, sy = sum(x), sum(y); sxy = sum(a * b for a, b in zip(x, y)); sxx = sum(a * a for a in x); syy = sum(b * b for b in y)
    S, Dx, Dy = n * sxy - sx * sy, n * sxx - sx ** 2, n * syy - sy ** 2
    r = S / math.sqrt(Dx * Dy); b = S / Dx; a = (sy * sxx - sx * sxy) / Dx
    return dict(n=n, sx=sx, sy=sy, sxy=sxy, sxx=sxx, syy=syy, S=S, Dx=Dx, Dy=Dy, r=r, a=a, b=b, t=r * math.sqrt((n - 2) / (1 - r * r)))

class Exam:
    def __init__(s, code, title):
        s.code, s.title, s.mcq, s.qs = code, title, [], []
    def M(s, ch, q, opts, key, why):
        s.mcq.append(dict(ch=ch, q=q, opts=opts, key=key, why=why))
    def Q(s, ch, title, stem, parts):
        """parts: (label, pts, text, final, [steps], arabic, trap)"""
        s.qs.append(dict(ch=ch, title=title, stem=stem, parts=parts, pts=sum(p[1] for p in parts)))

CSS = """<style>
body{font-size:12.2px;line-height:1.5}.paper{max-width:none}
.uni{text-align:center;border-bottom:2px solid var(--fg);padding-bottom:6px;margin-bottom:12px}
.uni .l1{font-family:var(--display);font-size:17px;font-weight:700}.uni .l2{font-size:12.5px}.uni .l3{font-size:11.5px;color:var(--fg-soft)}
.mock{font-family:var(--mono);font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--accent);text-align:center;margin:0 0 10px}
.cover{display:flex;justify-content:space-between;gap:20px;align-items:flex-start;margin:24px 0}
.who p{margin:16px 0}.who span{display:inline-block;border-bottom:1px dotted var(--fg-soft);min-width:220px}
.score{border-collapse:collapse;min-width:220px}.score td,.score th{border:1px solid var(--fg);padding:4px 12px;font-size:12px;text-align:left}
.score thead th{background:var(--surface-2)!important;color:var(--fg)!important;text-transform:none;letter-spacing:0}
.rules{font-size:11.5px;color:var(--fg-soft);border:1px solid var(--rule);border-radius:4px;padding:8px 12px;margin-top:18px}.rules li{margin:2px 0}
.ar-box{font-family:var(--arabic);direction:rtl;text-align:right;border:1px solid var(--rule);border-radius:4px;padding:8px 12px;margin-top:10px;background:var(--surface)}
h2.sect{font-family:var(--display);font-size:15px;border-bottom:1px solid var(--rule);padding-bottom:3px;margin:4px 0 8px}
.mc{display:grid;grid-template-columns:2.2em 1fr;gap:2px 6px;margin:0 0 8px;break-inside:avoid}
.mc .n{font-weight:700}.opts{list-style:none;margin:3px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1px 16px}.opts li{margin:0}
.qh{font-weight:700;margin:0 0 4px;break-after:avoid}.qh .tag{font-family:var(--mono);font-size:9px;color:var(--fg-faint);font-weight:500;margin-left:8px}
.xt{border-collapse:collapse;margin:6px auto 8px;font-size:11.5px}.xt th,.xt td{border:1px solid var(--fg);padding:3px 11px;text-align:center}
.xt thead th{background:var(--surface-2);color:var(--fg);font-weight:600;text-transform:none;letter-spacing:0;font-size:11.5px}
.part{margin:5px 0 0;break-inside:avoid}.space{height:var(--h,92px);border-bottom:1px dotted var(--rule);margin:2px 0 6px}
.pb{break-before:page}.pts{font-family:var(--mono);font-size:9.5px;color:var(--fg-faint)}
.key{border-collapse:collapse;width:100%;font-size:11px}.key td,.key th{border:1px solid var(--rule);padding:3px 7px;vertical-align:top}
.key thead th{background:var(--surface-2);color:var(--fg);text-transform:none;letter-spacing:0}.key td.k{font-family:var(--mono);font-weight:700;text-align:center}
.sol{border:1px solid var(--rule);border-left:4px solid var(--sec,var(--ink-2));border-radius:4px;padding:7px 10px;margin:6px 0;break-inside:avoid;background:var(--surface)}
.sol .shead{display:flex;justify-content:space-between;gap:8px;align-items:baseline}
.sol .fin{font-family:var(--mono);font-weight:700;background:var(--ink-2-wash);padding:1px 6px;border-radius:3px;text-align:right}
.sol ol{margin:4px 0 2px;padding-left:1.3em}.sol li{margin:1px 0}
.sol .ar{font-family:var(--arabic);direction:rtl;text-align:right;color:var(--fg-soft);font-size:11.5px;margin-top:3px}
.sol .trap{font-size:10.8px;color:var(--accent);margin-top:2px}
.sec{border:1px solid var(--rule);border-radius:4px;padding:8px 12px;margin:0 0 10px;background:var(--surface)}.sec h3{margin:0 0 6px;font-size:13px}
.grade td,.grade th{border:1px solid var(--rule);padding:3px 8px;font-size:11px}.grade{border-collapse:collapse;width:100%}
.grade thead th{background:var(--surface-2);color:var(--fg);text-transform:none;letter-spacing:0}
</style>"""

def hdr(e, sub=""):
    return f"""<div class="uni"><div class="l1">Sultan Qaboos University · College of Science</div>
<div class="l2">Department of Mathematics · STAT 2101 – Introduction to Statistics</div>
<div class="l3">{e.title}{sub} · Time: 3 hours · Chapters 1–8 and 10</div></div>
<p class="mock">Practice mock final built from Dr. Yasir's slides · not an official exam</p>"""

def space(p): return f'<div class="space" style="--h:{56 + 30 * p}px"></div>'
TONE = {"1": "1", "2": "1", "3": "1", "4": "2", "5": "2", "6": "3", "7": "3", "8": "4", "10": "4"}

def questions(e):
    mtot = 2 * len(e.mcq); qt_ = sum(q["pts"] for q in e.qs)
    rows = f"<tr><td>Section A (MCQ)</td><td>{mtot}</td><td style='min-width:60px'></td></tr>" + "".join(
        f"<tr><td>Q{i}</td><td>{q['pts']}</td><td></td></tr>" for i, q in enumerate(e.qs, 1))
    h = [hdr(e), f"""<div class="cover"><div class="who"><p>Student's Name: <span></span></p><p>ID Number: <span></span></p><p>Section: <span style="min-width:80px"></span></p></div>
<table class="score"><thead><tr><th>Part</th><th>Marks</th><th>Score</th></tr></thead><tbody>{rows}<tr><td><b>Total</b></td><td><b>{mtot + qt_}</b></td><td></td></tr></tbody></table></div>
<div class="rules"><b>Instructions.</b><ul><li>Section A: {len(e.mcq)} multiple-choice questions, 2 marks each. Circle one letter; no working needed.</li>
<li>Section B: {len(e.qs)} structured questions. Show <b>all</b> your work: method marks are given for the formula, the substitution and the conclusion.</li>
<li>Give probabilities to 4 decimals. Use Table E (z to 2 decimals) and Table F. For hypothesis tests write all five steps.</li>
<li>Suggested timing: Section A 35 minutes · Section B 2 hours 15 minutes · checking 10 minutes.</li></ul></div>
<div class="ar-box">حل هذا الاختبار في 3 ساعات متصلة بدون كتب، وبالآلة الحاسبة والجدولين فقط. ثم صحّح من ملف الإجابات وسجّل درجتك والأخطاء في جدول التحليل في آخر ملف الإجابات.</div>"""]
    h.append('<div class="pb"></div><h2 class="sect">Section A · Multiple choice (' + str(mtot) + ' marks)</h2>')
    for i, m in enumerate(e.mcq, 1):
        h.append(f'<div class="mc"><span class="n">{i}.</span><div>{m["q"]}<ul class="opts">' + "".join(f"<li>({k}) {v}</li>" for k, v in zip("abcd", m["opts"])) + "</ul></div></div>")
    h.append('<div class="pb"></div><h2 class="sect">Section B · Structured questions (' + str(qt_) + ' marks)</h2>')
    for i, q in enumerate(e.qs, 1):
        h.append(f'<div class="qblock"><p class="qh">Q{i}. [{q["pts"]} marks] <span class="tag">Chapter {q["ch"]} · {q["title"]}</span></p>{q["stem"]}')
        for lab, pts, txt, *_ in q["parts"]:
            h.append(f'<div class="part"><p>({lab}) {txt} <span class="pts">[{pts}]</span></p>{space(pts)}</div>')
        h.append("</div>")
    return "\n".join(h)

def answers(e):
    h = [hdr(e, " · ANSWERS AND MARK SCHEME")]
    h.append('<h2 class="sect">Section A · Key</h2><table class="key"><thead><tr><th>#</th><th>Ch</th><th>Key</th><th>Why</th></tr></thead><tbody>' +
             "".join(f'<tr><td>{i}</td><td>{m["ch"]}</td><td class="k">{m["key"]}</td><td>{m["why"]}</td></tr>' for i, m in enumerate(e.mcq, 1)) + "</tbody></table>")
    h.append('<h2 class="sect" style="margin-top:12px">Section B · Worked answers and marks</h2>')
    for i, q in enumerate(e.qs, 1):
        h.append(f'<p class="qh" style="margin-top:10px">Q{i}. [{q["pts"]} marks] <span class="tag">Chapter {q["ch"]} · {q["title"]}</span></p>')
        for lab, pts, txt, fin, work, ar, trap in q["parts"]:
            steps = "".join(f"<li>{w}</li>" for w in work)
            h.append(f'<div class="sol" style="--sec:var(--ink-{TONE[q["ch"].split("·")[0].strip().split(",")[0]]})"><div class="shead"><span><b>({lab})</b> <span class="pts">[{pts} mark{"s" if pts > 1 else ""}]</span></span><span class="fin">{fin}</span></div>'
                     f'<ol>{steps}</ol>' + (f'<div class="ar">{ar}</div>' if ar else "") + (f'<div class="trap">Common mistake: {trap}</div>' if trap else "") + "</div>")
    tot = 2 * len(e.mcq) + sum(q["pts"] for q in e.qs)
    rows = "".join(f"<tr><td>Q{i}</td><td>{q['ch']}</td><td>{q['pts']}</td><td></td><td></td></tr>" for i, q in enumerate(e.qs, 1))
    h.append(f"""<div class="sec" style="margin-top:12px;break-inside:avoid"><h3>After marking: error analysis</h3>
<table class="grade"><thead><tr><th>Part</th><th>Chapter</th><th>Marks</th><th>Your score</th><th>Mistake type (concept / formula / arithmetic / table / time)</th></tr></thead><tbody>
<tr><td>Section A</td><td>all</td><td>{2 * len(e.mcq)}</td><td></td><td></td></tr>{rows}<tr><td><b>Total</b></td><td></td><td><b>{tot}</b></td><td></td><td></td></tr></tbody></table>
<p style="margin:6px 0 0">Target for A+: <b>≥ 90%</b>. Any question under 70% → reread that chapter's one-page sheet and redo the question tomorrow without looking.</p>
<div class="ar-box">بعد التصحيح: لكل خطأ حدّد نوعه. خطأ مفهوم ← ارجع للدرس. خطأ قانون ← ورقة الصفحة الواحدة. خطأ حسابي أو جدول ← أبطئ وتحقق من التقريب. خطأ وقت ← التزم بالتوقيت المقترح.</div></div>""")
    return "\n".join(h)

def render(e, out_dir, prefix):
    os.makedirs(out_dir + "/html", exist_ok=True); man = []
    for slug, body in (("Questions", questions(e)), ("Answers", answers(e))):
        src = f"{out_dir}/html/{prefix}-{slug}.html"
        open(src, "w", encoding="utf-8").write(head(f"{e.title} {slug}") + CSS + f'<div class="wrap"><div class="paper">{body}</div></div>')
        man.append(dict(src=src, out=f"{out_dir}/STAT2101-Final-{prefix}-{slug}.pdf", title=f"{e.title} {slug}"))
    return man
