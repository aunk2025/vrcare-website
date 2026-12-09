"""The 173 unbranded hospital forms (PDF) sorted into the 10 resource categories.

Source: <site root>/173%20Individual%20Unbranded%20Hospital%20Forms/  (Form Index.csv lists title, pages and file).
Each form gets id f173-NNN. Category and sub-group are decided by the sequence-number sets below.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "173%20Individual%20Unbranded%20Hospital%20Forms"))


def R(a, b):
    return set(range(a, b + 1))


# ---- category membership (by sequence number); anything not listed falls into Clinical Forms
CONSENT = {1} | R(44, 58) | {154, 159}
NURSING = {2, 4, 5, 6, 7, 8, 12, 14, 16, 17, 18, 19, 22, 31, 32, 37, 60, 62, 63, 71, 78, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92,
           105, 106, 107, 109, 142, 143, 147, 148}
REGISTERS = {75, 76, 77, 79, 114, 115, 158, 162, 169, 171}
NABH = {80, 81, 93, 129, 130, 131, 132, 133, 134, 135, 136, 140, 141, 151, 160, 161, 166, 173}
ADMIN = {123, 125, 126, 127, 128}
ENGG = {137, 138, 139, 163, 164, 165, 167, 168, 170}
STATUTORY = {41, 111, 149, 150}
HR = {172}

# ---- sub-groups inside the big categories
CLIN_GROUPS = [
    ("Maternity and neonatal", {10, 118} | R(94, 104) | {108, 110, 111, 112}),
    ("OT, anaesthesia and procedures", {9, 23, 24, 25, 26, 27, 28, 113, 116, 117}),
    ("ICU and emergency", {29, 30, 33, 34, 35, 36, 38, 39, 40, 42, 43}),
    ("Investigations and referrals", {21, 73, 74, 145, 146, 152} | R(64, 70) | {72}),
    ("Discharge and records", {59, 61, 153, 155}),
    ("Assessment, orders and progress", set()),   # the rest
]
NURS_GROUPS = [
    ("Charts and monitoring", {2, 5, 6, 31, 32, 82, 83, 88, 105, 106}),
    ("Handover and transfer", {7, 8, 22, 37, 60, 62, 63, 109, 142, 147, 148}),
    ("Assessments and care plans", {12, 16, 17, 18, 19, 84, 85, 90, 91, 143}),
    ("Medication and procedures", set()),          # the rest
]

CAT_DEF = [
    # slug, title, short, icon, set-name
    ("clinical-forms", "Clinical Forms", "Doctor assessments, progress notes and treatment records", "🩺"),
    ("nursing-forms", "Nursing Forms", "Nursing charts, care plans and monitoring records", "💉"),
    ("consent-forms", "Consent Forms", "General, surgical and procedure-specific consents", "✍️"),
    ("departmental-registers", "Hospital Registers", "Departmental and operational registers", "📒"),
    ("nabh-readiness", "NABH Readiness", "Quality audits, safety checklists and CAPA formats", "✅"),
    ("hospital-administration", "Hospital Administration", "Admissions, TPA, billing and MRD", "🗂️"),
    ("engineering-facility-management", "Engineering & Facility Management", "Equipment, utilities and safety inspections", "🔧"),
    ("statutory-documentation", "Statutory Documentation", "Applicable prescribed regulatory formats", "⚖️"),
    ("hospital-sops", "Hospital SOPs", "Department-wise standard operating procedures", "📘"),
    ("hr-training", "HR & Training", "KRAs, KPIs, competency assessments and training manuals", "🎓"),
]

TAG = {"clinical-forms": "accreditation", "nursing-forms": "accreditation", "consent-forms": "accreditation",
       "departmental-registers": "recommended", "nabh-readiness": "accreditation", "hospital-administration": "recommended",
       "engineering-facility-management": "recommended", "statutory-documentation": "statutory", "hr-training": "recommended"}


def load():
    rows = []
    with open(os.path.join(SRC_DIR, "Form Index.csv"), encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rows.append({"n": int(r["Sequence"]), "title": r["Form title"].strip(), "pages": int(r["Pages"]),
                         "file": os.path.join(SRC_DIR, *r["PDF file"].split("/"))})
    return rows


def slug_of(n):
    for s, members in (("consent-forms", CONSENT), ("nursing-forms", NURSING), ("departmental-registers", REGISTERS),
                       ("nabh-readiness", NABH), ("hospital-administration", ADMIN), ("engineering-facility-management", ENGG),
                       ("statutory-documentation", STATUTORY), ("hr-training", HR)):
        if n in members:
            return s
    return "clinical-forms"


def group_of(slug, n):
    table = CLIN_GROUPS if slug == "clinical-forms" else NURS_GROUPS if slug == "nursing-forms" else None
    if not table:
        return {"consent-forms": "Consent and refusal forms", "departmental-registers": "Registers and logs", "nabh-readiness": "Audits, incidents and CAPA",
                "hospital-administration": "Admission, TPA and records", "engineering-facility-management": "Inspections and equipment",
                "statutory-documentation": "Medico-legal and statutory formats", "hr-training": "Training and competency"}[slug]
    for name, members in table:
        if n in members:
            return name
    return table[-1][0]


def desc_of(r):
    return f"Print-ready, unbranded PDF template. {r['pages']} page{'s' if r['pages'] > 1 else ''}."


def build():
    """Returns (categories_for_content, source_map) where source_map[id] = (title, source pdf path)."""
    rows = load()
    by_cat = {s: {} for s, *_ in CAT_DEF}
    src = {}
    for r in rows:
        s = slug_of(r["n"]); g = group_of(s, r["n"]); rid = f"f173-{r['n']:03d}"
        by_cat[s].setdefault(g, []).append((rid, r["title"], desc_of(r), "", "", ["PDF"], TAG[s]))
        src[rid] = (r["title"], r["file"])
    cats = []
    for s, title, short, icon in CAT_DEF:
        groups = by_cat[s]
        # keep the group order defined above
        order = [g for g, _ in (CLIN_GROUPS if s == "clinical-forms" else NURS_GROUPS if s == "nursing-forms" else [])]
        names = [g for g in order if g in groups] + [g for g in groups if g not in order]
        cats.append({"slug": s, "title": title, "short": short, "icon": icon, "set": "library",
                     "soon": not groups, "groups": [(g, groups[g]) for g in names]})
    return cats, src


LIBRARY173, SOURCES173 = build()
