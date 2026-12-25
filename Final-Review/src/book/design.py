"""Designed cover and chapter-divider pages (full-bleed A4, Fraunces + Inter + Tajawal)."""
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,800;9..144,900'
         '&family=Inter:wght@400;500;600;700;800&family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">')

PAL = {   # file n -> (deep, bright, soft wash)
 1: ("#0f766e", "#14b8a6", "#e6f6f4"), 2: ("#4338ca", "#8b5cf6", "#eeecfb"), 3: ("#c2410c", "#f59e0b", "#fdf1e6"),
 4: ("#1d4ed8", "#0ea5e9", "#e8f1fd"), 5: ("#be123c", "#fb7185", "#fdecef"), 6: ("#0f172a", "#475569", "#eef1f5"),
 7: ("#15803d", "#22c55e", "#e8f6ec"), 0: ("#111827", "#6d28d9", "#f1effa")}

BLURB = {
 "1": ("Statistics vocabulary, types of data, levels of measurement, sampling methods.", "لغة الإحصاء: أنواع البيانات ومستويات القياس وطرق المعاينة"),
 "2": ("Frequency tables, class width and boundaries, histograms, polygons, ogives, other graphs.", "تنظيم البيانات في جداول تكرارية ورسمها"),
 "3": ("Mean, median, mode · range, variance, standard deviation · z-scores, percentiles, quartiles, boxplots.", "وصف البيانات: النزعة المركزية والتشتت والموقع"),
 "4": ("Sample spaces · addition and multiplication rules · conditional probability · permutations and combinations.", "الاحتمالات وقواعد العد"),
 "5": ("Probability distributions · mean, variance, expectation · the binomial distribution.", "التوزيعات الاحتمالية المنفصلة وذات الحدين"),
 "6": ("The normal curve and Table E · applications · central limit theorem · normal approximation to the binomial.", "التوزيع الطبيعي ونظرية النهاية المركزية"),
 "7": ("Confidence intervals for a mean (σ known, σ unknown) and a proportion · sample size.", "فترات الثقة وحجم العينة"),
 "8": ("Steps of a hypothesis test · z and t tests for a mean · z test for a proportion.", "اختبار الفرضيات"),
 "10": ("Scatter plots · correlation coefficient r and its t test · regression line y′ = a + bx and r².", "الارتباط والانحدار"),
 "G": ("Which chapter, which tool: z vs t, interval vs test, writing H₀ and H₁ from the words of a question.", "دليل الربط والتفريق بين الفصول 6 و 7 و 8"),
 "PB": ("Every probability question type in Chapters 4–6, with a decision tree and solved models.", "ملف الاحتمالات: كل أنواع الأسئلة وطريقة حلها"),
}
QUOTE = {
 1: "ابدأ بالأحدث وذهنك في أفضل حالاته. كل درس تنهيه خطوة أقرب إلى الـ A+.",
 2: "قلب المنهج: هنا تتعلم متى تستخدم z ومتى t، ومتى فترة ثقة ومتى اختبار. أتقنه تضمن أكبر جزء من الدرجة.",
 3: "الاحتمالات أساس ما بعدها. حل بيدك ولا تكتفِ بالقراءة.",
 4: "فصول تعرفها من الميد: مراجعة سريعة وذكية، وتوقف فقط عند ما نسيته.",
 5: "هنا يجتمع المنهج كله في صفحات قليلة. اقرأها بهدوء، وطبّق النصائح في القاعة.",
 6: "اختبر نفسك كأنه النهائي: 3 ساعات، الجداول فقط، بدون هاتف.",
 7: "التصحيح هو المذاكرة الحقيقية: كل خطأ تفهمه درجة مضمونة في النهائي.",
 0: "خطة واضحة، وترتيب ذكي، وتصحيح لكل خطأ. هذا هو الطريق إلى الـ A+.",
}
AR_TITLE = {1: "الفصل العاشر: الارتباط والانحدار", 2: "الفصول 6 و 7 و 8 مع ملف الربط بينها", 3: "الفصلان 4 و 5 مع ملف الاحتمالات",
            4: "الفصول 1 و 2 و 3", 5: "ملف المراجعة: الخرائط الذهنية والـ Master Sheet والقوانين ونصائح الـ A+",
            6: "ملف الاختبارات النهائية", 7: "ملف الإجابات"}

