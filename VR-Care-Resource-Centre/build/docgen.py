"""Document engine for the VR Care Resource Centre.

One spec -> PDF (reportlab) and DOCX (python-docx). Registers/checklists -> XLSX (openpyxl).
Spec = {"id","title","formno","orient": "P"|"L", "blocks": [...]}.

Block types
  ("h", "Section heading")                       shaded section bar
  ("sub", "Sub-heading")                         bold line
  ("p", "Paragraph text")                        body text
  ("note", "Small italic note")
  ("bul", ["item", ...])                         bullets
  ("num", ["item", ...])                         numbered statements
  ("f", ["Label", "Label", ...])                 row of fill-in fields (1-4 per row)
  ("ta", "Label", lines)                         labelled free-text box
  ("chk", "Label", ["Opt", ...])                 label followed by tick boxes
  ("tbl", [cols], nrows)                         blank grid; optional 4th item: list of col widths (relative)
  ("rows", [cols], [[cell,...],...])             table with pre-filled rows, optional 4th item: widths
  ("cl", [items], ["Yes","No","N/A","Remarks"])  checklist: item text + tick/answer columns
  ("scale", [(label, [(text, score), ...]), ...], levels_note)  scored scale
  ("sig", ["Patient / representative", "Witness", ...])   signature boxes
  ("pat",)                                       standard patient identification strip
  ("space", pts)
"""
import os, io, re
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

FONTS = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("VR", FONTS + "arial.ttf"))
pdfmetrics.registerFont(TTFont("VR-B", FONTS + "arialbd.ttf"))
pdfmetrics.registerFont(TTFont("VR-I", FONTS + "ariali.ttf"))
pdfmetrics.registerFont(TTFont("VR-BI", FONTS + "arialbi.ttf"))
pdfmetrics.registerFontFamily("VR", normal="VR", bold="VR-B", italic="VR-I", boldItalic="VR-BI")
pdfmetrics.registerFont(TTFont("VR-SYM", FONTS + "seguisym.ttf"))

NAVY = colors.HexColor("#0b1120")
TEAL = colors.HexColor("#00a88a")
GREY = colors.HexColor("#eef2f5")
LINE = colors.HexColor("#8a95a5")
BOX = "<font name='VR-SYM'>\u2610</font>"
WM_BRAND = "VR CARE"
WM_PERSON = "Afzal Shaikh"
FOOT = "Reference template by VR Care · vrcare.in · Adapt to your hospital's policy and local law; review with your clinical governance team before use."

S = {
    "p": ParagraphStyle("p", fontName="VR", fontSize=9.2, leading=12.6, alignment=TA_LEFT),
    "pb": ParagraphStyle("pb", fontName="VR-B", fontSize=9.2, leading=12.6),
    "small": ParagraphStyle("small", fontName="VR", fontSize=7.8, leading=10, textColor=colors.HexColor("#4b5568")),
    "note": ParagraphStyle("note", fontName="VR-I", fontSize=8.2, leading=11, textColor=colors.HexColor("#4b5568")),
    "h": ParagraphStyle("h", fontName="VR-B", fontSize=10, leading=13, textColor=NAVY),
    "sub": ParagraphStyle("sub", fontName="VR-B", fontSize=9.6, leading=13, textColor=NAVY, spaceBefore=4, spaceAfter=2),
    "cell": ParagraphStyle("cell", fontName="VR", fontSize=8.4, leading=10.6),
    "cellb": ParagraphStyle("cellb", fontName="VR-B", fontSize=8.4, leading=10.6),
    "th": ParagraphStyle("th", fontName="VR-B", fontSize=8, leading=10, textColor=colors.white),
    "title": ParagraphStyle("title", fontName="VR-B", fontSize=15, leading=19, textColor=NAVY, alignment=TA_CENTER),
    "lbl": ParagraphStyle("lbl", fontName="VR-B", fontSize=8.4, leading=10.5),
}


