"""Builds a one-page CV and a cover letter as PDFs in a fixed house style.

House style (see references/lezioni.md section 6):
- A4, Arial (Liberation Sans as a metric-identical fallback), one column.
- Margins 1.5 cm left/right, about 1.25 cm top and bottom.
- CV: every line 8.4 pt, leading about 9.8 pt.
- Header: name in bold capitals, centred; thin rule; centred contact line
  "phone | email | LinkedIn" with email and LinkedIn as blue underlined links.
- Summary paragraph straight under the header, justified, no heading.
- Section headings in bold capitals with a full-width rule under them:
  EDUCATION, EXPERIENCE, ACTIVITIES & VOLUNTEERING, CERTIFICATIONS, SKILLS & INTERESTS.
- Each entry: line 1 organisation in bold (left) and city, country (right);
  line 2 degree or role in italics (left) and "Month YYYY – Month YYYY" (right);
  then "•" bullets, left-aligned (only the summary is justified).
- Specialisations after a comma, never in parentheses:
  "MSc in Economics and Business Administration, Sales Management".
- The CV must fit on one page: the script refuses to finish otherwise.

Usage: python3 build_pdf.py cv content.json out.pdf
       python3 build_pdf.py letter content.json out.pdf
"""
import json
import os
import sys

from reportlab.lib.colors import HexColor, black
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (Flowable, HRFlowable, ListFlowable, ListItem,
                                Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

FONT_DIRS = ["/usr/share/fonts/truetype/msttcorefonts/", "/usr/share/fonts/truetype/liberation/",
             "/Library/Fonts/", "C:/Windows/Fonts/"]
CANDIDATES = {
    "regular": ["Arial.ttf", "arial.ttf", "LiberationSans-Regular.ttf"],
    "bold": ["Arial_Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "LiberationSans-Bold.ttf"],
    "italic": ["Arial_Italic.ttf", "ariali.ttf", "Arial Italic.ttf", "LiberationSans-Italic.ttf"],
    "bolditalic": ["Arial_Bold_Italic.ttf", "arialbi.ttf", "Arial Bold Italic.ttf",
                   "LiberationSans-BoldItalic.ttf"],
}


def _find(names):
    for d in FONT_DIRS:
        for n in names:
            if os.path.exists(os.path.join(d, n)):
                return os.path.join(d, n)
    raise SystemExit(f"Font not found: {names}")


for key, ps in [("regular", "CV"), ("bold", "CV-Bold"), ("italic", "CV-Italic"),
                ("bolditalic", "CV-BoldItalic")]:
    pdfmetrics.registerFont(TTFont(ps, _find(CANDIDATES[key])))
addMapping("CV", 0, 0, "CV")
addMapping("CV", 1, 0, "CV-Bold")
addMapping("CV", 0, 1, "CV-Italic")
addMapping("CV", 1, 1, "CV-BoldItalic")

LINK = HexColor("#1155CC")
MARGIN_X = 1.5 * cm
PAGE_W, PAGE_H = A4
TEXT_W = PAGE_W - 2 * MARGIN_X


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rich(t):
    """Escape text but keep **bold** markers as <b>."""
    t = esc(t)
    parts = t.split("**")
    return "".join(f"<b>{p}</b>" if i % 2 else p for i, p in enumerate(parts))


def styles(size):
    lead = size * 1.17
    return {
        "name": ParagraphStyle("name", fontName="CV-Bold", fontSize=size, leading=lead, alignment=TA_CENTER),
        "contact": ParagraphStyle("contact", fontName="CV", fontSize=size, leading=lead, alignment=TA_CENTER),
        "summary": ParagraphStyle("summary", fontName="CV", fontSize=size, leading=lead, alignment=TA_JUSTIFY),
        "head": ParagraphStyle("head", fontName="CV-Bold", fontSize=size, leading=lead),
        "left_b": ParagraphStyle("lb", fontName="CV-Bold", fontSize=size, leading=lead),
        "left_i": ParagraphStyle("li", fontName="CV-Italic", fontSize=size, leading=lead),
        "right": ParagraphStyle("r", fontName="CV", fontSize=size, leading=lead, alignment=2),
        "bullet": ParagraphStyle("b", fontName="CV", fontSize=size, leading=lead),
        "body": ParagraphStyle("body", fontName="CV", fontSize=size, leading=lead),
    }


def header(c, S):
    phone, email, linkedin = c["phone"], c["email"], c["linkedin"]
    url = linkedin if linkedin.startswith("http") else "https://" + linkedin
    return [
        Paragraph(esc(c["name"].upper()), S["name"]),
        Spacer(1, 1),
        HRFlowable(width="100%", thickness=0.48, color=black, spaceBefore=0, spaceAfter=2.5),
        Paragraph(f"{esc(phone)} | <link href='mailto:{email}'><u><font color='#1155CC'>{esc(email)}</font></u></link>"
                  f" | <link href='{url}'><u><font color='#1155CC'>{esc(linkedin)}</font></u></link>", S["contact"]),
        Spacer(1, 2),
    ]


def section(title, S):
    return [Spacer(1, 4), Paragraph(esc(title.upper()), S["head"]),
            HRFlowable(width="100%", thickness=0.72, color=black, spaceBefore=0.5, spaceAfter=2.5)]


def two_col(left, right, sl, sr):
    t = Table([[Paragraph(left, sl), Paragraph(right, sr)]], colWidths=[TEXT_W * 0.7, TEXT_W * 0.3])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t


def bullets(items, S, size):
    return ListFlowable([ListItem(Paragraph(rich(t), S["bullet"]), value="•") for t in items],
                        bulletType="bullet", start="•", leftIndent=20.5, bulletIndent=6.5,
                        bulletFontName="CV", bulletFontSize=size)


def entry(e, S, size, first):
    out = [] if first else [Spacer(1, 3)]
    out.append(two_col(esc(e["org"]), esc(e.get("place", "")), S["left_b"], S["right"]))
    if e.get("role") or e.get("dates"):
        out.append(two_col(esc(e.get("role", "")), esc(e.get("dates", "")), S["left_i"], S["right"]))
    if e.get("bullets"):
        out.append(bullets(e["bullets"], S, size))
    return out


def build_cv(data, path):
    size = data.get("font_size", 8.4)
    S = styles(size)
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=MARGIN_X - 6, rightMargin=MARGIN_X - 6,
                            topMargin=1.25 * cm - 6, bottomMargin=1.1 * cm - 6,
                            title=data.get("title", "CV"), author=data["contact"]["name"])
    st = header(data["contact"], S)
    st.append(Paragraph(rich(data["summary"]), S["summary"]))
    for sec in data["sections"]:
        st += section(sec["title"], S)
        if "entries" in sec:
            for i, e in enumerate(sec["entries"]):
                st += entry(e, S, size, i == 0)
        if "bullets" in sec:
            st.append(Spacer(1, 1.5))
            st.append(bullets(sec["bullets"], S, size))
    doc.build(st)
    from pypdf import PdfReader
    n = len(PdfReader(path).pages)
    if n != 1:
        raise SystemExit(f"CV is {n} pages: cut content (never shrink the font) until it fits on one page.")


def build_letter(data, path):
    S = styles(data.get("header_size", 8.4))
    size = data.get("font_size", 10.5)
    body = ParagraphStyle("lb", fontName="CV", fontSize=size, leading=size * 1.35,
                          spaceAfter=size * 0.75, alignment=TA_JUSTIFY)
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=MARGIN_X * 1.4 - 6, rightMargin=MARGIN_X * 1.4 - 6,
                            topMargin=1.25 * cm, bottomMargin=1.5 * cm,
                            title=data.get("title", "Cover letter"), author=data["contact"]["name"])
    global TEXT_W
    TEXT_W = PAGE_W - 2 * MARGIN_X * 1.4
    st = header(data["contact"], S)
    st.append(Spacer(1, 14))
    for block in data["top"]:
        st.append(Paragraph(rich(block).replace("\n", "<br/>"), body))
    for p in data["paragraphs"]:
        st.append(Paragraph(rich(p).replace("\n", "<br/>"), body))
    doc.build(st)


if __name__ == "__main__":
    kind, src, out = sys.argv[1:4]
    data = json.load(open(src, encoding="utf-8"))
    (build_cv if kind == "cv" else build_letter)(data, out)
    print("ok", out)