CSS = """<style>
@page{size:A4;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;padding:0;background:#fbf8f1}
body{font-family:Inter,system-ui,sans-serif;color:#1f2937}
.pg{width:210mm;height:297mm;overflow:hidden;position:relative;page-break-after:always;background:#fbf8f1}
.ar{font-family:Tajawal,sans-serif;direction:rtl}
.hero{position:relative;height:122mm;padding:16mm 16mm 0;color:#fff;background:linear-gradient(135deg,var(--a) 0%,var(--b) 100%);overflow:hidden}
.hero:before,.hero:after{content:"";position:absolute;border-radius:50%;background:rgba(255,255,255,.10)}
.hero:before{width:150mm;height:150mm;right:-55mm;top:-70mm}
.hero:after{width:90mm;height:90mm;right:28mm;bottom:-55mm;background:rgba(255,255,255,.07)}
.eyebrow{font-size:9pt;letter-spacing:.18em;text-transform:uppercase;font-weight:600;opacity:.9}
.num{font-family:Fraunces,serif;font-weight:900;font-size:96pt;line-height:.9;margin-top:9mm;letter-spacing:-.02em}
.num small{font-family:Inter;font-size:11pt;font-weight:600;letter-spacing:.2em;opacity:.85;display:block;margin-bottom:2mm}
h1{font-family:Fraunces,serif;font-weight:800;font-size:30pt;line-height:1.08;margin:5mm 0 3mm;max-width:165mm}
.hero .ar{font-size:15pt;font-weight:700;opacity:.95;text-align:right;position:absolute;left:16mm;right:16mm;bottom:12mm}
.body{padding:10mm 16mm 0}
.chips{display:flex;gap:3mm;flex-wrap:wrap;margin-bottom:7mm}
.chip{border-radius:20mm;padding:2mm 4.5mm;font-size:9.5pt;font-weight:600;background:var(--w);color:var(--a)}
.chip b{font-weight:800}
.parts{width:100%;border-collapse:separate;border-spacing:0 2.2mm}
.parts td{background:var(--w);padding:3.2mm 4mm;font-size:10pt;vertical-align:middle}
.parts td:first-child{border-radius:3mm 0 0 3mm;width:15mm;font-family:Fraunces,serif;font-weight:800;font-size:16pt;color:var(--a);text-align:center}
.parts td:last-child{border-radius:0 3mm 3mm 0;text-align:right;white-space:nowrap;font-size:9pt;color:#4b5563}
.parts .t{font-weight:700;font-size:10.5pt;color:#111827}
.parts .s{font-size:8.5pt;color:#6b7280;margin-top:.6mm}
.ticks{margin-top:1.4mm;font-size:8pt;color:var(--a);font-weight:600;letter-spacing:.02em}
.ticks span{margin-right:3.5mm;white-space:nowrap}
.ticks span:before{content:"";display:inline-block;width:2.6mm;height:2.6mm;border:1.3px solid var(--a);border-radius:.7mm;margin-right:1.2mm;vertical-align:-.3mm}
.quote{margin-top:6mm;border-radius:4mm;padding:5mm 6mm;background:linear-gradient(135deg,var(--w),#fff);border:1px solid var(--w);font-size:13pt;line-height:1.75;color:#111827;text-align:right;font-weight:500}
.quote:before{content:"\\201D";font-family:Fraunces;font-size:34pt;color:var(--b);float:left;line-height:.8;margin-right:3mm}
.dots{position:absolute;left:16mm;right:16mm;bottom:11mm;display:flex;align-items:center;gap:2.2mm;font-size:8pt;color:#6b7280}
.dots i{display:inline-block;width:7mm;height:2mm;border-radius:2mm;background:#e5e7eb}
.dots i.on{background:var(--a)} .dots i.done{background:var(--b);opacity:.45}
.dots span{margin-left:auto;letter-spacing:.12em;text-transform:uppercase}
/* divider */
.side{position:absolute;left:0;top:0;bottom:0;width:58mm;background:linear-gradient(180deg,var(--a),var(--b));color:#fff;padding:16mm 8mm}
.side .big{font-family:Fraunces,serif;font-weight:900;font-size:88pt;line-height:.85;letter-spacing:-.03em}
.side .lbl{font-size:9pt;letter-spacing:.2em;text-transform:uppercase;font-weight:700;opacity:.9;margin-bottom:3mm}
.side .meta{position:absolute;left:8mm;right:8mm;bottom:16mm;font-size:9pt;line-height:1.7}
.side .meta b{display:block;font-size:15pt;font-family:Fraunces,serif}
.main{margin-left:58mm;padding:26mm 14mm 0 12mm}
.main h2{font-family:Fraunces,serif;font-weight:800;font-size:27pt;line-height:1.1;margin:0 0 3mm;color:#111827}
.main .ar.t{font-size:16pt;font-weight:700;color:var(--a);margin-bottom:5mm}
.main .bl{font-size:12pt;line-height:1.6;color:#374151;margin-bottom:8mm;border-left:3px solid var(--b);padding-left:4mm}
.steps{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.step{border-radius:4mm;padding:6mm;background:var(--w);position:relative;min-height:58mm}
.step .n{font-family:Fraunces,serif;font-weight:900;font-size:34pt;color:var(--a);line-height:1}
.step .h{font-weight:800;font-size:13.5pt;margin:3mm 0 1.5mm;color:#111827}
.step .p{font-size:10.5pt;color:#4b5563;line-height:1.5}
.step .box{position:absolute;right:5mm;top:5mm;width:6mm;height:6mm;border:1.6px solid var(--a);border-radius:1.4mm;background:#fff}
.step .ar{font-size:11.5pt;color:var(--a);font-weight:700;margin-top:3mm}
.tip{margin-top:9mm;border-radius:4mm;background:#111827;color:#fff;padding:7mm 7mm;font-size:13.5pt;line-height:1.7;text-align:right}
.tip b{color:var(--b)}
</style>"""