def esc(t):
    return (str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


PAT_FIELDS = [["Patient name", "UHID", "Age / Sex"], ["IP / OP No.", "Ward / Bed", "Consultant"]]


# ------------------------------------------------------------------ PDF
def _frame_width(orient):
    w, h = (landscape(A4) if orient == "L" else A4)
    return w - 24 * mm


def _fill_row(labels, width):
    n = len(labels)
    col = width / n
    cells = [[Paragraph(f"<b>{esc(l)}:</b>", S["cell"]) for l in labels]]
    t = Table(cells, colWidths=[col] * n, rowHeights=[17])
    st = [("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("LINEBELOW", (0, 0), (-1, -1), 0.6, LINE),
          ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]
    for i in range(1, n):  # small gap between fields
        st.append(("LINEAFTER", (i - 1, 0), (i - 1, 0), 0, colors.white))
    t.setStyle(TableStyle(st))
    return t


def _grid(cols, nrows, width, widths=None, rowh=17, header=True):
    n = len(cols)
    if widths:
        tot = float(sum(widths)); cw = [width * w / tot for w in widths]
    else:
        cw = [width / n] * n
    data = [[Paragraph(esc(c), S["th"]) for c in cols]] + [[""] * n for _ in range(nrows)]
    t = Table(data, colWidths=cw, rowHeights=[None] + [rowh] * nrows, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("GRID", (0, 0), (-1, -1), 0.5, LINE),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, 0), 3), ("BOTTOMPADDING", (0, 0), (-1, 0), 3),
                           ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]))
    return t


def _rows(cols, rows, width, widths=None):
    n = len(cols)
    if widths:
        tot = float(sum(widths)); cw = [width * w / tot for w in widths]
    else:
        cw = [width / n] * n
    data = [[Paragraph(esc(c), S["th"]) for c in cols]]
    for r in rows:
        data.append([Paragraph(esc(c), S["cell"]) if not isinstance(c, str) or c != "" else "" for c in r])
    t = Table(data, colWidths=cw, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("GRID", (0, 0), (-1, -1), 0.5, LINE),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                           ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]))
    return t


