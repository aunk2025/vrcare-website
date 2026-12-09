"""Generates every downloadable file into ../downloads/<resource-id>/ (PDF, DOCX, XLSX, PNG).
Run:  python build_files.py            (all)
      python build_files.py frm-mar    (one id)
Upload the whole 'downloads' folder to Google Drive (see README), so each resource id is a sub-folder.
"""
import os, re, sys, shutil
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.pagesizes import A4
from content import CATEGORIES
from docgen import make_pdf, make_docx, make_xlsx
from specs_forms import FORMS, CONSENTS
from specs_registers import REGISTERS
from specs_licences import LICENCES, PRE
from specs_signage import POSTERS, BOARDS
from forms173 import SOURCES173

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "downloads")

SPECS = {}
for d in (FORMS, CONSENTS, REGISTERS, LICENCES, PRE, BOARDS):
    SPECS.update(d)

VITALS_XLSX = {"id": "frm-vitals", "title": "Vital Signs and TPR Chart", "formno": "Form No: VRC/F/04 · Rev 00",
               "info": ["Record vital signs at the frequency ordered by the doctor or required by your early-warning policy.", "Escalate abnormal values to the doctor and record the escalation.",
                        "Add patient name, UHID and ward on each printed sheet."],
               "tables": [("Chart", ["Date", "Time", "Temp", "Pulse /min", "BP mmHg", "Resp /min", "SpO2 %", "Pain 0-10", "Sensorium", "I/O (mL)", "Initials"], 80, [12, 9, 9, 11, 12, 11, 9, 10, 14, 11, 10])]}


def fname(title, ext):
    t = re.sub(r"[^A-Za-z0-9]+", "-", title.replace("&", "and")).strip("-")
    return f"VR-Care-{t}.{ext}"


def xlsx_spec(spec, rid):
    if rid == "frm-vitals":
        return VITALS_XLSX
    if "prefill" in spec:
        tabs = []
        for t in spec["tables"]:
            tt = list(t) + [None] * (6 - len(t))
            pre = spec["prefill"].get(t[0])
            tabs.append((t[0], t[1], t[2], t[3], pre, tt[5]))
        return {**spec, "tables": tabs}
    return spec


def watermark(im):
    """Faint diagonal 'VR CARE / Afzal Shaikh' across a poster; light on dark artwork, dark on light."""
    from PIL import Image, ImageDraw, ImageFont, ImageStat
    base = im.convert("RGBA"); W, H = base.size
    dark = ImageStat.Stat(base.convert("L")).mean[0] < 110
    col = (120, 180, 245, 70) if dark else (74, 155, 232, 52)
    layer = Image.new("RGBA", (int(W * 1.5), int(W * 0.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    f1 = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 340); f2 = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 190)
    lw, lh = layer.size
    d.text((lw / 2, lh / 2 - 90), "VR CARE", font=f1, fill=col, anchor="mm")
    d.text((lw / 2, lh / 2 + 170), "Afzal Shaikh", font=f2, fill=col, anchor="mm")
    layer = layer.rotate(38, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(layer, ((W - layer.width) // 2, (H - layer.height) // 2)) if layer.width <= W and layer.height <= H else \
        base.alpha_composite(layer.crop(((layer.width - W) // 2, (layer.height - H) // 2, (layer.width + W) // 2, (layer.height + H) // 2)))
    return base.convert("RGB")


def stamp_pdf(src, dst, title):
    """Copies a ready-made PDF and lays the light-blue 'VR CARE / Afzal Shaikh' watermark over every page."""
    import io
    from pypdf import PdfReader, PdfWriter
    from reportlab.lib import colors
    w = PdfWriter(clone_from=src)
    for pg in w.pages:
        W, H = float(pg.mediabox.width), float(pg.mediabox.height)
        buf = io.BytesIO(); c = rl_canvas.Canvas(buf, pagesize=(W, H))
        c.translate(W / 2, H / 2); c.rotate(38)
        c.setFillColor(colors.HexColor("#4a9be8")); c.setFillAlpha(0.14)
        k = min(W, H) / 595.0
        c.setFont("VR-B", 78 * k); c.drawCentredString(0, 11 * k, "VR CARE")
        c.setFont("VR-B", 40 * k); c.drawCentredString(0, -45 * k, "Afzal Shaikh")
        c.save(); buf.seek(0)
        pg.merge_page(PdfReader(buf).pages[0])
    w.add_metadata({"/Title": f"{title} | VR Care", "/Author": "VR Care", "/Subject": "VR Care Hospital Resource Centre"})
    with open(dst, "wb") as f:
        w.write(f)


def poster_pdf(im, path, title):
    tmp = path + ".tmp.png"
    im.save(tmp)
    c = rl_canvas.Canvas(path, pagesize=A4)
    c.setTitle(f"{title} | VR Care"); c.setAuthor("VR Care")
    w, h = A4
    c.drawImage(tmp, 0, 0, width=w, height=h)
    c.showPage(); c.save(); os.remove(tmp)


def main(only=None):
    if not only and os.path.exists(OUT):
        shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT, exist_ok=True)
    made = 0; problems = []
    for cat in CATEGORIES:
        for _, items in cat["groups"]:
            for it in items:
                rid, title, fmts = it[0], it[1], it[5]
                if only and rid not in only: continue
                folder = os.path.join(OUT, rid); os.makedirs(folder, exist_ok=True)
                spec = SPECS.get(rid)
                src173 = SOURCES173.get(rid)
                poster = POSTERS.get(rid)
                for f in fmts:
                    ext = f.lower(); path = os.path.join(folder, fname(title, ext))
                    try:
                        if src173:
                            stamp_pdf(src173[1], path, title)
                        elif poster:
                            im = watermark(poster[1]())
                            if ext == "png": im.save(path, optimize=True)
                            elif ext == "pdf": poster_pdf(im, path, title)
                            else: raise ValueError("poster format")
                        elif ext == "pdf": make_pdf(spec, path)
                        elif ext == "docx": make_docx(spec, path)
                        elif ext == "xlsx": make_xlsx(xlsx_spec(spec, rid), path)
                        else: raise ValueError("format " + f)
                        made += 1
                    except Exception as e:
                        problems.append((rid, f, repr(e)))
                if spec is None and not poster and not src173:
                    problems.append((rid, "all", "no spec"))
    print("files made:", made)
    for p in problems: print("PROBLEM", p)
    return problems


if __name__ == "__main__":
    main(sys.argv[1:] or None)