def esc(s): return s

def cover(n, title, short, total_files, parts, pages, mins, days, eyebrow="STAT 2101 · Final exam · Tue 29/12 · 8:00"):
    a, b, w = PAL[n]
    rows = ""
    for p in parts:
        ticks = "".join(f"<span>{x}</span>" for x in p.get("ticks", []))
        rows += (f'<tr><td>{p["badge"]}</td><td><div class="t">{p["title"]}</div><div class="s">{p["sub"]}</div>'
                 + (f'<div class="ticks">{ticks}</div>' if ticks else "") + f'</td><td>{p["right"]}</td></tr>')
    dots = "".join(f'<i class="{"on" if k == n else ("done" if k < n else "")}"></i>' for k in range(1, total_files + 1)) if n else ""
    numtxt = f"<small>FILE {n} OF {total_files}</small>{n:02d}" if n else "<small>THE COMPLETE BOOK</small>A+"
    return f"""<div class="pg" style="--a:{a};--b:{b};--w:{w}">
 <div class="hero"><div class="eyebrow">{eyebrow}</div><div class="num">{numtxt}</div><h1>{title}</h1>
  <div class="ar">{AR_TITLE.get(n, "الكتاب النهائي الكامل بترتيب خطتك")}</div></div>
 <div class="body">
  <div class="chips"><span class="chip"><b>{pages}</b> pages</span><span class="chip"><b>{mins}</b> planned</span><span class="chip">{days}</span></div>
  <table class="parts">{rows}</table>
  <div class="quote ar">{QUOTE.get(n, QUOTE[0])}</div>
 </div>
 <div class="dots">{dots}<span>{short} · A+ plan</span></div>
</div>"""