def pdf_flowables(spec, width):
    out = []
    for b in spec["blocks"]:
        k = b[0]
        if k == "h":
            t = Table([[Paragraph(esc(b[1]).upper(), S["h"])]], colWidths=[width])
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), GREY), ("LINEBEFORE", (0, 0), (0, 0), 3, TEAL),
                                   ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            out += [Spacer(1, 5), t, Spacer(1, 3)]
        elif k == "sub":
            out.append(Paragraph(esc(b[1]), S["sub"]))
        elif k == "p":
            out += [Paragraph(esc(b[1]), S["p"]), Spacer(1, 3)]
        elif k == "note":
            out += [Paragraph(esc(b[1]), S["note"]), Spacer(1, 3)]
        elif k == "bul":
            for it in b[1]:
                out.append(Paragraph("•&nbsp;&nbsp;" + esc(it), ParagraphStyle("bl", parent=S["p"], leftIndent=12, firstLineIndent=-9, spaceAfter=1.5)))
            out.append(Spacer(1, 2))
        elif k == "num":
            for i, it in enumerate(b[1], 1):
                out.append(Paragraph(f"{i}.&nbsp;&nbsp;" + esc(it), ParagraphStyle("nl", parent=S["p"], leftIndent=16, firstLineIndent=-16, spaceAfter=3)))
            out.append(Spacer(1, 2))
        elif k == "f":
            labels = b[1]
            for i in range(0, len(labels), 4):
                out.append(_fill_row(labels[i:i + 4], width))
        elif k == "ta":
            lines = b[2]
            t = Table([[Paragraph(f"<b>{esc(b[1])}</b>", S["cell"])], [""]], colWidths=[width], rowHeights=[None, lines * 15])
            t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, LINE), ("LINEBELOW", (0, 0), (-1, 0), 0.3, LINE),
                                   ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f7f9fb")),
                                   ("TOPPADDING", (0, 0), (-1, 0), 2), ("BOTTOMPADDING", (0, 0), (-1, 0), 2)]))
            out += [Spacer(1, 3), t]
        elif k == "chk":
            opts = "&nbsp;&nbsp;&nbsp;".join(f"{BOX}&nbsp;{esc(o)}" for o in b[2])
            out += [Spacer(1, 2), Paragraph(f"<b>{esc(b[1])}:</b>&nbsp;&nbsp;{opts}", S["p"]), Spacer(1, 2)]
        elif k == "tbl":
            out += [Spacer(1, 2), _grid(b[1], b[2], width, b[3] if len(b) > 3 else None)]
        elif k == "rows":
            out += [Spacer(1, 2), _rows(b[1], b[2], width, b[3] if len(b) > 3 else None)]
        elif k == "cl":
            items, cols = b[1], b[2]
            qw = width * (0.58 if len(cols) > 3 else 0.7)
            rest = (width - qw) / len(cols)
            data = [[Paragraph("Item", S["th"])] + [Paragraph(esc(c), S["th"]) for c in cols]]
            for it in items:
                row = [Paragraph(esc(it), S["cell"])]
                for c in cols:
                    row.append(Paragraph(BOX, ParagraphStyle("bx", parent=S["cell"], alignment=TA_CENTER)) if c in ("Yes", "No", "N/A", "Done", "OK", "NA") else "")
                data.append(row)
            t = Table(data, colWidths=[qw] + [rest] * len(cols), repeatRows=1)
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("GRID", (0, 0), (-1, -1), 0.5, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                   ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            out += [t, Spacer(1, 4)]
        elif k == "scale":
            data = [[Paragraph("Item", S["th"]), Paragraph("Options and score (tick one)", S["th"]), Paragraph("Score", S["th"])]]
            for lab, opts in b[1]:
                ot = "<br/>".join(f"{BOX}&nbsp;{esc(t)} <b>({s})</b>" for t, s in opts)
                data.append([Paragraph(f"<b>{esc(lab)}</b>", S["cell"]), Paragraph(ot, S["cell"]), ""])
            data.append([Paragraph("<b>TOTAL SCORE</b>", S["cell"]), "", ""])
            t = Table(data, colWidths=[width * 0.24, width * 0.64, width * 0.12], repeatRows=1)
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("GRID", (0, 0), (-1, -1), 0.5, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                   ("BACKGROUND", (0, -1), (-1, -1), GREY), ("SPAN", (0, -1), (1, -1)),
                                   ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            out += [Spacer(1, 2), t]
            if len(b) > 2 and b[2]:
                out += [Spacer(1, 3), Paragraph(esc(b[2]), S["note"])]
        elif k == "sig":
            labels = b[1]
            n = len(labels)
            if n > 3:
                rows = [labels[i:i + 3] for i in range(0, n, 3)]
            else:
                rows = [labels]
            out.append(Spacer(1, 8))
            for r in rows:
                cw = width / len(r)
                t = Table([[""] * len(r), [Paragraph(f"<b>{esc(l)}</b><br/><font size=7>Name · Signature · Date / Time</font>", S["cell"]) for l in r]],
                          colWidths=[cw] * len(r), rowHeights=[28, None])
                t.setStyle(TableStyle([("LINEABOVE", (0, 1), (-1, 1), 0.6, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 12)]))
                out += [t, Spacer(1, 4)]
        elif k == "pat":
            for r in PAT_FIELDS:
                out.append(_fill_row(r, width))
        elif k == "space":
            out.append(Spacer(1, b[1]))
    return out


def make_pdf(spec, path):
    orient = spec.get("orient", "P")
    pagesize = landscape(A4) if orient == "L" else A4
    w, h = pagesize
    margin = 12 * mm
    top = 34 * mm
    bot = 14 * mm
    title = spec["title"]; formno = spec.get("formno", "")

    def page(c, doc):
        c.saveState()
        # watermark (drawn first, so content sits on top)
        c.saveState()
        c.translate(w / 2, h / 2); c.rotate(38)
        c.setFillColor(colors.HexColor("#4a9be8")); c.setFillAlpha(0.16)
        c.setFont("VR-B", 78 if orient == "P" else 70); c.drawCentredString(0, 4 * mm, WM_BRAND)
        c.setFont("VR-B", 40 if orient == "P" else 36); c.drawCentredString(0, -16 * mm, WM_PERSON)
        c.restoreState()
        # hospital name band
        c.setStrokeColor(LINE); c.setLineWidth(0.6)
        c.rect(margin, h - 26 * mm, 52 * mm, 15 * mm)
        c.setFont("VR", 7); c.setFillColor(colors.HexColor("#6b7690"))
        c.drawString(margin + 2 * mm, h - 15 * mm, "Hospital name / logo")
        c.setFillColor(NAVY); c.setFont("VR-B", 14 if orient == "P" else 15)
        c.drawCentredString(w / 2 + 14 * mm, h - 17 * mm, title)
        c.setFont("VR", 8); c.setFillColor(colors.HexColor("#4b5568"))
        c.drawCentredString(w / 2 + 14 * mm, h - 22.5 * mm, "[Hospital name]  ·  [Address]  ·  [Phone]")
        c.setStrokeColor(TEAL); c.setLineWidth(1.6)
        c.line(margin, h - 29 * mm, w - margin, h - 29 * mm)
        c.setFont("VR", 7.5); c.setFillColor(colors.HexColor("#4b5568"))
        if formno:
            c.drawRightString(w - margin, h - 13 * mm, formno)
        c.drawRightString(w - margin, h - 25 * mm, "Issue date: ____ / ____ / ______")
        # footer
        c.setStrokeColor(LINE); c.setLineWidth(0.4)
        c.line(margin, 11 * mm, w - margin, 11 * mm)
        c.setFont("VR", 6.6); c.setFillColor(colors.HexColor("#6b7690"))
        c.drawString(margin, 7.5 * mm, FOOT[:150])
        c.drawRightString(w - margin, 7.5 * mm, f"Page {doc.page}")
        c.restoreState()

    doc = BaseDocTemplate(path, pagesize=pagesize, leftMargin=margin, rightMargin=margin, topMargin=top, bottomMargin=bot,
                          title=f"{title} | VR Care", author="VR Care", subject="VR Care Hospital Resource Centre")
    frame = Frame(margin, bot, w - 2 * margin, h - top - bot, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=page)])
    doc.build(pdf_flowables(spec, w - 2 * margin))


