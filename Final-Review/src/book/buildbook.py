"""Build the student's 7 study files (+ 00 plan) and the Final Book, with designed covers and chapter dividers.
  A-Plus-Plan/00-Plan-Read-First.pdf, 01-Ch10 ... 07-Answers
  Final-Review/STAT2101-FINAL-BOOK.pdf  (book cover + plan + the 7 files in order)
Order, times and plan: plan.py.  Design: design.py.  Run: python3 tips.py && python3 buildbook.py"""
import os, sys, json, io, subprocess
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, "/home/user/STAT2101/Chapter3/src", "/home/user/STAT2101/Chapter5/src"): sys.path.insert(0, p)
import plan, figs5, design
from ch3lib import head, markup
R = plan.R; HTML = R + "Final-Review/html"; GEN = HERE + "/gen"
BOOK_PDF = R + "Final-Review/STAT2101-FINAL-BOOK.pdf"
PLAN_DIR = R + "A-Plus-Plan"
NFILES = len(plan.FILES)
NP = {}
def npages(p):
    if p not in NP: NP[p] = len(PdfReader(p).pages)
    return NP[p]
def hm(m):
    h, m = divmod(m, 60)
    return f"{h} h {m:02d} min" if h else f"{m} min"
def pr(a, b): return f"{a}" if a == b else f"{a}–{b}"
def fname(n, slug): return f"{n:02d}-{slug}.pdf"
def dtxt(days): return " + ".join(plan.DAYS[d] for d in days) or "—"
CHAPTER_KEYS = set(plan.MMPAGE)
DIVIDER_KEYS = CHAPTER_KEYS | {"G", "PB"}

# ---------- layout ----------
def layout(offset):
    """offset=None: each file from p. 1; else book pages after `offset` front pages."""
    files = []; p = (offset or 0) + 1
    for n, (slug, title, short, keys) in enumerate(plan.FILES, 1):
        if offset is None: p = 1
        F = dict(n=n, slug=slug, title=title, short=short, cover=p, parts=[]); p += 1
        multi = len(keys) > 1
        for key in keys:
            _, _, ptitle, pshort, mode, its = plan.PARTS[key]
            P = dict(key=key, title=ptitle, short=pshort, mode=mode, divider=None, items=[])
            if multi and key in DIVIDER_KEYS: P["divider"] = p; p += 1
            if key in CHAPTER_KEYS:
                P["items"].append(dict(g="", label="MM", path=plan.MM, page=plan.MMPAGE[key], first=p, last=p, mins=2, day=its[0][4])); p += 1
            for g, label, path, mins, day in its:
                k = npages(path); P["items"].append(dict(g=g, label=label, path=path, page=None, first=p, last=p + k - 1, mins=mins, day=day)); p += k
            P["first"] = P["divider"] or P["items"][0]["first"]; P["last"] = P["items"][-1]["last"]
            P["mins"] = sum(i["mins"] for i in P["items"]); P["days"] = sorted({i["day"] for i in P["items"] if i["day"]})
            F["parts"].append(P)
        F["first"], F["last"] = F["cover"], F["parts"][-1]["last"]
        F["mins"] = sum(P["mins"] for P in F["parts"]); F["days"] = sorted({d for P in F["parts"] for d in P["days"]})
        files.append(F)
    return files

def find(files, key, label):
    for F in files:
        for P in F["parts"]:
            if P["key"] == key:
                for i in P["items"]:
                    if i["label"] == label: return F, P, i
    raise KeyError((key, label))