def divider(n, key, title, mode, steps, mins, days, ar_tip):
    a, b, w = PAL[n]
    en, ar = BLURB[key]
    big = key if key.isdigit() else ("6·7·8" if key == "G" else "P")
    big_html = f'<div class="big" style="font-size:{88 if len(big) <= 2 else 44}pt">{big}</div>'
    cards = ""
    for i, (h, p_txt, ar_txt) in enumerate(steps, 1):
        cards += f'<div class="step"><div class="box"></div><div class="n">{i}</div><div class="h">{h}</div><div class="p">{p_txt}</div><div class="ar">{ar_txt}</div></div>'
    lbl = "Chapter" if key.isdigit() else "Linking file"
    return f"""<div class="pg" style="--a:{a};--b:{b};--w:{w}">
 <div class="side"><div class="lbl">{lbl}</div>{big_html}
  <div class="meta"><b>{mins}</b>planned<br>{days}<br>{mode}</div></div>
 <div class="main"><h2>{title}</h2><div class="ar t">{ar}</div><div class="bl">{en}</div>
  <div class="steps">{cards}</div>
  <div class="tip ar">{ar_tip}</div></div>
</div>"""

def page_doc(pages_html):
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}{CSS}</head><body>{"".join(pages_html)}</body></html>'

# fonts for the plan/tips pages built with ch3lib.head()
PLAN_CSS = FONTS + """<style>
:root{--display:'Fraunces',Georgia,serif;--body:'Inter',system-ui,sans-serif;--arabic:'Tajawal',sans-serif}
body{font-family:var(--body)}
.sec-head h2,h1,h2{font-family:var(--display)!important;font-weight:800!important;letter-spacing:-.01em}
.ar,.ar-note,[dir=rtl]{font-family:var(--arabic)!important}
.ar-note{font-size:1.02rem;line-height:1.9}
h3{font-family:var(--body)!important;font-weight:700!important}
thead th{letter-spacing:.06em}
</style>"""

