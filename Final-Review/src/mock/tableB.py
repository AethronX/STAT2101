"""Table B: binomial probabilities P(X = x) = nCx p^x q^(n-x), n = 2..20 (Bluman layout)."""
import json, sys
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import head, binom
PS = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]
def cell(v): return "0+" if v < 0.0005 else f"{v:.3f}"[1:] if v < 1 else "1.000"
rows = []
for n in range(2, 21):
    for x in range(n + 1):
        cls = ' class="first"' if x == 0 else ""
        rows.append(f"<tr{cls}><td class='n'>{n if x == 0 else ''}</td><td class='x'>{x}</td>" + "".join(f"<td>{cell(binom(n, x, p))}</td>" for p in PS) + "</tr>")
CSS = """<style>body{font-size:10.4px}h1{font-family:var(--display);font-size:18px;margin:0 0 2px}.sub{color:var(--fg-soft);margin:0 0 6px;font-size:11px}
table.tb{border-collapse:collapse;width:100%;font-family:var(--mono);font-variant-numeric:tabular-nums}
table.tb th,table.tb td{padding:0 5px;line-height:1.35;text-align:right;border-bottom:1px solid #eee}
table.tb thead th{background:var(--fg);color:#fff;position:sticky;top:0;text-transform:none;letter-spacing:0;font-size:10.4px}
table.tb thead{display:table-header-group}table.tb tr{break-inside:avoid}
table.tb tr.first td{border-top:1.5px solid var(--fg)}td.n{font-weight:700;color:var(--accent)}td.x{font-weight:600}
table.tb td:nth-child(8){background:var(--ink-1-wash)}
.ar-box{font-family:var(--arabic);direction:rtl;text-align:right;border:1px solid var(--rule);border-radius:4px;padding:6px 10px;margin:4px 0 8px;background:var(--surface);font-size:11.5px}</style>"""
body = f"""<h1>Table B · The Binomial Distribution</h1><p class="sub">P(X = x) = ₙCₓ pˣ q<sup>n−x</sup> · n = 2 to 20 · three decimals (leading 0 omitted, as in the textbook) · 0+ means less than 0.0005 · every value computed exactly</p>
<div class="ar-box">ابحث عن صف n ثم قيمة x، واقرأ تحت عمود p. لـ «على الأقل» أو «على الأكثر» اجمع الخانات. مثال: n = 5، p = 0.3، x = 0 ← 0.168 (القيمة الدقيقة 0.1681). إذا لم تكن p في الجدول (مثل 0.35) استخدم القانون مباشرة.</div>
<table class="tb"><thead><tr><th>n</th><th>x</th>{''.join(f'<th>{p:g}</th>' for p in PS)}</tr></thead><tbody>{''.join(rows)}</tbody></table>"""
src = "/home/user/STAT2101/Final-Review/html/09-Table-B-Binomial.html"
open(src, "w", encoding="utf-8").write(head("Table B Binomial") + CSS + f'<div class="wrap"><div class="paper">{body}</div></div>')
json.dump([dict(src=src, out="/home/user/STAT2101/Final-Review/STAT2101-Final-09-Table-B-Binomial.pdf", title="Table B Binomial Distribution")], open("manifestT.json", "w"))
