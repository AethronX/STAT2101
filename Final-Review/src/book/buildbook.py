"""Build the student's study plan in their order:
  A-Plus-Plan/00-Plan-Read-First.pdf + one numbered PDF per step (01-Ch10 ... 15-Final-Exams), and
  Final-Review/STAT2101-FINAL-BOOK.pdf (the same steps in one file, with the same plan in front).
Contents, times and the day plan live in plan.py.  Run: python3 buildbook.py"""
import os, sys, json, io, subprocess
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, "/home/user/STAT2101/Chapter3/src", "/home/user/STAT2101/Chapter5/src"): sys.path.insert(0, p)
import plan, figs5
from ch3lib import head, markup
R = plan.R; HTML = R + "Final-Review/html"
BOOK_PDF = R + "Final-Review/STAT2101-FINAL-BOOK.pdf"
PLAN_DIR = R + "A-Plus-Plan"
NP = {}
def npages(p):
    if p not in NP: NP[p] = len(PdfReader(p).pages)
    return NP[p]
def hm(m):
    h, m = divmod(m, 60)
    return f"{h} h {m:02d} min" if h else f"{m} min"
def pr(a, b): return f"{a}" if a == b else f"{a}–{b}"
def fname(n, slug): return f"{n:02d}-{slug}.pdf"

# ---------- layout ----------
def layout(offset):
    """Sections with 1-based page ranges. offset = pages before the first section (book) or None (each file from p. 1)."""
    secs = []; p = (offset or 0) + 1
    for n, (key, slug, title, short, mode, its) in enumerate(plan.SECTIONS, 1):
        if offset is None: p = 1
        s = dict(n=n, key=key, slug=slug, title=title, short=short, mode=mode, items=[])
        if key in plan.MMPAGE:
            s["items"].append(dict(g="", label="MM", path=plan.MM, page=plan.MMPAGE[key], first=p, last=p, mins=2, day=its[0][4])); p += 1
        for g, label, path, mins, day in its:
            k = npages(path); s["items"].append(dict(g=g, label=label, path=path, page=None, first=p, last=p + k - 1, mins=mins, day=day)); p += k
        s["first"], s["last"] = s["items"][0]["first"], s["items"][-1]["last"]
        s["mins"] = sum(i["mins"] for i in s["items"]); s["days"] = sorted({i["day"] for i in s["items"] if i["day"]})
        secs.append(s)
    return secs

def find(secs, key, label):
    for s in secs:
        if s["key"] == key:
            for i in s["items"]:
                if i["label"] == label: return s, i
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