# ------------------------------------------------------------------ DOCX
def _shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcol)
    tcPr.append(shd)


def _borders(cell, **kw):
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        v = kw.get(edge, "nil")
        if v == "nil":
            el.set(qn("w:val"), "nil")
        else:
            el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:color"), "8A95A5")
        b.append(el)
    tcPr.append(b)


def _run(par, text, bold=False, size=9, italic=False, color=None):
    r = par.add_run(text); r.bold = bold; r.italic = italic; r.font.size = Pt(size); r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return r


def _cell_text(cell, text, bold=False, size=8.5, color=None, align=None):
    cell.text = ""
    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
    _run(p, text, bold=bold, size=size, color=color)
    if align == "c": p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def make_docx(spec, path):
    d = Document()
    orient = spec.get("orient", "P")
    sec = d.sections[0]
    sec.page_width, sec.page_height = (Mm(297), Mm(210)) if orient == "L" else (Mm(210), Mm(297))
    if orient == "L": sec.orientation = WD_ORIENT.LANDSCAPE
    sec.left_margin = sec.right_margin = Mm(12); sec.top_margin = Mm(14); sec.bottom_margin = Mm(14)
    width_mm = (297 if orient == "L" else 210) - 24
    st = d.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(9)
    # header block
    t = d.add_table(rows=1, cols=3); t.autofit = False
    wids = [Mm(46), Mm(width_mm - 46 - 46), Mm(46)]
    for i, w in enumerate(wids):
        t.rows[0].cells[i].width = w
    c0, c1, c2 = t.rows[0].cells
    _cell_text(c0, "Hospital name / logo", size=7, color="6B7690"); _borders(c0, top="s", left="s", bottom="s", right="s")
    c1.text = ""
    p = c1.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _run(p, spec["title"], bold=True, size=15, color="0B1120")
    p2 = c1.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _run(p2, "[Hospital name]  ·  [Address]  ·  [Phone]", size=8, color="4B5568")
    c2.text = ""
    p = c2.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _run(p, spec.get("formno", ""), size=7.5, color="4B5568")
    p = c2.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _run(p, "Issue date: ____ / ____ / ______", size=7.5, color="4B5568")
    rule = d.add_paragraph(); rule.paragraph_format.space_after = Pt(2)
    pPr = rule._p.get_or_add_pPr(); pb = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
    bt.set(qn("w:val"), "single"); bt.set(qn("w:sz"), "16"); bt.set(qn("w:color"), "00A88A"); pb.append(bt); pPr.append(pb)
    # footer
    fp = sec.footer.paragraphs[0]; fp.text = ""
    _run(fp, FOOT, size=6.5, color="6B7690")
    # diagonal watermark in the page header (Word "Watermark" style): "VR CARE" with "Afzal Shaikh" stacked below it
    fw, fh = (774, 516) if orient == "L" else (527, 762)   # text-area size in pt
    def wm_shape(sid, text, w, h, dx, dy):
        left, top = fw / 2 + dx - w / 2, fh / 2 + dy - h / 2
        return ('<v:shape id="VRCareWM%d" o:spid="_x0000_s%d" type="#_x0000_t136" '
                'style="position:absolute;margin-left:%.1fpt;margin-top:%.1fpt;width:%dpt;height:%dpt;rotation:315;z-index:-251658752;'
                'mso-position-horizontal-relative:margin;mso-position-vertical-relative:margin" '
                'o:allowincell="f" fillcolor="#8ec3f5" stroked="f"><v:fill opacity=".5"/>'
                '<v:textpath style="font-family:&quot;Arial&quot;;font-size:1pt;font-weight:bold" string="%s"/></v:shape>'
                % (sid, 2048 + sid, left, top, w, h, text))
    hp = sec.header.paragraphs[0]
    hp._p.append(parse_xml((
        '<w:r %s xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">'
        '<w:pict><v:shapetype id="_x0000_t136" coordsize="21600,21600" o:spt="136" adj="10800" path="m@7,l@8,m@5,21600l@6,21600e">'
        '<v:formulas><v:f eqn="sum #0 0 10800"/><v:f eqn="prod #0 2 1"/><v:f eqn="sum 21600 0 @1"/><v:f eqn="sum 0 0 @2"/>'
        '<v:f eqn="sum 21600 0 @3"/><v:f eqn="if @0 @3 0"/><v:f eqn="if @0 21600 @1"/><v:f eqn="if @0 0 @2"/>'
        '<v:f eqn="if @0 @4 21600"/><v:f eqn="mid @5 @6"/><v:f eqn="mid @8 @5"/><v:f eqn="mid @7 @8"/>'
        '<v:f eqn="mid @6 @7"/><v:f eqn="sum @6 0 @5"/></v:formulas>'
        '<v:path textpathok="t" o:connecttype="custom" o:connectlocs="@9,0;@10,10800;@11,21600;@12,10800" o:connectangles="270,180,90,0"/>'
        '<v:textpath on="t" fitshape="t"/><o:lock v:ext="edit" text="t" shapetype="t"/></v:shapetype>'
        + wm_shape(1, "VR CARE", 340, 85, -16, -16) + wm_shape(2, "Afzal Shaikh", 250, 46, 32, 32) +
        '</w:pict></w:r>') % nsdecls("w")))

    def para(text, bold=False, italic=False, size=9, after=3, color=None, indent=None):
        p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(0)
        if indent: p.paragraph_format.left_indent = Mm(indent); p.paragraph_format.first_line_indent = Mm(-4)
        _run(p, text, bold=bold, italic=italic, size=size, color=color)
        return p

    def table(cols, nrows=0, rows=None, widths=None, header=True):
        n = len(cols)
        total = (len(rows) if rows is not None else nrows) + 1
        tb = d.add_table(rows=total, cols=n); tb.style = "Table Grid"; tb.autofit = False
        if widths:
            tot = float(sum(widths)); ws = [Mm(width_mm * w / tot) for w in widths]
        else:
            ws = [Mm(width_mm / n)] * n
        for i, c in enumerate(cols):
            cell = tb.rows[0].cells[i]; cell.width = ws[i]
            _cell_text(cell, c, bold=True, size=8, color="FFFFFF"); _shade(cell, "0B1120")
        for ri in range(1, total):
            for ci in range(n):
                cell = tb.rows[ri].cells[ci]; cell.width = ws[ci]
                _cell_text(cell, (rows[ri - 1][ci] if rows is not None else ""), size=8.5)
            if rows is None:
                tb.rows[ri].height = Mm(6.2)
        d.add_paragraph().paragraph_format.space_after = Pt(2)
        return tb

    for b in spec["blocks"]:
        k = b[0]
        if k == "h":
            tb = d.add_table(rows=1, cols=1); c = tb.rows[0].cells[0]
            _cell_text(c, b[1].upper(), bold=True, size=10, color="0B1120"); _shade(c, "EEF2F5")
            d.add_paragraph().paragraph_format.space_after = Pt(0)
        elif k == "sub":
            para(b[1], bold=True, size=9.6, color="0B1120", after=2)
        elif k == "p":
            para(b[1])
        elif k == "note":
            para(b[1], italic=True, size=8.2, color="4B5568")
        elif k == "bul":
            for it in b[1]: para("•  " + it, indent=5, after=1.5)
        elif k == "num":
            for i, it in enumerate(b[1], 1): para(f"{i}.  {it}", indent=6, after=3)
        elif k == "f":
            labels = b[1]
            for i in range(0, len(labels), 4):
                chunk = labels[i:i + 4]
                tb = d.add_table(rows=1, cols=len(chunk)); tb.autofit = False
                for j, l in enumerate(chunk):
                    c = tb.rows[0].cells[j]; c.width = Mm(width_mm / len(chunk))
                    _cell_text(c, l + ":", bold=True, size=8.5); _borders(c, bottom="s")
                    tb.rows[0].height = Mm(7)
        elif k == "ta":
            tb = d.add_table(rows=2, cols=1); tb.style = "Table Grid"
            _cell_text(tb.rows[0].cells[0], b[1], bold=True, size=8.5); _shade(tb.rows[0].cells[0], "F7F9FB")
            tb.rows[1].height = Mm(5.4 * b[2]); _cell_text(tb.rows[1].cells[0], "")
            d.add_paragraph().paragraph_format.space_after = Pt(1)
        elif k == "chk":
            p = d.add_paragraph(); p.paragraph_format.space_after = Pt(3)
            _run(p, b[1] + ":  ", bold=True, size=9)
            _run(p, "     ".join("☐ " + o for o in b[2]), size=9)
        elif k == "tbl":
            table(b[1], nrows=b[2], widths=b[3] if len(b) > 3 else None)
        elif k == "rows":
            table(b[1], rows=b[2], widths=b[3] if len(b) > 3 else None)
        elif k == "cl":
            items, cols = b[1], b[2]
            rows = [[it] + ["☐" if c in ("Yes", "No", "N/A", "Done", "OK", "NA") else "" for c in cols] for it in items]
            table(["Item"] + list(cols), rows=rows, widths=[6] + [1] * len(cols) if len(cols) <= 3 else [6] + [1, 1, 1, 3][:len(cols)])
        elif k == "scale":
            rows = [[lab, "\n".join(f"☐ {t} ({s})" for t, s in opts), ""] for lab, opts in b[1]] + [["TOTAL SCORE", "", ""]]
            table(["Item", "Options and score (tick one)", "Score"], rows=rows, widths=[3, 8, 1])
            if len(b) > 2 and b[2]: para(b[2], italic=True, size=8.2, color="4B5568")
        elif k == "sig":
            labels = b[1]
            for i in range(0, len(labels), 3):
                chunk = labels[i:i + 3]
                tb = d.add_table(rows=2, cols=len(chunk)); tb.autofit = False
                for j, l in enumerate(chunk):
                    c0 = tb.rows[0].cells[j]; c0.width = Mm(width_mm / len(chunk)); _cell_text(c0, ""); tb.rows[0].height = Mm(11)
                    c1 = tb.rows[1].cells[j]; c1.width = Mm(width_mm / len(chunk))
                    _cell_text(c1, l, bold=True, size=8.5); _borders(c1, top="s")
                    pp = c1.add_paragraph(); _run(pp, "Name · Signature · Date / Time", size=7, color="4B5568")
                d.add_paragraph().paragraph_format.space_after = Pt(1)
        elif k == "pat":
            for r in PAT_FIELDS:
                tb = d.add_table(rows=1, cols=len(r)); tb.autofit = False
                for j, l in enumerate(r):
                    c = tb.rows[0].cells[j]; c.width = Mm(width_mm / len(r)); _cell_text(c, l + ":", bold=True, size=8.5); _borders(c, bottom="s")
                    tb.rows[0].height = Mm(7)
        elif k == "space":
            d.add_paragraph().paragraph_format.space_after = Pt(b[1] / 2)
    d.save(path)