def clock(day):
    h, m = plan.START[day]; t = h * 60 + m; rows = []; lunch = t >= 13 * 60
    for block, mins, refs in plan.PLAN[day]:
        if not lunch and t >= 13 * 60:
            rows.append((t, "Lunch + rest (no screens)", 60, None)); t += 60; lunch = True
        rows.append((t, block, mins, refs)); t += mins
        t += 30 if mins >= 180 else 10; t = -(-t // 5) * 5
    return rows, t
def ck(t): return f"{(t // 60) % 24}:{t % 60:02d}"

# ---------- generated design pages ----------
STEP_AR = {"MM": "شاهد الفصل كاملًا أولًا", "L": "حل الأمثلة بيدك قبل قراءة الحل", "S": "قل كل قانون بصوت مسموع ومتى تستخدمه", "Q": "صحّح فورًا واكتب سبب كل خطأ"}
TIP = {
 "1": "فرّق بين المعاينة الطبقية (عينة من <b>كل</b> مجموعة) والعنقودية (مجموعات <b>كاملة</b>)، وبين مستوى الفترة (لا صفر حقيقي) ومستوى النسبة.",
 "2": "طول الفئة يُقرّب دائمًا <b>للأعلى</b>، والمنحنى التراكمي (Ogive) يُرسم عند <b>الحدود العليا</b> للفئات.",
 "3": "تباين العينة يُقسم على <b>n − 1</b>. رتّب البيانات قبل حساب الوسيط والربيعات.",
 "4": "«على الأقل واحد» = <b>1 − P(لا شيء)</b>. إذا كان الترتيب مهمًا فهو تبديل، وإلا فهو توافيق.",
 "5": "تأكد أن مجموع الاحتمالات = 1. ذو الحدين: <b>μ = np</b> و <b>σ² = npq</b>.",
 "6": "جدول E يعطي المساحة على <b>اليسار</b>. لمتوسط عينة استخدم <b>σ/√n</b>.",
 "7": "σ معلومة ← <b>z</b>، و σ مجهولة ← <b>t</b> بدرجات حرية n − 1. حجم العينة يُقرّب للأعلى دائمًا.",
 "8": "H₀ فيها <b>المساواة</b> دائمًا، واتجاه H₁ يحدد الذيل. اختم بجملة عن <b>الادعاء</b>.",
 "10": "لا تتنبأ بخط الانحدار إلا إذا كان <b>r دالًا</b> وكانت x داخل مدى البيانات.",
 "G": "قبل أي حساب اسأل: قيمة واحدة أم <b>متوسط عينة</b>؟ تقدير أم <b>اختبار</b>؟ σ معلومة أم لا؟",
 "PB": "حوّل كلمات السؤال إلى رموز أولًا (أو، و، بشرط، على الأقل)، ثم اختر القاعدة من <b>شجرة القرار</b>.",
}

def rng(P, g):
    its = [i for i in P["items"] if i["g"] == g]
    return (its[0]["first"], its[-1]["last"], sum(i["mins"] for i in its), len(its)) if its else None

def divider_html(F, P):
    steps = []
    if P["key"] in CHAPTER_KEYS:
        mm = P["items"][0]; steps.append(("Mind map", f"p. {mm['first']} · 2 min", STEP_AR["MM"]))
        for g, name in (("L", "Full lessons"), ("S", "Summary of rules"), ("Q", "Practice questions + answers")):
            r = rng(P, g)
            if r: steps.append((name, f"pp. {pr(r[0], r[1])} · {hm(r[2])}" + (f" · {r[3]} lessons" if g == "L" else ""), STEP_AR[g]))
    else:
        i = P["items"][0]; steps.append(("Read and solve", f"pp. {pr(i['first'], i['last'])} · {hm(i['mins'])}", "اقرأ وحل النماذج بيدك"))
    return design.divider(F["n"], P["key"], P["title"], P["mode"], steps, hm(P["mins"]), dtxt(P["days"]), TIP[P["key"]])

def cover_rows(F):
    rows = []
    chapter_file = any(P["key"] in DIVIDER_KEYS for P in F["parts"])
    if chapter_file or len(F["parts"]) > 1:
        for P in F["parts"]:
            badge = P["key"] if P["key"].isdigit() else {"G": "⇄", "PB": "P", "MMF": "M", "MS": "S", "FM": "F", "TIPS": "A+"}.get(P["key"], "•")
            sub = design.BLURB.get(P["key"], (P["items"][0]["label"], ""))[0]
            ticks = ["Map", "Lessons", "Rules", "Questions"] if P["key"] in CHAPTER_KEYS else []
            rows.append(dict(badge=badge, title=P["title"], sub=sub, ticks=ticks, right=f"pp. {pr(P['first'], P['last'])}<br>{hm(P['mins'])}<br>{dtxt(P['days'])}"))
        if len(F["parts"]) == 1 and F["parts"][0]["key"] in CHAPTER_KEYS:   # single chapter: show its four steps
            P = F["parts"][0]; rows = []
            for g, name in (("MM", "Mind map"), ("L", "Full lessons"), ("S", "Summary of rules"), ("Q", "Practice questions + answers")):
                if g == "MM": r = (P["items"][0]["first"], P["items"][0]["first"], 2, 1)
                else: r = rng(P, g)
                lab = ", ".join(i["label"] for i in P["items"] if i["g"] == g) if g == "L" else STEP_AR[g]
                rows.append(dict(badge=str(len(rows) + 1), title=name, sub=lab, ticks=[], right=f"pp. {pr(r[0], r[1])}<br>{hm(r[2])}"))
    else:
        for k, i in enumerate(F["parts"][0]["items"], 1):
            rows.append(dict(badge=str(k), title=i["label"], sub="", ticks=[], right=f"pp. {pr(i['first'], i['last'])}" + (f"<br>{hm(i['mins'])}" if i["mins"] else "")))
    return rows

def render_pages(jobs):
    """jobs: list of (html_pages_list, out_pdf)."""
    os.makedirs(GEN, exist_ok=True); man = []
    for k, (pages, out) in enumerate(jobs):
        src = f"{GEN}/p{k}.html"; open(src, "w", encoding="utf-8").write(design.page_doc(pages)); man.append(dict(src=src, out=out))
    json.dump(man, open(GEN + "/jobs.json", "w"))
    subprocess.run(["node", R + "common/pages.js", GEN + "/jobs.json"], check=True, capture_output=True)

def gen_design(files, tag, book_total=None):
    """Render cover/divider pages for this layout; returns {('cover', n) | ('div', key): pdf path}."""
    jobs, out = [], {}
    for F in files:
        path = f"{GEN}/{tag}-cover-{F['n']}.pdf"
        jobs.append(([design.cover(F["n"], F["title"], F["short"], NFILES, cover_rows(F), F["last"] - F["first"] + 1, hm(F["mins"]), dtxt(F["days"]))], path))
        out[("cover", F["n"])] = path
        for P in F["parts"]:
            if P["divider"]:
                path = f"{GEN}/{tag}-div-{P['key']}.pdf"; jobs.append(([divider_html(F, P)], path)); out[("div", P["key"])] = path
    if book_total:
        rows = [dict(badge=f"{F['n']:02d}", title=F["title"], sub="", ticks=[], right=f"pp. {pr(F['first'], F['last'])}<br>{hm(F['mins'])}") for F in files]
        path = f"{GEN}/{tag}-bookcover.pdf"
        jobs.append(([design.cover(0, "STAT 2101 · The Final Book", "Final Book", NFILES, rows, book_total, hm(sum(F['mins'] for F in files)), "Fri 25 → Mon 28")], path))
        out[("book", 0)] = path
    render_pages(jobs)
    for p in out.values(): assert npages_fresh(p) == 1, p
    return out
def npages_fresh(p): return len(PdfReader(p).pages)

# ---------- plan pages ----------
def front_html(files, book, total):
    def where(refs):
        if not refs: return "—"
        by = {}
        for k, lab in refs:
            F, P, i = find(files, k, lab); by.setdefault(F["n"], []).append((i["first"], i["last"]))
        out = []
        for n, rs in by.items():
            rs.sort(); m = []
            for a, b in rs:
                if m and a <= m[-1][1] + 1: m[-1][1] = max(m[-1][1], b)
                else: m.append([a, b])
            pages = ", ".join(pr(a, b) for a, b in m)
            out.append(f"p. {pages}" if book else f"<b>File {n:02d}</b> p. {pages}")
        return "; ".join(out)
    study = sum(m for d in plan.PLAN.values() for b, m, _ in d if not b.startswith("If time"))
    order = " → ".join(f"<b>{F['n']:02d}</b> {F['short']}" for F in files)
    goals = {1: "Tonight: Chapter 10 lessons, while the mind is fresh. Then sleep.",
             2: "Finish Ch 10, then File 02: Ch 6 and Ch 7, and start Ch 8.",
             3: "Finish Ch 8 and the 6 · 7 · 8 guide, then File 03: Ch 4, Ch 5 and the Probability Playbook.",
             4: "File 04 (Ch 1 · 2 · 3), File 05 (review + A+ tips), then Mock A from File 06 marked with File 07. Sleep by 22:30."}
    ar = {1: "الليلة: الخريطة الذهنية للفصل 10 ثم الدرسان 10-1 و 10-2، ثم نم مباشرة، فالنوم جزء من الخطة.",
          2: "أنهِ الفصل 10، ثم الملف 02: الفصل 6 بعمق لأنه جديد، ثم الفصل 7، ثم أول درس في الفصل 8.",
          3: "أكمل الفصل 8 ثم ملف الربط 6-7-8، لأن اختيار الأداة الصحيحة هو أصعب نقطة في النهائي. بعده الملف 03: الفصل 4 ثم 5 ثم ملف الاحتمالات.",
          4: "الملف 04 بسرعة (الفصول 1 و 2 و 3)، ثم ملف المراجعة مع نصائح الـ A+، ثم اختبار A بظروف النهائي وتصحيحه من ملف الإجابات. قسم الاختيار من متعدد في اختبار B فقط إذا بقي وقت. نم قبل 10:30."}
    days = ""
    for d in (1, 2, 3, 4):
        rows, end = clock(d); mins = sum(m for _, b, m, r in rows if r is not None and not b.startswith("If time"))
        tr = "".join(f'<tr{" class=opt" if b.startswith("If time") else ""}><td class="ck">{ck(t)}</td><td>{b}</td><td class="num">{hm(m)}</td><td class="wh">{where(r) if r is not None else "—"}</td></tr>' for t, b, m, r in rows)
        days += f"""<h3>Day {d} · {plan.DAYS[d]} · {hm(mins)} of study</h3>
<p><strong>Goal:</strong> {goals[d]}</p>
<div class="tbl-wrap"><table class="plan"><thead><tr><th>Start</th><th>Block</th><th>Time</th><th>{"Book pages" if book else "File and pages"}</th></tr></thead><tbody>{tr}</tbody></table></div>
<ar t="اليوم {d}">{ar[d]}</ar>"""
    toc = ""
    for F in files:
        head_pages = pr(F["first"], F["last"]) if book else f"{F['last']} pages"
        fn = "" if book else f'<br><span class="fn">{fname(F["n"], F["slug"])}</span>'
        toc += f'<tr class="fl"><td class="sn">{F["n"]:02d}</td><td><strong>{F["title"]}</strong>{fn}</td><td class="num"><strong>{head_pages}</strong></td><td class="num"><strong>{hm(F["mins"])}</strong></td><td>{dtxt(F["days"])}</td></tr>'
        for P in F["parts"]:
            if len(F["parts"]) > 1:
                toc += f'<tr class="ch"><td></td><td><strong>{P["title"]}</strong> <span class="mode">{P["mode"]}</span></td><td class="num">{pr(P["first"], P["last"])}</td><td class="num">{hm(P["mins"])}</td><td>{dtxt(P["days"])}</td></tr>'
            g0 = None
            for i in P["items"]:
                if i["g"] and i["g"] != g0:
                    g0 = i["g"]; toc += f'<tr class="grp"><td></td><td colspan="4">{plan.GROUPS[g0]}</td></tr>'
                lab = "Mind map (chapter opener)" if i["label"] == "MM" else i["label"]
                mt = "with questions" if (i["mins"] == 0 and "nswers" in i["label"] and i["g"] == "Q") else (hm(i["mins"]) if i["mins"] else "—")
                toc += f'<tr><td></td><td class="it">{lab}</td><td class="num">{pr(i["first"], i["last"])}</td><td class="num">{mt}</td><td>{plan.DAYS.get(i["day"], "—")}</td></tr>'
    _, _, ms = find(files, "MS", plan.PARTS["MS"][5][0][1]); _, _, mmf = find(files, "MMF", plan.PARTS["MMF"][5][0][1])
    ref_ms = f"p. {pr(ms['first'], ms['last'])}" if book else f"File 05 p. {pr(ms['first'], ms['last'])}"
    ref_mm = f"p. {mmf['first']}" if book else f"File 05 p. {mmf['first']}"
    intro_ar = ("صفحة «Study tracker» قبل الخطة فيها مربع لكل جلسة ومسار سريع إذا تأخرت. " if True else "") + ("هذا الكتاب يجمع ملفاتك السبعة بنفس الترتيب، وكل ملف يبدأ بغلاف ملوّن، وكل فصل يبدأ بصفحة فاصلة فيها خطواته الأربع وصفحاتها ووقتها ومربعات تضع عليها علامة عند الإنهاء. رقم الصفحة أعلى اليمين هو رقم الكتاب."
                if book else
                "سبعة ملفات مرقّمة بنفس تقسيمك. كل ملف يبدأ بغلاف ملوّن فيه محتوياته وصفحاتها ووقتها، وكل فصل يبدأ بصفحة فاصلة فيها خطواته الأربع ومربعات تضع عليها علامة عند الإنهاء. أرقام الصفحات في الخطة هي صفحات كل ملف، ومكتوبة أعلى يمين كل صفحة.")
    body = f"""
<section style="--sec:var(--accent);--wash:var(--accent-wash)">
  <div class="sec-head"><span class="sec-num">00</span>
    <h2>Your A+ plan: 7 files, one goal<span class="ar">خطتك إلى الـ A+: سبعة ملفات وهدف واحد</span></h2></div>
  <p>Final exam: <strong>Tuesday 29/12/2026, 8:00–11:00</strong> · 45% · Chapters 1–8 and 10 (Chapter 10 Extra Reading excluded). Time left from Friday 22:05: <strong>tonight + 3 full days</strong>. Planned work: <strong>{hm(study)}</strong>.{" Book: <strong>" + str(total) + " pages</strong>." if book else ""}</p>
  <p class="order">{order}</p>
  <p>Every chapter has the same four parts: <strong>① mind map → ② full lessons → ③ summary of rules → ④ practice questions with answers</strong>. Chapters 6 · 7 · 8 end with the guide that links them; Chapters 4 · 5 end with the Probability Playbook. New chapters (10, 6, 8) are timed as deep study, the midterm chapters as a faster second reading.</p>
  <ar t="كيف تستخدم الخطة">{intro_ar} لا يوجد أي محتوى عن R أو المختبر.</ar>
</section>

<section style="--sec:var(--ink-1);--wash:var(--ink-1-wash)">
  <div class="sec-head"><span class="sec-num">01</span>
    <h2>The execution plan, hour by hour<span class="ar">الخطة التنفيذية ساعة بساعة</span></h2></div>
  <p>Each block includes the time to solve and check. A 10-minute break follows every block (30 minutes after the mock); lunch is at the first block after 13:00. If you start later, shift the clock but keep the order. Grey rows are optional.</p>
  {days}
  <h3>Tue 29 · exam morning</h3>
  <div class="tbl-wrap"><table class="plan"><thead><tr><th>Time</th><th>Do</th></tr></thead><tbody>
    <tr><td class="ck">6:00</td><td>Wake, breakfast, water. No new questions.</td></tr>
    <tr><td class="ck">6:30</td><td>Course mind map ({ref_mm}) and Master Sheet ({ref_ms}), 25 minutes, calmly.</td></tr>
    <tr><td class="ck">7:00</td><td>Check: calculator (fresh battery), pens, pencil, ID. Leave.</td></tr>
    <tr><td class="ck">7:40</td><td>At the hall. Read your list of mistakes once, then put it away.</td></tr>
  </tbody></table></div>
</section>

<section style="--sec:var(--ink-2);--wash:var(--ink-2-wash)">
  <div class="sec-head"><span class="sec-num">02</span>
    <h2>{"Contents: pages, time and day" if book else "The 7 files: pages, time and day"}<span class="ar">الفهرس: الصفحات والوقت واليوم</span></h2></div>
  <div class="tbl-wrap"><table class="toc"><thead><tr><th></th><th>Item</th><th>Pages</th><th>Time</th><th>Day</th></tr></thead><tbody>{toc}</tbody></table></div>
</section>
"""
    css = """<style>
.plan td.ck,.plan th:first-child{width:8%;font-family:var(--mono);white-space:nowrap}
.plan td.num,.toc td.num{white-space:nowrap;text-align:right;font-family:var(--mono);font-size:.84rem}
.plan td.wh{font-size:.8rem;text-align:right}
.plan tr.opt td{color:#8a94a3;font-style:italic}
.toc tr.fl td{background:var(--accent-wash);border-top:3px solid var(--accent);font-size:1.02rem}
.toc tr.ch td{background:var(--surface);border-top:1px solid var(--rule)}
.toc td{padding-top:2px;padding-bottom:2px} .toc td.sn{font-family:var(--display);font-weight:800;font-size:1.2rem;color:var(--accent)}
.toc td.it{padding-left:14px}
.toc tr.grp td{font-family:var(--mono);font-size:.68rem;text-transform:uppercase;letter-spacing:.04em;color:var(--ink-1);padding-top:4px;padding-left:14px}
.toc .mode{font-family:var(--mono);font-size:.7rem;text-transform:uppercase;color:var(--ink-3);margin-left:6px}
.toc .fn{font-family:var(--mono);font-size:.7rem;color:var(--ink-4)}
p.order{font-size:.95rem;line-height:1.9;border-radius:8px;border:1px solid var(--rule);border-left:5px solid var(--accent);padding:8px 12px;background:var(--surface)}
</style>"""
    chips = '<span class="chip"><strong>7 files</strong> one goal: A+</span><span class="chip"><strong>Map → lessons → rules → questions</strong></span><span class="chip"><strong>Final</strong> 29/12 · 8:00 · 45%</span>'
    title = "STAT 2101 Final Book" if book else "STAT 2101 A+ Plan"
    doc = f"""{head(title)}{css}{design.PLAN_CSS}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Final exam</p>
  <div class="meta-strip">{chips}</div>
</header>
{markup(body, {})}
<footer>
  <p><strong>{title}.</strong> Built from Dr. Yasir's lecture slides and the chapter study sets. Every number was computed by code; normal areas match Table E (z to two decimals). No R or lab material. A+ tips are in File 05.</p>
</footer>
</div>
"""
    i = doc.index('<div class="wrap">'); doc = doc[:i] + figs5.keep_case(doc[i:])
    p = HTML + ("/00-Final-Book-Front.html" if book else "/00-A-Plus-Plan.html"); open(p, "w", encoding="utf-8").write(doc)
    return p

def render(src, out, title):
    man = GEN + "/front.json"; os.makedirs(GEN, exist_ok=True)
    json.dump([dict(src=src, out=out, title=title)], open(man, "w"), indent=1)
    subprocess.run(["python3", R + "common/restyle.py", man], check=True, capture_output=True)
    return len(PdfReader(out).pages)

# ---------- assembly ----------
def stamp(text_right, W, H):
    buf = io.BytesIO(); cv = canvas.Canvas(buf, pagesize=(W, H))
    cv.setFont("Helvetica", 7); cv.setFillColor(HexColor("#78828f")); cv.drawRightString(W - 18, H - 13, text_right)
    cv.save(); buf.seek(0); return PdfReader(buf).pages[0]

def add_pdf_page(w, pg, label, stamped=True):
    w.add_page(pg)
    if stamped:
        W, H = float(pg.mediabox.width), float(pg.mediabox.height)
        w.pages[-1].merge_page(stamp(label(len(w.pages)), W, H)); w.pages[-1].compress_content_streams(level=9)

def add_file(w, F, D, label, parent=None):
    mm = PdfReader(plan.MM)
    add_pdf_page(w, PdfReader(D[("cover", F["n"])]).pages[0], label, stamped=False)
    w.add_outline_item("Cover", len(w.pages) - 1, parent=parent)
    for P in F["parts"]:
        pp = parent
        start_part = len(w.pages)
        if P["divider"]:
            add_pdf_page(w, PdfReader(D[("div", P["key"])]).pages[0], label, stamped=False)
        if len(F["parts"]) > 1:
            pp = w.add_outline_item(f"{P['title']}  ·  {hm(P['mins'])}", start_part, parent=parent)
        for i in P["items"]:
            src = [mm.pages[i["page"]]] if i["page"] is not None else PdfReader(i["path"]).pages
            s0 = len(w.pages)
            for pg in src: add_pdf_page(w, pg, label)
            w.add_outline_item("Mind map" if i["label"] == "MM" else i["label"], s0, parent=pp)

# ---------- study tracker ----------
def short_ref(files, refs, book):
    if not refs: return "—"
    by = {}
    for k, lab in refs:
        F, P, i = find(files, k, lab); by.setdefault(F["n"], []).append((i["first"], i["last"]))
    out = []
    for n, rs in by.items():
        a, b = min(r[0] for r in rs), max(r[1] for r in rs)
        out.append(f"p. {pr(a, b)}" if book else f"F{n:02d}·{pr(a, b)}")
    return "<br>".join(out)

EXPRESS = ["10", "6", "7", "8", "4", "5", "1", "2", "3"]
def tracker_pdf(files, book, out):
    days = []
    for d in (1, 2, 3, 4):
        rows = [(b, hm(m).replace(" h ", "h").replace(" min", "m"), short_ref(files, r, book), b.startswith("If time")) for b, m, r in plan.PLAN[d]]
        mins = sum(m for b, m, _ in plan.PLAN[d] if not b.startswith("If time"))
        days.append(dict(n=d, title=f"Day {d} · {plan.DAYS[d]}", mins=hm(mins), rows=rows))
    express = []
    for k in EXPRESS:
        P = next(P for F in files for P in F["parts"] if P["key"] == k)
        its = [i for i in P["items"] if i["g"] in ("S", "Q")]
        F = next(F for F in files if P in F["parts"])
        a, b = its[0]["first"], its[-1]["last"]
        express.append((f"Ch {k}: rules sheet + questions", hm(sum(i["mins"] for i in its)).replace(" h ", "h").replace(" min", "m"),
                        f"p. {pr(a, b)}" if book else f"F{F['n']:02d}·{pr(a, b)}"))
    render_pages([([design.tracker(days, express, book)], out)])
    assert npages_fresh(out) == 1, out
    return out

def build_files():
    os.makedirs(PLAN_DIR, exist_ok=True)
    for old in os.listdir(PLAN_DIR):
        if old.endswith(".pdf"): os.remove(os.path.join(PLAN_DIR, old))
    files = layout(None)
    front = GEN + "/plan-front.pdf"; render(front_html(files, False, 0), front, "A+ plan")
    w = PdfWriter()
    for pg in list(PdfReader(tracker_pdf(files, False, GEN + "/tracker-files.pdf")).pages) + list(PdfReader(front).pages): w.add_page(pg)
    w.add_outline_item("Study tracker", 0); w.add_outline_item("Plan, hour by hour", 1)
    w.add_metadata({"/Title": "STAT 2101 · 00 · Plan and study tracker"}); w.write(PLAN_DIR + "/00-Plan-Read-First.pdf")
    D = gen_design(files, "file")
    for F in files:
        w = PdfWriter(); n = F["last"]
        add_file(w, F, D, lambda p, F=F, n=n: f"File {F['n']:02d} · {F['short']}  ·  p. {p} / {n}")
        w.add_metadata({"/Title": f"STAT 2101 · File {F['n']:02d} · {F['title']}"}); w.compress_identical_objects()
        out = f"{PLAN_DIR}/{fname(F['n'], F['slug'])}"; w.write(out)
        assert len(w.pages) == n, (out, len(w.pages), n)
        print(f"{os.path.basename(out):45s} {n:4d} p  {os.path.getsize(out) // 1024:6d} KB")

def build_book():
    front = GEN + "/front.pdf"; n = 7
    for _ in range(4):
        files = layout(n + 2); total = files[-1]["last"]
        m = render(front_html(files, True, total), front, "Final Book · plan and contents")
        if m == n: break
        n = m
    files = layout(n + 2); total = files[-1]["last"]
    D = gen_design(files, "book", total); trk = tracker_pdf(files, True, GEN + "/tracker-book.pdf")
    w = PdfWriter()
    w.add_page(PdfReader(D[("book", 0)]).pages[0]); w.add_outline_item("Cover", 0)
    w.add_page(PdfReader(trk).pages[0]); w.add_outline_item("Study tracker", 1)
    for pg in PdfReader(front).pages: w.add_page(pg)
    w.add_outline_item("00 · Plan and contents", 2)
    for F in files:
        parent = w.add_outline_item(f"{F['n']:02d} · {F['title']}  ·  {hm(F['mins'])}", F["first"] - 1)
        add_file(w, F, D, lambda p: f"STAT 2101 Final Book  ·  p. {p} / {total}", parent)
    w.add_metadata({"/Title": "STAT 2101 Final Book (7 files in the student's order)"})
    w.compress_identical_objects(); w.write(BOOK_PDF)
    assert len(w.pages) == total, (len(w.pages), total)
    print(BOOK_PDF, len(w.pages), "pages", os.path.getsize(BOOK_PDF) // 1024, "KB")

if __name__ == "__main__":
    build_files()
    build_book()