# ---------- front pages (plan + contents) ----------
def front_html(secs, book, total):
    def where(refs):
        if not refs: return "—"
        by = {}
        for k, lab in refs:
            s, i = find(secs, k, lab); by.setdefault(s["n"], []).append((i["first"], i["last"]))
        out = []
        for n, rs in by.items():
            rs.sort(); m = []
            for a, b in rs:
                if m and a <= m[-1][1] + 1: m[-1][1] = max(m[-1][1], b)
                else: m.append([a, b])
            pages = ", ".join(pr(a, b) for a, b in m)
            out.append(f"p. {pages}" if book else f"<b>File {n:02d}</b> p. {pages}")
        return "; ".join(out)
    study = sum(m for d in plan.PLAN.values() for _, m, _ in d)
    order = " → ".join(f"<b>{s['n']:02d}</b> {s['short']}" for s in secs)
    goals = {1: "Start tonight with the newest chapter: Chapter 10 lessons, while the mind is fresh.",
             2: "Finish Ch 10, then Ch 5 → Ch 6 → Ch 7 (each: map, lessons, rules, questions).",
             3: "Ch 8, the 6 · 7 · 8 decision guide, Ch 4, the Probability file, Ch 3.",
             4: "Ch 2, Ch 1, then the three whole-course files, then Mock A and Mock B Section A. Sleep by 22:30."}
    ar = {1: "الليلة ساعتان فقط: الخريطة الذهنية للفصل 10 ثم الدرسان 10-1 و 10-2. ثم نم مباشرة، فالنوم جزء من الخطة.",
          2: "أطول يوم: الفصل 10 (الملخص والأسئلة)، ثم 5، ثم 6، ثم 7 بنفس النظام: خريطة، دروس، قوانين، أسئلة. الفصل 6 جديد عليك فخذ وقتك في دروسه، والفصلان 5 و 7 مراجعة أسرع.",
          3: "الفصل 8 ثم ملف التفريق بين 6 و 7 و 8 مباشرة، لأن اختيار الأداة هو أصعب نقطة في النهائي. ثم الفصل 4 وملف الاحتمالات معًا، ثم الفصل 3.",
          4: "الفصلان 2 و 1 بسرعة، ثم ملفات المراجعة الثلاثة، ثم اختبار A كاملًا بوقته وتصحيحه، ثم قسم الاختيار من متعدد في اختبار B. نم قبل 10:30."}
    days = ""
    for d in (1, 2, 3, 4):
        rows, end = clock(d); mins = sum(m for _, _, m, r in rows if r is not None)
        tr = "".join(f'<tr><td class="ck">{ck(t)}</td><td>{b}</td><td class="num">{hm(m)}</td><td class="wh">{where(r) if r is not None else "—"}</td></tr>' for t, b, m, r in rows)
        days += f"""<h3>Day {d} · {plan.DAYS[d]} · {hm(mins)} of study · ends about {ck(end)}</h3>
<p><strong>Goal:</strong> {goals[d]}</p>
<div class="tbl-wrap"><table class="plan"><thead><tr><th>Start</th><th>Block</th><th>Time</th><th>{"Book pages" if book else "File and pages"}</th></tr></thead><tbody>{tr}</tbody></table></div>
<ar t="اليوم {d}">{ar[d]}</ar>"""
    toc = ""
    for s in secs:
        dtxt = " · ".join(plan.DAYS[x] for x in s["days"]) or "—"
        head_pages = pr(s["first"], s["last"]) if book else f"{s['last']} pages"
        fn = "" if book else f'<br><span class="fn">{fname(s["n"], s["slug"])}</span>'
        toc += f'<tr class="ch"><td class="sn">{s["n"]:02d}</td><td><strong>{s["title"]}</strong> <span class="mode">{s["mode"]}</span>{fn}</td><td class="num"><strong>{head_pages}</strong></td><td class="num"><strong>{hm(s["mins"])}</strong></td><td>{dtxt}</td></tr>'
        g0 = None
        for i in s["items"]:
            if i["g"] and i["g"] != g0:
                g0 = i["g"]; toc += f'<tr class="grp"><td></td><td colspan="4">{plan.GROUPS[g0]}</td></tr>'
            lab = "Mind map (chapter opener)" if i["label"] == "MM" else i["label"]
            mt = "with questions" if (i["mins"] == 0 and "nswers" in i["label"] and i["day"]) else (hm(i["mins"]) if i["mins"] else "—")
            toc += f'<tr><td></td><td>{lab}</td><td class="num">{pr(i["first"], i["last"])}</td><td class="num">{mt}</td><td>{plan.DAYS.get(i["day"], "—")}</td></tr>'
    ms = find(secs, "MS", plan.SECTIONS[12][5][0][1])[1]; mmf = find(secs, "MMF", plan.SECTIONS[11][5][0][1])[1]
    ref_ms = f"p. {pr(ms['first'], ms['last'])}" if book else "File 13"
    ref_mm = f"p. {mmf['first']}" if book else "File 12, page 1"
    intro_ar = ("هذا الكتاب مرتّب بنفس ترتيب خطتك تمامًا، فتذاكر صفحاته من الأول إلى الآخر. رقم الصفحة في الزاوية العلوية اليمنى هو رقم الكتاب المستخدم في الخطة والفهرس، وفيه إشارات مرجعية (Bookmarks) لكل خطوة."
                if book else
                "هذا المجلد فيه ملف لكل خطوة من خطتك، مرقّم بنفس ترتيبك من 01 إلى 15، فافتح الملفات بالترتيب. أرقام الصفحات في الخطة هي صفحات كل ملف، ومكتوبة أيضًا في الزاوية العلوية اليمنى من كل صفحة. وإذا أردت كل شيء في ملف واحد فالكتاب النهائي مرتّب بنفس الترتيب.")
    body = f"""
<section style="--sec:var(--accent);--wash:var(--accent-wash)">
  <div class="sec-head"><span class="sec-num">00</span>
    <h2>Your A+ plan, in your order<span class="ar">خطتك إلى الـ A+ بترتيبك أنت</span></h2></div>
  <p>Final exam: <strong>Tuesday 29/12/2026, 8:00–11:00</strong> · 45% · Chapters 1–8 and 10 (Chapter 10 Extra Reading excluded). Time left from Friday 21:50: <strong>tonight + 3 full days</strong>. Planned work: <strong>{hm(study)}</strong>.{" Book: <strong>" + str(total) + " pages</strong>." if book else ""}</p>
  <p class="order">{order}</p>
  <p>Every chapter has the same four parts: <strong>① mind map → ② full lessons → ③ summary of rules → ④ practice questions with answers</strong>. Chapters you studied for the midterm (5, 7, 4, 3, 2, 1) are timed as a faster second reading; the new ones (10, 6, 8) as deep study.</p>
  <ar t="كيف تستخدم الخطة">{intro_ar} لا يوجد أي محتوى عن R أو المختبر.</ar>
</section>

<section style="--sec:var(--ink-1);--wash:var(--ink-1-wash)">
  <div class="sec-head"><span class="sec-num">01</span>
    <h2>The execution plan, hour by hour<span class="ar">الخطة التنفيذية ساعة بساعة</span></h2></div>
  <p>Each block includes the time to solve and check. A 10-minute break follows every block (30 minutes after the mock); lunch is at the first block after 13:00. If you start later, shift the clock but keep the order.</p>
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
    <h2>{"Contents: pages, time and day" if book else "The 15 files: pages, time and day"}<span class="ar">الفهرس: الصفحات والوقت واليوم</span></h2></div>
  <div class="tbl-wrap"><table class="toc"><thead><tr><th></th><th>Item</th><th>Pages</th><th>Time</th><th>Day</th></tr></thead><tbody>{toc}</tbody></table></div>
</section>

<section style="--sec:var(--ink-3);--wash:var(--ink-3-wash)">
  <div class="sec-head"><span class="sec-num">03</span>
    <h2>Rules that protect the A+<span class="ar">قواعد تحمي الـ A+</span></h2></div>
  <h3>1 · How to work a chapter (same four steps every time)</h3>
  <p><strong>① Mind map</strong> (2 min): see the whole chapter first. <strong>② Lessons</strong>: read each worked example, cover the solution, redo it alone; slowly in a new chapter, faster in a chapter you studied, stopping only where something is unclear. <strong>③ Summary</strong>: say each formula aloud with when to use it. <strong>④ Questions</strong>: solve, check each answer at once, and write every miss on one sheet of paper with its reason (formula, table, wording, arithmetic). That sheet is what you read on exam morning.</p>
  <h3>2 · The mock final</h3>
  <p>Phone in another room, tables only (they are at the end of {"the book" if book else "File 15"}), timer 3:00:00. Budget: <strong>MCQ 15 × 2 = 30 marks in 40 min</strong>, structured 70 marks in 120 min, 20 min to check. Mark it strictly and fill its error table. Target: <strong>≥ 85</strong>. Mock B: do Section A timed; do its structured part only if time is left.</p>
  <h3>3 · If you fall behind (cut in this order)</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Cut first</th><th>Never cut</th></tr></thead><tbody>
    <tr><td>In Ch 5, 7, 4, 3, 2, 1: lesson text around examples you can already solve (read the worked examples only) · half of those Questions files (odd numbers) · Mock B Section A</td><td>Every lesson of Ch 10, 6, 8 · the 6 · 7 · 8 decision guide · the Probability file · every summary sheet · Mock A with its marking · sleep</td></tr>
  </tbody></table></div>
  <ar t="الذكاء في المذاكرة">الدرجة العالية تأتي من <b>تصحيح الأخطاء</b> وليس من قراءة كل شيء. كل خطأ تكتبه في ورقة الأخطاء وتفهم سببه هو درجة مضمونة في النهائي. أهم سؤال في النهائي: <b>أي فصل وأي أداة؟</b> (z أم t، فترة ثقة أم اختبار فرضية، ذو حدين أم طبيعي)، ولهذا يأتي ملف 6-7-8 بعد الفصل 8 مباشرة، وملف الاحتمالات بعد الفصل 4.</ar>
  <h3>4 · Exam room</h3>
  <p>Write the formula, substitute, then the answer with units and a sentence. State H₀/H₁ and the decision in words. Show the table value (z to 2 dp, t with d.f.). Leave a hard part and return after the MCQs. Last 20 minutes: check every sign, every √n, every one- vs two-tail.</p>
</section>
"""
    css = """<style>
.plan td.ck,.plan th:first-child{width:8%;font-family:var(--mono);white-space:nowrap}
.plan td.num,.toc td.num{white-space:nowrap;text-align:right;font-family:var(--mono);font-size:.84rem}
.plan td.wh{font-size:.8rem;text-align:right}
.toc tr.ch td{background:var(--wash,var(--surface));border-top:2px solid var(--rule)}
.toc td{padding-top:2px;padding-bottom:2px} .toc td.sn{font-family:var(--mono);font-weight:700;color:var(--accent)}
.toc tr.grp td{font-family:var(--mono);font-size:.68rem;text-transform:uppercase;letter-spacing:.04em;color:var(--ink-1);padding-top:4px}
.toc .mode{font-family:var(--mono);font-size:.7rem;text-transform:uppercase;color:var(--ink-3);margin-left:6px}
.toc .fn{font-family:var(--mono);font-size:.7rem;color:var(--ink-4)}
p.order{font-size:.92rem;line-height:1.9;border:1px solid var(--rule);border-left:4px solid var(--accent);padding:6px 10px;background:var(--surface)}
</style>"""
    chips = '<span class="chip"><strong>Your order</strong> 10 → 5 → 6 → 7 → 8 → … → exams</span><span class="chip"><strong>Map → lessons → rules → questions</strong></span><span class="chip"><strong>Final</strong> 29/12 · 8:00 · 45%</span>'
    title = "STAT 2101 Final Book" if book else "STAT 2101 A+ Plan"
    doc = f"""{head(title)}{css}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Final exam</p>
  <div class="meta-strip">{chips}</div>
</header>
{markup(body, {})}
<footer>
  <p><strong>{title}.</strong> Built from Dr. Yasir's lecture slides and the chapter study sets. Every number was computed by code; normal areas match Table E (z to two decimals). No R or lab material.</p>
</footer>
</div>
"""
    i = doc.index('<div class="wrap">'); doc = doc[:i] + figs5.keep_case(doc[i:])
    p = HTML + ("/00-Final-Book-Front.html" if book else "/00-A-Plus-Plan.html"); open(p, "w", encoding="utf-8").write(doc)
    return p

