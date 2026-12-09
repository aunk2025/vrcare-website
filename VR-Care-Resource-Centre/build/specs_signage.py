"""Signage (14): 10 print-ready posters (PNG + PDF) and 4 editable display boards (PDF + DOCX)."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 2480, 3508  # A4 @ 300 dpi
F = "C:/Windows/Fonts/"
NAVY = (11, 17, 32); TEAL = (0, 168, 138); RED = (200, 30, 40); GREEN = (0, 140, 90); WHITE = (255, 255, 255); GREY = (90, 100, 115); LIGHT = (238, 242, 245)
YELLOW = (250, 200, 20); BLUE = (30, 90, 190); BLACK = (20, 20, 20)


def font(b, size): return ImageFont.truetype(F + ("arialbd.ttf" if b else "arial.ttf"), size)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines


def text_block(d, text, x, y, f, fill, maxw, align="l", gap=1.25):
    for ln in wrap(d, text, f, maxw):
        w = d.textlength(ln, font=f)
        xx = x if align == "l" else (x + (maxw - w) / 2 if align == "c" else x + maxw - w)
        d.text((xx, y), ln, font=f, fill=fill)
        y += int(f.size * gap)
    return y


def base(title_band, band_color, subtitle=None):
    im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 360), fill=band_color)
    d.text((110, 90), "[Hospital name / logo]", font=font(False, 56), fill=(255, 255, 255))
    f = font(True, 130)
    d.text((W - 110 - d.textlength(title_band, font=f), 105), title_band, font=f, fill=WHITE)
    d.rectangle((0, H - 150, W, H), fill=LIGHT)
    d.text((110, H - 105), "VR Care · vrcare.in · Reference template: adapt to your hospital and local law before display", font=font(False, 40), fill=GREY)
    return im, d


def centered(d, text, y, f, fill, margin=140, gap=1.2):
    return text_block(d, text, margin, y, f, fill, W - 2 * margin, "c", gap)


def arrow(d, cx, cy, size, direction, fill):
    s = size
    pts = {"up": [(cx, cy - s), (cx + s * .9, cy), (cx + s * .35, cy), (cx + s * .35, cy + s), (cx - s * .35, cy + s), (cx - s * .35, cy), (cx - s * .9, cy)],
           "down": [(cx, cy + s), (cx + s * .9, cy), (cx + s * .35, cy), (cx + s * .35, cy - s), (cx - s * .35, cy - s), (cx - s * .35, cy), (cx - s * .9, cy)],
           "left": [(cx - s, cy), (cx, cy - s * .9), (cx, cy - s * .35), (cx + s, cy - s * .35), (cx + s, cy + s * .35), (cx, cy + s * .35), (cx, cy + s * .9)],
           "right": [(cx + s, cy), (cx, cy - s * .9), (cx, cy - s * .35), (cx - s, cy - s * .35), (cx - s, cy + s * .35), (cx, cy + s * .35), (cx, cy + s * .9)]}[direction]
    d.polygon(pts, fill=fill)


def write_blank_lines(d, labels, y, x=140, w=W - 280, f=None, gap=130):
    f = f or font(True, 52)
    for lb in labels:
        d.text((x, y), lb, font=f, fill=NAVY)
        lw = d.textlength(lb, font=f) + 30
        d.line((x + lw, y + 62, x + w, y + 62), fill=GREY, width=3)
        y += gap
    return y


def sign_no_smoking():
    im, d = base("NO SMOKING", RED)
    cx, cy, r = W // 2, 1100, 560
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=RED, width=70)
    d.rectangle((cx - 360, cy + 30, cx + 200, cy + 100), fill=BLACK)                    # cigarette
    d.rectangle((cx + 200, cy + 30, cx + 360, cy + 100), fill=(230, 150, 40))
    for i in range(3):                                                                    # smoke
        d.arc((cx - 420 + i * 40, cy - 330 + i * 10, cx - 150 + i * 40, cy - 40 + i * 10), 270, 90, fill=GREY, width=18)
    d.line((cx - 400, cy - 400, cx + 400, cy + 400), fill=RED, width=70)
    centered(d, "NO SMOKING AREA", 1850, font(True, 220), RED)
    centered(d, "Smoking here is an offence", 2130, font(True, 150), NAVY)
    centered(d, "Smoking in this hospital premises is prohibited. This notice is displayed as required under the Cigarettes and Other Tobacco Products Act, 2003.", 2400, font(False, 76), BLACK)
    write_blank_lines(d, ["To complain, contact (name / designation):", "Phone:"], 2830)
    return im


def sign_pcpndt():
    im, d = base("NOTICE", NAVY)
    centered(d, "DETERMINATION AND DISCLOSURE OF THE SEX OF A FOETUS IS STRICTLY PROHIBITED", 520, font(True, 175), RED, 150, 1.15)
    d.rectangle((140, 1480, W - 140, 1500), fill=RED)
    centered(d, "Sex determination of a foetus is a punishable offence under the Pre-Conception and Pre-Natal Diagnostic Techniques (Prohibition of Sex Selection) Act, 1994.", 1600, font(True, 90), NAVY)
    centered(d, "This centre does not conduct sex determination tests, and no doctor or staff member of this centre will disclose the sex of the foetus to anyone.", 2050, font(False, 84), BLACK)
    centered(d, "Anyone who violates the Act is liable to penal action as provided by law.", 2480, font(False, 84), BLACK)
    write_blank_lines(d, ["Registration no.:", "Appropriate Authority (District):", "Phone / helpline for complaints:"], 2830)
    return im


def sign_rights():
    im, d = base("PATIENT RIGHTS", TEAL)
    centered(d, "PATIENT RIGHTS AND RESPONSIBILITIES", 470, font(True, 120), NAVY)
    colw = (W - 3 * 120) // 2
    rights = ["Receive care and treatment without discrimination", "Be treated with dignity, respect and privacy", "Know the names and roles of those who care for you",
              "Receive clear information on your diagnosis, treatment, risks, alternatives and expected cost", "Give or refuse informed consent, and seek a second opinion",
              "Have your medical information kept confidential", "Receive emergency care", "Ask for your medical records and bills as permitted by law", "Voice a complaint and have it addressed"]
    resp = ["Give accurate and complete information about your health", "Follow the treatment plan and tell us if you cannot", "Treat staff, other patients and visitors with courtesy",
            "Respect the hospital's rules, including no smoking and visiting hours", "Pay the bills and charges as agreed", "Keep your valuables safe and follow safety instructions",
            "Do not demand or offer any unfair advantage or payment to staff", "Ask questions when you do not understand"]
    for col, (head, items, color) in enumerate([("YOUR RIGHTS", rights, GREEN), ("YOUR RESPONSIBILITIES", resp, BLUE)]):
        x = 120 + col * (colw + 120)
        d.rounded_rectangle((x, 800, x + colw, 940), 30, fill=color)
        d.text((x + 40, 840), head, font=font(True, 70), fill=WHITE)
        y = 1010
        for it in items:
            d.ellipse((x + 10, y + 22, x + 46, y + 58), fill=color)
            y = text_block(d, it, x + 80, y, font(False, 66), BLACK, colw - 90, "l", 1.2) + 34
    centered(d, "To give feedback or make a complaint, contact: ___________________________   Phone: ______________", 3150, font(True, 60), NAVY)
    return im


def sign_fire():
    im, d = base("FIRE SAFETY", RED)
    centered(d, "IN CASE OF FIRE", 450, font(True, 220), RED)
    steps = [("R", "RESCUE", "Move people in immediate danger to safety, if it is safe to do so."), ("A", "ALARM", "Raise the alarm. Call the fire emergency number and the hospital emergency number."),
             ("C", "CONTAIN", "Close doors and windows. Switch off equipment and oxygen if safe."), ("E", "EXTINGUISH / EVACUATE", "Use a suitable extinguisher only if trained and safe; otherwise evacuate by the nearest exit.")]
    y = 820
    for k, t, s in steps:
        d.rounded_rectangle((140, y, 560, y + 300), 40, fill=RED); d.text((350 - d.textlength(k, font=font(True, 240)) / 2, y + 20), k, font=font(True, 240), fill=WHITE)
        d.text((620, y + 20), t, font=font(True, 100), fill=NAVY)
        text_block(d, s, 620, y + 150, font(False, 62), BLACK, W - 760, "l", 1.15)
        y += 350
    d.rounded_rectangle((140, 2260, W - 140, 2900), 30, outline=GREY, width=6)
    text_block(d, "YOU ARE HERE: place the floor evacuation plan here (exits, extinguishers, alarm points, assembly point)", 190, 2290, font(True, 54), GREY, W - 380, "l", 1.2)
    centered(d, "DO NOT USE LIFTS · STAY LOW IN SMOKE · GO TO THE ASSEMBLY POINT", 2960, font(True, 66), NAVY)
    centered(d, "Fire: 101  ·  Hospital emergency: ________  ·  Assembly point: ________", 3130, font(True, 56), RED)
    return im


def sign_codes():
    im, d = base("EMERGENCY CODES", NAVY)
    centered(d, "EMERGENCY CODES", 450, font(True, 170), NAVY)
    centered(d, "Dial ________ and state the code and location clearly. Codes below are examples: define and train your own and display them consistently.", 700, font(False, 62), GREY)
    codes = [("CODE BLUE", BLUE, "Cardiac or respiratory arrest / medical emergency"), ("CODE RED", RED, "Fire or smoke"), ("CODE PINK", (230, 90, 150), "Infant or child abduction"),
             ("CODE BLACK", BLACK, "Bomb threat or suspicious object"), ("CODE ORANGE", (240, 130, 20), "External disaster / mass-casualty event"), ("CODE GREY", (120, 125, 135), "Violent or aggressive person / security assistance")]
    y = 920
    for name, col, desc in codes:
        d.rounded_rectangle((140, y, 1100, y + 300), 40, fill=col); d.text((190, y + 85), name, font=font(True, 100), fill=WHITE)
        text_block(d, desc, 1180, y + 70, font(False, 72), BLACK, W - 1320, "l", 1.2)
        y += 370
    centered(d, "Response team and contact numbers: ___________________________", 3150, font(True, 60), NAVY)
    return im


def sign_hand_hygiene():
    im, d = base("HAND HYGIENE", TEAL)
    centered(d, "CLEAN YOUR HANDS", 440, font(True, 190), NAVY)
    centered(d, "YOUR 5 MOMENTS", 760, font(True, 100), TEAL)
    moments = ["1  Before touching a patient", "2  Before a clean or aseptic procedure", "3  After body-fluid exposure risk", "4  After touching a patient", "5  After touching patient surroundings"]
    y = 920
    for m in moments:
        d.rounded_rectangle((200, y, W - 200, y + 135), 30, fill=LIGHT); d.text((260, y + 28), m, font=font(True, 70), fill=NAVY); y += 160
    centered(d, "HOW TO RUB OR WASH", 1830, font(True, 100), TEAL)
    steps = ["Wet hands and apply soap or rub; cover all surfaces", "Palm to palm", "Right palm over left back of hand, and left over right", "Palm to palm with fingers interlaced",
             "Backs of fingers to opposing palms with fingers interlocked", "Rotate each thumb in the clasped palm", "Rotate fingertips in the opposite palm; clean wrists"]
    y = 1990
    for i, s in enumerate(steps):
        d.ellipse((200, y, 300, y + 100), fill=TEAL); d.text((250 - d.textlength(str(i), font=font(True, 62)) / 2, y + 16), str(i) if i else "•", font=font(True, 62), fill=WHITE)
        d.text((340, y + 16), s, font=font(False, 62), fill=BLACK); y += 125
    centered(d, "Alcohol-based hand rub: 20 to 30 seconds  ·  Soap and water: 40 to 60 seconds", 2960, font(True, 60), NAVY)
    centered(d, "Based on the WHO hand hygiene guidance. Add your hospital's policy details.", 3130, font(False, 54), GREY)
    return im


def sign_bmw():
    im, d = base("BIOMEDICAL WASTE", NAVY)
    centered(d, "SEGREGATE WASTE AT SOURCE", 460, font(True, 120), NAVY)
    centered(d, "Colour-coded containers as per the Bio-Medical Waste Management Rules, 2016 (as amended). Check the current schedule for details.", 690, font(False, 58), GREY)
    cats = [("YELLOW", (245, 200, 0), BLACK, "Human anatomical waste, soiled dressings and cotton, expired or discarded medicines, chemical waste, microbiology and lab waste", "Incineration / deep burial / as per rules"),
            ("RED", RED, WHITE, "Contaminated recyclable plastic: tubing, bottles, IV sets, catheters, urine bags, syringes without needle, gloves", "Autoclave / microwave / shredding"),
            ("WHITE", (235, 235, 235), BLACK, "White (translucent) container. Waste sharps: needles, syringes with fixed needles, scalpels, blades, metal items", "Autoclave, then shredding or encapsulation"),
            ("BLUE", BLUE, WHITE, "Glassware: broken or discarded glass, vials and ampoules; metallic body implants", "Disinfection / autoclave and recycling")]
    y = 960
    for name, col, fg, what, treat in cats:
        d.rounded_rectangle((140, y, 800, y + 460), 40, fill=col, outline=GREY, width=5)
        f = font(True, 80 if len(name) > 7 else 120); d.text((470 - d.textlength(name, font=f) / 2, y + 190), name, font=f, fill=fg)
        text_block(d, what, 880, y + 30, font(False, 62), BLACK, W - 1020, "l", 1.15)
        text_block(d, "Treatment: " + treat, 880, y + 330, font(True, 54), NAVY, W - 1020, "l", 1.1)
        y += 520
    centered(d, "Never mix waste categories. Never recap, bend or break needles. Report needle-stick injuries immediately.", 3070, font(True, 62), RED)
    return im


def trefoil(d, cx, cy, r, color=(0, 0, 0)):
    for k in range(3):
        a0 = -90 + k * 120 - 30
        d.pieslice((cx - r, cy - r, cx + r, cy + r), a0, a0 + 60, fill=color)
    d.ellipse((cx - r * .16, cy - r * .16, cx + r * .16, cy + r * .16), fill=color)


def sign_radiation():
    im, d = base("RADIATION", YELLOW)
    d.rectangle((0, 0, W, 360), fill=YELLOW)
    d.text((110, 90), "[Hospital name / logo]", font=font(False, 56), fill=BLACK)
    f = font(True, 130); t = "RADIATION"; d.text((W - 110 - d.textlength(t, font=f), 105), t, font=f, fill=BLACK)
    cx, cy = W // 2, 1050
    d.polygon([(cx, cy - 620), (cx + 640, cy + 480), (cx - 640, cy + 480)], fill=YELLOW, outline=BLACK, width=40)
    trefoil(d, cx, cy + 90, 300, color=(200, 20, 120))
    centered(d, "CAUTION", 1800, font(True, 260), BLACK)
    centered(d, "RADIATION AREA: X-RAY / CT", 2080, font(True, 130), BLACK)
    d.rounded_rectangle((200, 2330, W - 200, 2900), 50, outline=BLACK, width=10)
    text_block(d, "If you are pregnant or think you may be pregnant, tell the radiographer or doctor BEFORE the examination.", 260, 2390, font(True, 92), (160, 20, 90), W - 520, "c", 1.2)
    centered(d, "Authorised persons only. Do not enter while the red light is on.", 3060, font(True, 70), NAVY)
    centered(d, "Registration / licence no.: ______________   RSO: ______________", 3220, font(False, 56), GREY)
    return im


def sign_wayfinding():
    im, d = base("WAYFINDING", NAVY)
    centered(d, "DIRECTIONAL SIGN SET", 430, font(True, 140), NAVY)
    centered(d, "Cut out and mount, or edit the wording and print larger. Choose the arrow direction for each location.", 640, font(False, 56), GREY)
    items = [("OPD", "right"), ("EMERGENCY", "left"), ("PHARMACY", "right"), ("LABORATORY", "up"), ("RADIOLOGY", "left"), ("BILLING", "right"), ("RECEPTION", "up"), ("TOILETS", "right"),
             ("LIFT", "left"), ("STAIRS", "up"), ("EXIT", "right"), ("CANTEEN", "down")]
    tw, th = 1100, 380
    for i, (name, dirn) in enumerate(items):
        col, row = i % 2, i // 2
        x = 120 + col * (tw + 40); y = 790 + row * (th + 40)
        d.rounded_rectangle((x, y, x + tw, y + th), 40, fill=BLUE if name not in ("EXIT", "EMERGENCY") else (GREEN if name == "EXIT" else RED))
        f = font(True, 100 if len(name) < 9 else 78); d.text((x + 60, y + th / 2 - f.size / 2 - 8), name, font=f, fill=WHITE)
        arrow(d, x + tw - 150, y + th / 2, 95, dirn, WHITE)
    return im


def wheelchair(d, cx, cy, s, fill):
    d.ellipse((cx - s * .08, cy - s * .75, cx + s * .12, cy - s * .55), fill=fill)       # head
    d.line((cx, cy - s * .5, cx, cy + s * .1), fill=fill, width=int(s * .09))              # torso
    d.line((cx, cy - s * .15, cx + s * .35, cy - s * .15), fill=fill, width=int(s * .08))  # arm
    d.line((cx, cy + s * .1, cx + s * .45, cy + s * .1), fill=fill, width=int(s * .09))    # thigh
    d.line((cx + s * .45, cy + s * .1, cx + s * .55, cy + s * .55), fill=fill, width=int(s * .09))  # shin
    d.arc((cx - s * .55, cy - s * .05, cx + s * .35, cy + s * .8), 40, 330, fill=fill, width=int(s * .09))  # wheel


def sign_accessibility():
    im, d = base("ACCESSIBILITY", BLUE)
    centered(d, "ACCESSIBILITY SIGN SET", 430, font(True, 140), NAVY)
    centered(d, "Use the international symbol of access. Place signs at 1.4 to 1.6 m height with high-contrast lettering. Add tactile / braille signs where required.", 640, font(False, 54), GREY)
    items = ["Accessible entrance", "Accessible toilet", "Ramp", "Lift (with audio and braille)", "Accessible parking", "Assistance desk"]
    tw, th = 1100, 760
    for i, name in enumerate(items):
        col, row = i % 2, i // 2
        x = 120 + col * (tw + 40); y = 820 + row * (th + 60)
        d.rounded_rectangle((x, y, x + tw, y + th), 40, fill=BLUE)
        wheelchair(d, x + tw // 2, y + 280, 320, WHITE)
        f = font(True, 70); lines = wrap(d, name, f, tw - 100); yy = y + 560
        for ln in lines:
            d.text((x + (tw - d.textlength(ln, font=f)) / 2, yy), ln, font=f, fill=WHITE); yy += 85
    return im


POSTERS = {
    "sgn-no-smoking": ("No Smoking Notice", sign_no_smoking), "sgn-pcpndt": ("PC-PNDT Sex Determination Notice", sign_pcpndt),
    "sgn-rights": ("Patient Rights and Responsibilities", sign_rights), "sgn-fire-exit": ("Fire Exit and Evacuation Plan", sign_fire),
    "sgn-code": ("Emergency Codes Chart", sign_codes), "sgn-hand-hygiene": ("Hand Hygiene Steps", sign_hand_hygiene),
    "sgn-bmw": ("Biomedical Waste Segregation Chart", sign_bmw), "sgn-radiation": ("Radiation Warning Signs", sign_radiation),
    "sgn-wayfinding": ("Directional and Wayfinding Pack", sign_wayfinding), "sgn-accessibility": ("Accessibility Signage", sign_accessibility),
}

BOARDS = {
    "sgn-registration-display": {"id": "sgn-registration-display", "title": "Licence and Registration Display Board", "formno": "Display board: VRC/S/01 · Rev 00", "orient": "L", "kinds": ["pdf", "docx"],
        "blocks": [("note", "Display a legible copy of each current licence beside this board, or mount this board at reception with the numbers filled in. Update it when licences are renewed."),
                   ("rows", ["Licence / registration", "Number", "Issuing authority", "Valid from", "Valid until", "Displayed at"],
                    [[x, "", "", "", "", ""] for x in ["Clinical establishment / nursing home registration", "Fire NOC", "Biomedical waste authorisation", "Pollution control consent (if applicable)", "Pharmacy drug licence",
                                                    "AERB registration (radiology)", "PC-PNDT registration (ultrasound)", "Lift licence", "Electrical installation approval", "FSSAI licence (kitchen / canteen)", "Trade / health licence", "NABH accreditation (if any)",
                                                    "Insurance: public liability / professional indemnity", ""]], [3, 1.2, 2, 1, 1, 1.4]),
                   ("f", ["Updated on", "Updated by"])]},
    "sgn-tariff": {"id": "sgn-tariff", "title": "Rate List / Tariff Display", "formno": "Display board: VRC/S/02 · Rev 00", "orient": "P", "kinds": ["pdf", "docx"],
        "blocks": [("f", ["Rate list effective from", "Approved by"]), ("note", "Display the current rates at reception and billing, in English and the local language. Revise the date and approvals each time rates change. All amounts in Indian rupees (Rs.)."),
                   ("h", "OPD and consultation"), ("tbl", ["Service", "Rate (Rs.)", "Notes"], 6, [4, 1.2, 3]),
                   ("h", "Room and bed charges (per day)"), ("tbl", ["Category", "Rate (Rs.)", "Includes"], 6, [3, 1.2, 4]),
                   ("h", "Procedures, packages and investigations"), ("tbl", ["Service / package", "Rate (Rs.)", "Inclusions and exclusions"], 10, [4, 1.2, 3.5]),
                   ("note", "Taxes, consumables, implants and medicines are charged as per the hospital's policy unless stated as included. Estimates are indicative; final bills depend on the actual treatment given. Ask billing for a detailed estimate.")]},
    "sgn-services": {"id": "sgn-services", "title": "Scope of Services Board", "formno": "Display board: VRC/S/03 · Rev 00", "orient": "P", "kinds": ["pdf", "docx"],
        "blocks": [("f", ["Hospital emergency number (24 x 7)", "Ambulance number"]),
                   ("rows", ["Department", "Services offered", "OPD / service timings", "Contact (ext.)"],
                    [["Emergency and trauma", "", "24 x 7", ""], ["General medicine", "", "", ""], ["General surgery", "", "", ""], ["Obstetrics and gynaecology", "", "", ""], ["Paediatrics and neonatology", "", "", ""],
                     ["Orthopaedics", "", "", ""], ["Critical care (ICU / HDU)", "", "24 x 7", ""], ["Operation theatres", "", "", ""], ["Laboratory", "", "", ""], ["Radiology and imaging", "", "", ""], ["Pharmacy", "", "", ""], ["Physiotherapy and rehabilitation", "", "", ""], ["", "", "", ""]],
                    [2, 3.4, 1.7, 1]),
                   ("note", "Update this board whenever services or timings change. Display only the services the hospital is registered and equipped to provide.")]},
    "sgn-grievance": {"id": "sgn-grievance", "title": "Grievance Redressal Display", "formno": "Display board: VRC/S/04 · Rev 00", "orient": "P", "kinds": ["pdf", "docx"],
        "blocks": [("p", "We want to hear from you. If you have a complaint, suggestion or concern about your care or experience, please tell us. Complaints will be handled fairly, in confidence, and without affecting your treatment."),
                   ("h", "How to reach us"), ("bul", ["Speak to your nurse or the ward in-charge at once", "Contact the patient relations / grievance officer listed below", "Use the feedback form or complaint box at reception", "Call or e-mail the numbers below"]),
                   ("h", "Escalation levels"),
                   ("rows", ["Level", "Contact person and designation", "Phone", "E-mail", "Response time"],
                    [["1  Ward / department in-charge", "", "", "", "Same day"], ["2  Patient relations / grievance officer", "", "", "", ""], ["3  Medical director / head of operations", "", "", "", ""], ["4  Hospital management / owner", "", "", "", ""]], [2.4, 2.6, 1.1, 1.6, 1.1]),
                   ("h", "If your complaint is not resolved"),
                   ("p", "You may approach the state health department or clinical-establishment authority, the medical council for matters involving a doctor, or the consumer helpline and consumer forum. Add the contact details that apply in your state below."),
                   ("f", ["State health department / authority", "Phone / e-mail"]), ("f", ["Consumer helpline", "Local consumer forum"]),
                   ("note", "Display this board where patients and visitors can read it. Keep a register of complaints, actions taken and closure dates.")]},
}
