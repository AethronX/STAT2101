"""Render with the fresh theme (restyle.js), then lay warm paper under every page so the margins match.
python3 restyle.py jobs.json"""
import sys, json, io, subprocess, os
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
PAPER = (0xfb / 255, 0xf8 / 255, 0xf1 / 255)
HERE = os.path.dirname(os.path.abspath(__file__))
def bg(W, H):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, H)); c.setFillColorRGB(*PAPER); c.rect(0, 0, W, H, stroke=0, fill=1); c.save()
    b.seek(0); return PdfReader(b).pages[0]
def paper(path):
    r = PdfReader(path); w = PdfWriter()
    for pg in r.pages:
        W, H = float(pg.mediabox.width), float(pg.mediabox.height)
        new = w.add_page(bg(W, H)); new.merge_page(pg); new.compress_content_streams(level=9)
    w.compress_identical_objects(); w.write(path)
if __name__ == "__main__":
    out = subprocess.run(["node", os.path.join(HERE, "restyle.js"), sys.argv[1]], check=True, capture_output=True, text=True).stdout
    sys.stdout.write(out)
    for j in json.load(open(sys.argv[1])): paper(j["out"])