def render(src, out, title):
    man = HERE + "/manifest.json"
    json.dump([dict(src=src, out=out, title=title)], open(man, "w"), indent=1)
    subprocess.run(["node", R + "common/make-pdf.js", man], check=True, capture_output=True)
    return len(PdfReader(out).pages)

def stamp(text_right, banner, W, H):
    buf = io.BytesIO(); cv = canvas.Canvas(buf, pagesize=(W, H))
    cv.setFont("Helvetica", 7); cv.setFillColor(HexColor("#78828f")); cv.drawRightString(W - 18, H - 13, text_right)
    if banner:
        cv.setFillColor(HexColor("#1f4e79")); cv.roundRect(18, H - 20, cv.stringWidth(banner, "Helvetica-Bold", 8) + 14, 13, 3, fill=1, stroke=0)
        cv.setFillColor(HexColor("#ffffff")); cv.setFont("Helvetica-Bold", 8); cv.drawString(25, H - 16.2, banner)
    cv.save(); buf.seek(0); return PdfReader(buf).pages[0]

def banner_for(s):
    days = " + ".join(f"Day {d} {plan.DAYS[d]}" for d in s["days"])
    return f"STEP {s['n']:02d}  ·  {s['short'].upper()}  ·  {s['mode'].upper()}  ·  {days}  ·  {hm(s['mins'])}"