# ------------------------------------------------------------------ XLSX
HFILL = PatternFill("solid", fgColor="0B1120")
HFONT = Font(name="Arial", bold=True, color="FFFFFF", size=10)
THIN = Side(style="thin", color="8A95A5")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def _info_sheet(wb, spec, lines):
    ws = wb.create_sheet("Read me", 0)
    ws["A1"] = spec["title"]; ws["A1"].font = Font(name="Arial", bold=True, size=14, color="0B1120")
    ws["A2"] = spec.get("formno", ""); ws["A2"].font = Font(name="Arial", size=9, color="4B5568")
    r = 4
    for ln in lines:
        ws.cell(row=r, column=1, value=ln).font = Font(name="Arial", size=10)
        ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
        r += 1
    ws.cell(row=r + 1, column=1, value=FOOT).font = Font(name="Arial", size=8, italic=True, color="6B7690")
    ws.column_dimensions["A"].width = 110


def make_xlsx(spec, path):
    """spec['tables'] = [(sheet_name, [cols], nrows, widths|None, prefill_rows|None, validations|None)]"""
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    _info_sheet(wb, spec, spec.get("info", []))
    for tb in spec["tables"]:
        name, cols, nrows = tb[0], tb[1], tb[2]
        widths = tb[3] if len(tb) > 3 else None
        pre = tb[4] if len(tb) > 4 else None
        vals = tb[5] if len(tb) > 5 else None
        ws = wb.create_sheet(name[:31])
        for i, c in enumerate(cols, 1):
            cell = ws.cell(row=1, column=i, value=c); cell.fill = HFILL; cell.font = HFONT; cell.border = BORDER
            cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
            ws.column_dimensions[get_column_letter(i)].width = (widths[i - 1] if widths else max(12, min(30, len(c) + 4)))
        ws.row_dimensions[1].height = 34
        total = len(pre) if pre else nrows
        for r in range(2, total + 2):
            for i in range(1, len(cols) + 1):
                v = pre[r - 2][i - 1] if pre and i - 1 < len(pre[r - 2]) else None
                c = ws.cell(row=r, column=i, value=v); c.border = BORDER; c.font = Font(name="Arial", size=10)
                c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.freeze_panes = "A2"
        if vals:
            for colname, options in vals.items():
                ci = cols.index(colname) + 1
                dv = DataValidation(type="list", formula1='"' + ",".join(options) + '"', allow_blank=True)
                ws.add_data_validation(dv); dv.add(f"{get_column_letter(ci)}2:{get_column_letter(ci)}{total + 1}")
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
        ws.print_title_rows = "1:1"
    for ws in wb.worksheets:  # Excel has no true watermark; a large grey print header is the standard substitute
        ws.oddHeader.center.text = "VR CARE  |  Afzal Shaikh"
        ws.oddHeader.center.size = 26; ws.oddHeader.center.font = "Arial,Bold"; ws.oddHeader.center.color = "9DC8F2"
    wb.save(path)
