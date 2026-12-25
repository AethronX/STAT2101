"""Build (1) one complete PDF per new chapter (6, 8, 10) and (2) the whole-course Final Book with a timed plan.
Run: python3 buildbook.py   (needs the chapter PDFs already rendered; renders the front pages with common/make-pdf.js)"""
import os, sys, json, io, subprocess
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/Chapter3/src"); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, "/home/user/STAT2101/Chapter5/src")
import plan, figs5
from ch3lib import head, markup
R = plan.R; OUT = R + "Final-Review"; HTML = OUT + "/html"
BOOK_PDF = OUT + "/STAT2101-FINAL-BOOK.pdf"
NPAGES = {}
def npages(p):
    if p not in NPAGES: NPAGES[p] = len(PdfReader(p).pages)
    return NPAGES[p]
def hm(m):
    h, m = divmod(m, 60)
    return f"{h} h {m:02d} min" if h else f"{m} min"

# ---------- 1 · one complete file per new chapter ----------
ONLY = ("5", "6", "8", "10")
def chapter_files():
    for key, title, mode, items in plan.BOOK:
        if key not in ONLY: continue
        w = PdfWriter(); mm = PdfReader(plan.MM)
        w.add_page(mm.pages[plan.MMPAGE[key]]); w.add_outline_item("Mind map", 0)
        for g, label, path, mins, day in items:
            start = len(w.pages)
            for pg in PdfReader(path).pages: w.add_page(pg)
            w.add_outline_item(label, start)
        out = f"{R}Chapter{key}/STAT2101-Ch{key}-COMPLETE.pdf"
        w.add_metadata({"/Title": f"STAT 2101 · {title} (complete)"})
        w.write(out); print(out, len(w.pages), "pages")

# ---------- 2 · book layout ----------
def layout(front_n):
    """Return list of sections with page ranges (1-based book pages)."""
    p = front_n + 1; secs = []
    secs.append(dict(key="0", title="The whole course on one page", mode="Map", items=[dict(label="Course mind map", path=plan.MM, page=0, first=p, last=p, mins=5, day=0, g="")], first=p, last=p, mins=5))
    p += 1
    for key, title, mode, items in plan.BOOK + plan.TAIL:
        s = dict(key=key, title=title, mode=mode, items=[])
        if key in plan.MMPAGE:
            s["items"].append(dict(label="MM", path=plan.MM, page=plan.MMPAGE[key], first=p, last=p, mins=2, day=items[0][4], g="")); p += 1
        for g, label, path, mins, day in items:
            n = npages(path); s["items"].append(dict(g=g, label=label, path=path, page=None, first=p, last=p + n - 1, mins=mins, day=day)); p += n
        s["first"] = s["items"][0]["first"]; s["last"] = s["items"][-1]["last"]
        s["mins"] = sum(i["mins"] for i in s["items"]); secs.append(s)
    return secs, p - 1

def find(secs, key, prefix):
    for s in secs:
        if s["key"] == key:
            for i in s["items"]:
                if i["label"].startswith(prefix): return i
    raise KeyError((key, prefix))

def pr(a, b): return f"{a}" if a == b else f"{a}–{b}"