def add_section(w, s, label_fn, parent=None):
    mm = PdfReader(plan.MM)
    for i in s["items"]:
        src = [mm.pages[i["page"]]] if i["page"] is not None else PdfReader(i["path"]).pages
        start = len(w.pages)
        for k, pg in enumerate(src):
            W, H = float(pg.mediabox.width), float(pg.mediabox.height)
            first_page = (i is s["items"][0] and k == 0)
            w.add_page(pg); w.pages[-1].merge_page(stamp(label_fn(len(w.pages)), banner_for(s) if first_page else None, W, H))
            w.pages[-1].compress_content_streams(level=9)
        w.add_outline_item("Mind map" if i["label"] == "MM" else i["label"], start, parent=parent)

def build_files():
    os.makedirs(PLAN_DIR, exist_ok=True)
    for old in os.listdir(PLAN_DIR):
        if old.endswith(".pdf"): os.remove(os.path.join(PLAN_DIR, old))
    secs = layout(None)
    render(front_html(secs, False, 0), PLAN_DIR + "/00-Plan-Read-First.pdf", "A+ plan")
    for s in secs:
        w = PdfWriter(); n = s["last"]
        add_section(w, s, lambda p, s=s, n=n: f"File {s['n']:02d} · {s['short']}  ·  p. {p} / {n}")
        w.add_metadata({"/Title": f"STAT 2101 · Step {s['n']:02d} · {s['title']}"}); w.compress_identical_objects()
        out = f"{PLAN_DIR}/{fname(s['n'], s['slug'])}"; w.write(out)
        assert len(w.pages) == n
        print(f"{os.path.basename(out):45s} {n:4d} p  {os.path.getsize(out) // 1024:6d} KB")

def build_book():
    front = HERE + "/front.pdf"; n = 9
    for _ in range(4):
        secs = layout(n); total = secs[-1]["last"]
        m = render(front_html(secs, True, total), front, "Final Book · plan and contents")
        if m == n: break
        n = m
    secs = layout(n); total = secs[-1]["last"]
    w = PdfWriter()
    for pg in PdfReader(front).pages: w.add_page(pg)
    w.add_outline_item("00 · Plan and contents", 0)
    for s in secs:
        parent = w.add_outline_item(f"{s['n']:02d} · {s['title']}  ·  {hm(s['mins'])}", s["first"] - 1)
        add_section(w, s, lambda p: f"STAT 2101 Final Book  ·  p. {p} / {total}", parent)
    w.add_metadata({"/Title": "STAT 2101 Final Book (student's order)"})
    w.compress_identical_objects(); w.write(BOOK_PDF)
    assert len(w.pages) == total
    print(BOOK_PDF, len(w.pages), "pages", os.path.getsize(BOOK_PDF) // 1024, "KB")
    os.remove(front)

if __name__ == "__main__":
    build_files()
    build_book()
