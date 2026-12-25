"""Remove all R / lab-quiz content from generated HTML pages (in place). Usage: python3 strip_r.py file.html ..."""
import re, sys
from bs4 import BeautifulSoup, Tag
HEAD = re.compile(r"(\bR\b.*\b[Ll]ab\b)|(^\s*\d+\s*·\s*R\b)|(Part E · R\b)|(\bin R\b)|(^\s*R\s*(\(|$))|(R across the course)")
LEVEL = {"h2": 2, "h3": 3, "h4": 4}
def clean(path):
    s = open(path, encoding="utf-8").read(); soup = BeautifulSoup(s, "html.parser"); n = 0
    for pre in soup.select("pre.rout"): pre.decompose(); n += 1
    for box in soup.find_all("div", class_=lambda c: c and any(x.startswith("box") for x in c.split() if x)):
        h = box.find(["h2", "h3"])
        if h and HEAD.search(h.get_text(" ", strip=True)): box.decompose(); n += 1
    for h in list(soup.find_all(["h2", "h3", "h4"])):
        if h.decomposed if hasattr(h, "decomposed") else False: continue
        t = h.get_text(" ", strip=True)
        if not HEAD.search(t) or h.find_parent(class_="sec-head"): continue
        lv = LEVEL[h.name]; sib = h.next_sibling; kill = [h]
        while sib is not None:
            if isinstance(sib, Tag) and sib.name in LEVEL and LEVEL[sib.name] <= lv: break
            if isinstance(sib, Tag) and sib.name == "footer": break
            kill.append(sib); sib = sib.next_sibling
        for k in kill: k.extract()
        n += 1
    for chip in soup.select("span.chip"):
        if re.search(r"\bLab\b|^R\b|\bR\b Lab|Lab Quiz", chip.get_text(" ", strip=True)): chip.decompose(); n += 1
    for li in soup.find_all(["li", "td"]):
        if re.search(r"RStudio|Get started with R", li.get_text(" ", strip=True)) and li.name == "li": li.decompose(); n += 1
    for table in soup.find_all("table"):
        head = table.find("tr")
        if not head: continue
        cells = head.find_all(["th", "td"])
        idx = [i for i, c in enumerate(cells) if c.get_text(strip=True) in ("Lab (R)", "Lab")]
        for i in sorted(idx, reverse=True):
            for tr in table.find_all("tr"):
                cs = tr.find_all(["th", "td"], recursive=False)
                if len(cs) > i: cs[i].decompose()
            n += 1
        for tr in table.find_all("tr"):
            cs = tr.find_all(["th", "td"], recursive=False)
            if cs and cs[0].get_text(strip=True) == "R": tr.decompose(); n += 1
    for t in soup.find_all(string=re.compile(r" and the R output questions in Part E")):
        t.replace_with(t.replace(" and the R output questions in Part E", "")); n += 1
    open(path, "w", encoding="utf-8").write(str(soup)); return n
if __name__ == "__main__":
    for p in sys.argv[1:]: print(clean(p), p)