def clock(day):
    h, m = plan.START[day]; t = h * 60 + m; rows = []; lunch = False
    for block, mins, refs in plan.PLAN[day]:
        if not lunch and t >= 13 * 60:
            rows.append((f"{t // 60}:{t % 60:02d}", "Lunch + rest (no screens)", 60, None)); t += 60; lunch = True
        rows.append((f"{t // 60}:{t % 60:02d}", block, mins, refs)); t += mins
        t += 30 if mins >= 180 else 10
        t = -(-t // 5) * 5
    return rows, t

def front_html(secs, total, front_n):
    study = sum(m for d in plan.PLAN.values() for _, m, _ in d)
    def refs_pages(refs):
        rs = sorted((find(secs, k, pre)["first"], find(secs, k, pre)["last"]) for k, pre in refs); m = []
        for a, b in rs:
            if m and a <= m[-1][1] + 1: m[-1][1] = max(m[-1][1], b)
            else: m.append([a, b])
        return ", ".join(pr(a, b) for a, b in m) if m else "—"
    # --- plan tables ---
    days = ""
    goals = {1: "Learn Chapter 6 completely, then Chapter 7 (it is the base of Chapter 8).",
             2: "Learn Chapter 8 and Chapter 10 completely, with the Ch 6 · 7 · 8 decision guide in between.",
             3: "Mock Final A at exam time (it shows your weak spots), then Chapters 1, 2, 3 in full.",
             4: "Mock Final B at exam time, then Chapters 4 and 5 in full, the Master Sheet, sleep early."}
    ar = {1: "الفصل 6 جديد عليك: اقرأ كل درس بتمعّن وأعد حل أمثلته بنفسك، ثم الملخص، ثم الأسئلة مع التصحيح الفوري. بعده الفصل 7 كاملًا لأنه الأساس المباشر للفصل 8 غدًا.",
          2: "الفصل 8 ثم دليل التفريق بين 6 و 7 و 8 ثم الفصل 10. أصعب نقطة في النهائي هي اختيار الأداة، ولهذا يأتي الدليل قبل أسئلة الفصل 8.",
          3: "اختبار A الساعة 8:00 بالضبط وبالجداول فقط، وهو يكشف نقاط ضعفك قبل مراجعة الفصول القديمة. بعد التصحيح ادرس الفصول 1 و 2 و 3 كاملة: الخريطة، ثم الدروس، ثم الملخص، ثم الأسئلة.",
          4: "اختبار B بنفس التوقيت، ثم الفصل 4 (الاحتمالات) والفصل 5 كاملين بنفس الترتيب. اختم بالـ Master Sheet ونم قبل 10:30 مساءً."}
    for d in (1, 2, 3, 4):
        rows, end = clock(d); mins = sum(m for _, _, m, r in rows if r is not None)
        tr = "".join(f'<tr><td class="ck">{t}</td><td>{b}</td><td class="num">{hm(m)}</td><td class="num">{refs_pages(r) if r is not None else "—"}</td></tr>' for t, b, m, r in rows)
        days += f"""<h3>Day {d} · {plan.DAYS[d]} · {hm(mins)} of study · ends about {end // 60}:{end % 60:02d}</h3>
<p><strong>Goal:</strong> {goals[d]}</p>
<div class="tbl-wrap"><table class="plan"><thead><tr><th>Start</th><th>Block</th><th>Time</th><th>Book pages</th></tr></thead><tbody>{tr}</tbody></table></div>
<ar t="اليوم {d}">{ar[d]}</ar>"""
    # --- contents ---
    toc = ""
    for s in secs:
        name = s["title"]; dset = sorted({i["day"] for i in s["items"] if i["day"]})
        dtxt = " · ".join(plan.DAYS[x] for x in dset) or "—"
        toc += f'<tr class="ch"><td colspan="2"><strong>{name}</strong> <span class="mode">{s["mode"]}</span></td><td class="num"><strong>{pr(s["first"], s["last"])}</strong></td><td class="num"><strong>{hm(s["mins"]) if s["mins"] else "—"}</strong></td><td>{dtxt}</td></tr>'
        g0 = None
        for i in s["items"]:
            if i["g"] and i["g"] != g0:
                g0 = i["g"]; toc += f'<tr class="grp"><td></td><td colspan="4">{plan.GROUPS[g0]}</td></tr>'
            lab = "① Mind map (chapter opener)" if i["label"] == "MM" else i["label"]
            mt = "with questions" if (i["mins"] == 0 and i["label"].startswith("Answers")) else (hm(i["mins"]) if i["mins"] else "—")
            toc += f'<tr><td></td><td>{lab}</td><td class="num">{pr(i["first"], i["last"])}</td><td class="num">{mt}</td><td>{plan.DAYS.get(i["day"], "—")}</td></tr>'
    first_learn = find(secs, "6", "MM")["first"]
    body = f"""
<section style="--sec:var(--accent);--wash:var(--accent-wash)">
  <div class="sec-head"><span class="sec-num">00</span>
    <h2>The Final Book: the whole course, in order, timed<span class="ar">الكتاب النهائي: المنهج كاملًا مرتّبًا ومحسوب الوقت</span></h2></div>
  <p>Final exam: <strong>Tuesday 29/12/2026, 8:00–11:00</strong> · 45% · Chapters 1–8 and 10 (Chapter 10 Extra Reading excluded). This one file replaces the folders. It is <strong>complete</strong>: every chapter, <strong>1 → 10</strong>, has the same four parts in the same order: <strong>① mind map → ② full lessons → ③ summary of rules → ④ practice questions with answers</strong>. After the chapters come the two mock finals, their answers, the whole-course sheets and the tables. Every item has a study time and a day. Total: <strong>{total} pages</strong>, <strong>{hm(study)}</strong> of planned work over 4 days.</p>
  <div class="big3">
    <div class="c1"><h4>DAYS 1–2 · new chapters</h4><p>Ch 6, Ch 7 (its base), Ch 8, Ch 10: deep study of every lesson, then the summary and all questions.</p></div>
    <div class="c2"><h4>DAYS 3–4 · studied before</h4><p>Ch 1, 2, 3 (day 3) and Ch 4, 5 (day 4): full lessons again, read faster, then summary and questions.</p></div>
    <div class="c3"><h4>TEST · exam conditions</h4><p>Mock A (day 3, 8:00) and Mock B (day 4, 8:00), marked at once. The Mixed Drill is a spare test.</p></div>
  </div>
  <ar t="كيف تستخدم هذا الكتاب">افتح هذا الملف فقط. الترتيب من الفصل 1 إلى 10، وكل فصل يبدأ بخريطته الذهنية وعليها شريط فيه <b>اليوم والوقت</b>. كل فصل مرتّب بنفس النظام: <b>الخريطة الذهنية، ثم الدروس كاملة، ثم ملخص القوانين، ثم الأسئلة التدريبية مع إجاباتها</b>. لكن <b>لا تذاكر بترتيب الصفحات</b>، بل بترتيب الخطة اليومية في الصفحة التالية: تبدأ بالفصل 6 من صفحة {first_learn}، لأن الفصول الجديدة تحتاج ذهنك وأنت في أفضل حالاتك، والفصول التي درستها للميد تأتي بعد الاختبار التجريبي الأول الذي يكشف أين تحتاج التركيز. حُذف كل ما يخص R والمختبر. رقم الصفحة في الزاوية العلوية اليمنى هو رقم الكتاب، وهو المستخدم في الخطة والفهرس. في برنامج الـ PDF افتح الإشارات المرجعية (Bookmarks) للتنقّل بين الفصول بضغطة.</ar>
</section>

<section style="--sec:var(--ink-1);--wash:var(--ink-1-wash)">
  <div class="sec-head"><span class="sec-num">01</span>
    <h2>The execution plan, hour by hour<span class="ar">الخطة التنفيذية ساعة بساعة</span></h2></div>
  <p>Blocks include the time to solve and check. A 10-minute break follows every block (30 minutes after a mock); lunch is at the first block after 13:00. If you start later, shift the clock but keep the <strong>order</strong>. The two mocks start at <strong>8:00 sharp</strong> because the final does.</p>
  {days}
  <h3>Day 5 · Tue 29 · exam morning</h3>
  <div class="tbl-wrap"><table class="plan"><thead><tr><th>Time</th><th>Do</th></tr></thead><tbody>
    <tr><td class="ck">6:00</td><td>Wake, breakfast, water. No new questions.</td></tr>
    <tr><td class="ck">6:30</td><td>Course mind map (p. {find(secs, "0", "Course")["first"]}) and Master Sheet (pp. {pr(find(secs, "N", "Master")["first"], find(secs, "N", "Master")["last"])}), 25 minutes, calmly.</td></tr>
    <tr><td class="ck">7:00</td><td>Check: calculator (fresh battery), pens, pencil, ID. Leave.</td></tr>
    <tr><td class="ck">7:40</td><td>At the hall. Read your error-log list once, then put it away.</td></tr>
  </tbody></table></div>
</section>

<section style="--sec:var(--ink-2);--wash:var(--ink-2-wash)">
  <div class="sec-head"><span class="sec-num">02</span>
    <h2>Contents with pages, time and day<span class="ar">الفهرس: الصفحات والوقت واليوم</span></h2></div>
  <div class="tbl-wrap"><table class="toc"><thead><tr><th></th><th>Item</th><th>Pages</th><th>Time</th><th>Day</th></tr></thead><tbody>{toc}</tbody></table></div>
</section>

<section style="--sec:var(--ink-3);--wash:var(--ink-3-wash)">
  <div class="sec-head"><span class="sec-num">03</span>
    <h2>Rules that protect the A+<span class="ar">قواعد تحمي الـ A+</span></h2></div>
  <h3>1 · How to work a chapter (the same four steps every time)</h3>
  <p><strong>① Mind map</strong> (2 min): see the whole chapter before the details. <strong>② Lessons</strong>: read each worked example, cover the solution, redo it alone. In a new chapter go slowly; in a chapter you studied for the midterm read faster and stop only where something is unclear. <strong>③ Summary</strong>: read the rules sheet and say each formula aloud with when to use it. <strong>④ Questions</strong>: solve, then check each answer at once; mark every miss with ✗ and the reason (formula, table, wording, arithmetic).</p>
  <h3>2 · How to sit a mock</h3>
  <p>Phone in another room, tables only, timer 3:00:00. Budget: <strong>MCQ 15 × 2 = 30 marks in 40 min</strong>, structured 70 marks in 120 min, 20 min to check. Mark it strictly with the answer file and fill its error table. Targets: <strong>Mock A ≥ 85</strong>, <strong>Mock B ≥ 90</strong>.</p>
  <h3>3 · If you fall behind (cut in this order)</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Cut first</th><th>Never cut</th></tr></thead><tbody>
    <tr><td>In Ch 1–5 and 7: the lesson text around examples you can already solve (read the worked examples only) · half of each Questions file in those chapters (odd numbers) · the Mixed Drill</td><td>Mock A and Mock B at 8:00 · the correction after each mock · every lesson of Ch 6, 8, 10 · the Ch 6 · 7 · 8 decision guide · every summary sheet</td></tr>
  </tbody></table></div>
  <ar t="الذكاء في المذاكرة">الدرجة العالية لا تأتي من قراءة كل شيء، بل من <b>تصحيح الأخطاء</b>. كل خطأ تكتبه في جدول الأخطاء وتفهم سببه هو درجة مضمونة في النهائي. إذا تأخرت فاحذف من العمود الأيسر فقط، ولا تلغِ أي اختبار تجريبي أبدًا. أهم سؤال في النهائي: <b>أي فصل وأي أداة؟</b> (z أم t، فترة ثقة أم اختبار فرضية، ذو حدين أم طبيعي) ولهذا وُضع دليل القرار 6-7-8 بعد الفصل 8 مباشرة.</ar>
  <h3>4 · Exam room</h3>
  <p>Write the formula, then substitute, then the answer with units and a sentence. State H₀/H₁ and the decision in words. Show the table value you used (z to 2 dp, t with d.f.). Leave a hard part, come back after the MCQs. Last 20 minutes: check every sign, every √n, every one- vs two-tail.</p>
</section>
"""
    css = """<style>
.plan td.ck,.plan th:first-child{width:9%;font-family:var(--mono);white-space:nowrap}
.plan td.num,.toc td.num{white-space:nowrap;text-align:right;font-family:var(--mono);font-size:.84rem}
.toc tr.ch td{background:var(--wash,var(--surface));border-top:2px solid var(--rule)}
.toc td{padding-top:2px;padding-bottom:2px}
.toc tr.grp td{font-family:var(--mono);font-size:.68rem;text-transform:uppercase;letter-spacing:.04em;color:var(--ink-1);padding-top:4px}
.toc .mode{font-family:var(--mono);font-size:.7rem;text-transform:uppercase;color:var(--ink-3);margin-left:6px}
.big3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin:8px 0}
.big3 > div{border:1px solid var(--rule);border-top:4px solid var(--sec);border-radius:4px;padding:8px 10px;background:var(--surface);break-inside:avoid}
.big3 h4{margin:0 0 4px;font-family:var(--mono);font-size:12px;color:var(--sec)} .big3 p{margin:0}
.c1{--sec:var(--ink-1)} .c2{--sec:var(--ink-2)} .c3{--sec:var(--ink-3)}
</style>"""
    chips = '<span class="chip"><strong>Ch 1 → 10</strong> complete</span><span class="chip"><strong>Map → lessons → rules → questions</strong></span><span class="chip"><strong>4-day</strong> timed plan</span><span class="chip"><strong>Final</strong> 29/12 · 8:00 · 45%</span>'
    doc = f"""{head("STAT 2101 Final Book")}{css}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Final exam</p>
  <div class="meta-strip">{chips}</div>
</header>
{markup(body, {})}
<footer>
  <p><strong>STAT 2101 Final Book.</strong> Built from Dr. Yasir's lecture slides and the chapter study sets. Every number was computed by code; normal areas match Table E (z to two decimals). No R or lab material.</p>
</footer>
</div>
"""
    i = doc.index('<div class="wrap">'); doc = doc[:i] + figs5.keep_case(doc[i:])
    p = HTML + "/00-Final-Book-Front.html"; open(p, "w", encoding="utf-8").write(doc)
    return p

def render_front(src, out):
    man = OUT + "/src/book/manifest.json"
    json.dump([dict(src=src, out=out, title="Final Book · plan and contents")], open(man, "w"), indent=1)
    subprocess.run(["node", R + "common/make-pdf.js", man], check=True, capture_output=True)
    return npages(out) if out not in NPAGES else len(PdfReader(out).pages)

def stamp(text_right, banner=None, W=595.28, H=841.89):
    buf = io.BytesIO(); cv = canvas.Canvas(buf, pagesize=(W, H))
    cv.setFont("Helvetica", 7); cv.setFillColor(HexColor("#78828f")); cv.drawRightString(W - 18, H - 13, text_right)
    if banner:
        cv.setFillColor(HexColor("#1f4e79")); cv.roundRect(18, H - 20, cv.stringWidth(banner, "Helvetica-Bold", 8) + 14, 13, 3, fill=1, stroke=0)
        cv.setFillColor(HexColor("#ffffff")); cv.setFont("Helvetica-Bold", 8); cv.drawString(25, H - 16.2, banner)
    cv.save(); buf.seek(0); return PdfReader(buf).pages[0]

def build_book():
    front_pdf = HERE + "/front.pdf"
    n = 3
    for _ in range(4):                      # converge: front-page count feeds the page numbers it prints
        secs, total = layout(n)
        m = render_front(front_html(secs, total, n), front_pdf)
        if m == n: break
        n = m
    secs, total = layout(n)
    w = PdfWriter()
    for pg in PdfReader(front_pdf).pages: w.add_page(pg)
    w.add_outline_item("00 · Plan and contents", 0)
    mm = PdfReader(plan.MM)
    for s in secs:
        parent = w.add_outline_item(s["title"] + (f"  ·  {hm(s['mins'])}" if s["mins"] else ""), s["first"] - 1)
        dset = sorted({i["day"] for i in s["items"] if i["day"]})
        for i in s["items"]:
            src = [mm.pages[i["page"]]] if i["page"] is not None else PdfReader(i["path"]).pages
            for k, pg in enumerate(src):
                bp = len(w.pages) + 1
                banner = None
                if i["label"] == "MM" and k == 0:
                    days = " + ".join(f"Day {d} {plan.DAYS[d]}" for d in dset)
                    banner = f"CHAPTER {s['key']}  ·  {s['mode'].upper()}  ·  {days}  ·  {hm(s['mins'])}"
                W, H = float(pg.mediabox.width), float(pg.mediabox.height)
                w.add_page(pg); w.pages[-1].merge_page(stamp(f"STAT 2101 Final Book  ·  p. {bp} / {total}", banner, W, H)); w.pages[-1].compress_content_streams(level=9)
            if i["label"] != "MM":
                w.add_outline_item(i["label"], i["first"] - 1, parent=parent)
    w.add_metadata({"/Title": "STAT 2101 Final Book: Chapters 1–10, timed plan, mocks, tables"})
    w.compress_identical_objects(); w.write(BOOK_PDF)
    print(BOOK_PDF, len(w.pages), "pages", os.path.getsize(BOOK_PDF) // 1024, "KB")
    assert len(w.pages) == total, (len(w.pages), total)
    json.dump([{k: v for k, v in s.items() if k != "items"} | {"items": [{k2: v2 for k2, v2 in i.items() if k2 != "path"} for i in s["items"]]} for s in secs],
              open(HERE + "/layout.json", "w"), indent=1)

if __name__ == "__main__":
    chapter_files()
    build_book()