# ---------- one-page study tracker ----------
TCSS = """<style>
.trk{padding:11mm 11mm 0}
.trk .top{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:3px solid #6d28d9;padding-bottom:4mm;margin-bottom:5mm}
.trk h1{font-family:Fraunces,serif;font-weight:800;font-size:25pt;margin:0;color:#1f2533;line-height:1}
.trk .top .ar{font-size:13pt;font-weight:700;color:#6d28d9}
.trk .eyebrow{font-size:8pt;letter-spacing:.18em;text-transform:uppercase;font-weight:700;color:#6d28d9;margin-bottom:2mm}
.trk .how{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-bottom:4mm}
.trk .how div{background:#fffdf8;border:1px solid #e6e1d5;border-radius:3mm;padding:2mm 3mm;font-size:8pt;line-height:1.45;color:#3b4252}
.trk .how b{display:block;font-family:Fraunces,serif;font-size:11pt;color:#6d28d9;margin-bottom:.6mm}
.trk .how .ar{display:block;font-size:8.6pt;color:#6b5a8e;margin-top:.8mm;text-align:right}
.trk .cols{display:grid;grid-template-columns:1fr 1fr;gap:4mm;align-items:start}
.trk .day{border-radius:3.5mm;border:1px solid #e6e1d5;background:#fffdf8;margin-bottom:3.5mm;overflow:hidden}
.trk .dh{display:flex;justify-content:space-between;align-items:center;padding:1.8mm 3mm;background:var(--w);border-bottom:1px solid #e6e1d5}
.trk .dh b{font-family:Fraunces,serif;font-size:12pt;color:var(--a)} .trk .dh span{font-size:8pt;font-weight:600;color:var(--a)}
.trk .r{display:flex;align-items:center;gap:1.8mm;padding:1.15mm 3mm;border-top:1px solid #f0ece2;font-size:7.7pt;color:#2b3140}
.trk .r:first-of-type{border-top:0}
.trk .r i{flex:none;width:3.6mm;height:3.6mm;border:1.4px solid var(--a);border-radius:1mm;background:#fff}
.trk .r .t{flex:1;line-height:1.3}
.trk .r .m{flex:none;font-family:'JetBrains Mono',monospace;font-size:6.9pt;color:#7d8799;width:9mm;text-align:right}
.trk .r .p{flex:none;font-family:'JetBrains Mono',monospace;font-size:6.9pt;color:var(--a);font-weight:600;width:19mm;text-align:right}
.trk .r.opt{color:#8a92a0;font-style:italic}
.trk .exp .r .p{width:19mm}
.trk .note{font-size:8pt;color:#3b4252;line-height:1.55;padding:2.4mm 3.4mm;text-align:right}
.trk .foot{position:absolute;left:13mm;right:13mm;bottom:9mm;display:flex;justify-content:space-between;font-size:8pt;color:#7d8799}
</style>"""
DAYCOL = {1: ("#0f766e", "#e3f3ef"), 2: ("#4338ca", "#ebeafb"), 3: ("#c2410c", "#fbeee2"), 4: ("#be123c", "#fbe9ed")}

def tracker(days, express, book):
    def day_html(d):
        a, w = DAYCOL[d["n"]]
        rows = "".join(f'<div class="r{" opt" if o else ""}"><i></i><span class="t">{b}</span><span class="m">{m}</span><span class="p">{p}</span></div>'
                       for b, m, p, o in d["rows"])
        return f'<div class="day" style="--a:{a};--w:{w}"><div class="dh"><b>{d["title"]}</b><span>{d["mins"]}</span></div>{rows}</div>'
    d = {x["n"]: x for x in days}
    exp_rows = "".join(f'<div class="r"><i></i><span class="t">{t}</span><span class="m">{m}</span><span class="p">{p}</span></div>' for t, m, p in express)
    exp = (f'<div class="day exp" style="--a:#6d28d9;--w:#efe9fb"><div class="dh"><b>Express path</b><span>if you fall behind</span></div>{exp_rows}'
           '<div class="note ar">متأخر عن الخطة؟ لا تقفز فصلًا كاملًا: خذ ورقة القوانين ثم الأسئلة وصحّحها. هذا يغطي أغلب درجات الفصل في ثلث الوقت.</div></div>')
    where = "book pages" if book else "file · pages"
    return f"""<div class="pg">{TCSS}<div class="trk">
 <div class="top"><div><div class="eyebrow">STAT 2101 · Fri 25 → Tue 29 · 8:00</div><h1>Study tracker</h1></div><div class="ar">تتبّع مذاكرتك: علّم كل مربع عند الإنهاء</div></div>
 <div class="how">
  <div><b>1 · Try first</b>Cover the solution, solve the example yourself, then compare.<span class="ar">حل أولًا ثم قارن</span></div>
  <div><b>2 · Mark at once</b>Write the reason for every mistake in your error list.<span class="ar">اكتب سبب كل خطأ</span></div>
  <div><b>3 · Break</b>10 minutes after every block: stand up, water, no phone.<span class="ar">استراحة 10 دقائق بلا هاتف</span></div>
 </div>
 <div class="cols"><div>{day_html(d[1])}{day_html(d[2])}{exp}</div><div>{day_html(d[3])}{day_html(d[4])}</div></div>
 <div class="foot"><span>Right column of each row: {where}</span><span>Goal: A+</span></div>
</div></div>"""
