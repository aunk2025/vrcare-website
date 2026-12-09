# Content for the VR Care Hospital Resource Centre (Phase 1).
# Each resource needs a unique "id" — the same id goes in the "Files" tab of the Google Sheet.

SITE = {
    "base": "https://www.vrcare.in",
    "phone": "+91 93263 30109",
    "phone_link": "tel:+919326330109",
    "whatsapp": "https://wa.me/919326330109",
    "email": "info@vrcare.in",
    "logo": "https://www.vrcare.in/logo.png",
    "last_reviewed": "December 2026",
}

TAGS = {
    "statutory": ("Statutory", "Required by law or a regulatory authority"),
    "accreditation": ("Accreditation", "Needed to show compliance with the applicable NABH standard"),
    "recommended": ("Recommended", "Good operational practice, not expressly mandatory"),
}

CATEGORIES = [
    {
        "slug": "hospital-forms",
        "title": "Hospital Forms and Formats",
        "short": "Clinical, nursing, OT and quality forms",
        "icon": "📋",
        "meta": "Free hospital forms and formats for India — patient assessment, nursing, OT, discharge, incident reporting and more. PDF and editable Word versions.",
        "intro": "Ready-to-use clinical and administrative formats for Indian hospitals. Each form includes the medico-legal fields auditors look for, a form number and a revision date. Download the PDF, or the editable Word version to add your hospital's name and numbering.",
        "groups": [
            ("Patient assessment and admission", [
                ("frm-admission", "Patient Admission Form", "Demographics, attendant details, payer type and admission consent link.", "Front office", "At admission", ["PDF", "DOCX"], "recommended"),
                ("frm-doctor-initial", "Doctor's Initial Assessment", "History, examination, provisional diagnosis and care plan, with timing fields.", "Admitting doctor", "Within the defined time of admission", ["PDF", "DOCX"], "accreditation"),
                ("frm-nursing-initial", "Nursing Initial Assessment", "Vitals, allergies, pain, nutrition and fall-risk screening.", "Staff nurse", "On arrival in the ward", ["PDF", "DOCX"], "accreditation"),
            ]),
            ("Ongoing care", [
                ("frm-vitals", "Vital Signs and TPR Chart", "Shift-wise vitals with escalation triggers.", "Staff nurse", "Every shift / as ordered", ["PDF", "XLSX"], "recommended"),
                ("frm-mar", "Medication Administration Record", "Drug, dose, route, time and nurse signature in one chart.", "Staff nurse", "Each dose given", ["PDF", "DOCX"], "accreditation"),
                ("frm-fall-risk", "Fall Risk Assessment (Morse Scale)", "Scored screening with prevention actions by risk level.", "Staff nurse", "Admission, transfer, change in condition", ["PDF", "DOCX"], "accreditation"),
                ("frm-braden", "Pressure Injury Risk (Braden Scale)", "Scored skin-risk assessment with a turning schedule.", "Staff nurse", "Admission and daily for at-risk patients", ["PDF", "DOCX"], "recommended"),
            ]),
            ("OT and procedures", [
                ("frm-preop", "Pre-operative Checklist", "Investigations, consent, site marking, fasting and jewellery removal.", "Ward nurse / OT nurse", "Before shifting to OT", ["PDF", "DOCX"], "accreditation"),
                ("frm-surgical-safety", "Surgical Safety Checklist", "Sign-in, time-out and sign-out format based on the WHO model.", "OT team", "Every surgery", ["PDF", "DOCX"], "accreditation"),
            ]),
            ("Discharge, transfer and quality", [
                ("frm-discharge", "Discharge Summary", "Diagnosis, treatment, medicines on discharge, follow-up and red-flag signs.", "Treating doctor", "At discharge", ["PDF", "DOCX"], "accreditation"),
                ("frm-transfer", "Patient Transfer Form", "Inter-department and inter-hospital handover with clinical summary.", "Transferring doctor / nurse", "Every transfer", ["PDF", "DOCX"], "accreditation"),
                ("frm-incident", "Incident Reporting Form", "Non-punitive reporting of incidents, near misses and sentinel events.", "Any staff member", "As soon as an incident is noticed", ["PDF", "DOCX"], "accreditation"),
                ("frm-feedback", "Patient Feedback Form", "Short satisfaction survey for OPD and IPD.", "Patient / attendant", "At discharge or OPD exit", ["PDF", "DOCX"], "recommended"),
            ]),
        ],
    },
    {
        "slug": "hospital-consent-forms",
        "title": "Hospital Consent Forms",
        "short": "Admission, surgery, anaesthesia, high-risk and refusal",
        "icon": "✍️",
        "meta": "Hospital consent form templates for India — general, surgical, anaesthesia, high-risk, blood transfusion, ICU, LAMA/DAMA and telemedicine.",
        "intro": "Reference consent templates covering the common situations in an Indian hospital. Each form explains the procedure, risks, alternatives and the patient's right to refuse, with space for a witness and interpreter.",
        "notice": "These are reference templates. Review them against your state's laws, your speciality and the languages your patients speak before use. Consent should be taken in a language the patient understands.",
        "groups": [
            ("General", [
                ("cns-general", "General Admission Consent", "Consent for routine examination, investigations and treatment.", "Front office / admitting nurse", "At admission", ["PDF", "DOCX"], "accreditation"),
                ("cns-photo-data", "Photography and Data-Use Consent", "Clinical photography, teaching and data sharing permissions.", "Treating team", "Before photos or data use", ["PDF", "DOCX"], "recommended"),
                ("cns-telemedicine", "Telemedicine Consent", "Consent for teleconsultation, its limits and data handling.", "Consulting doctor", "Before the first teleconsultation", ["PDF", "DOCX"], "recommended"),
            ]),
            ("Surgery and procedures", [
                ("cns-surgical", "Surgical Consent", "Procedure, expected benefits, risks, alternatives and surgeon details.", "Operating surgeon", "Before surgery", ["PDF", "DOCX"], "accreditation"),
                ("cns-anaesthesia", "Anaesthesia Consent", "Type of anaesthesia and its specific risks.", "Anaesthetist", "Pre-anaesthesia check-up", ["PDF", "DOCX"], "accreditation"),
                ("cns-high-risk", "High-Risk Consent", "For procedures where the risk of serious harm or death is higher.", "Treating consultant", "Before the high-risk procedure", ["PDF", "DOCX"], "accreditation"),
                ("cns-procedure", "Procedure-Specific Consent", "Template for endoscopy, central lines, biopsies and similar.", "Doing doctor", "Before the procedure", ["PDF", "DOCX"], "accreditation"),
                ("cns-blood", "Blood Transfusion Consent", "Blood and component transfusion, reactions and alternatives.", "Treating doctor", "Before the first transfusion", ["PDF", "DOCX"], "accreditation"),
            ]),
            ("Critical care", [
                ("cns-icu", "ICU Admission Consent", "Nature of ICU care, monitoring, visiting rules and expected costs.", "Intensivist", "At ICU admission", ["PDF", "DOCX"], "accreditation"),
                ("cns-ventilator", "Ventilator / Life-Support Consent", "Intubation and mechanical ventilation.", "Intensivist", "Before intubation where possible", ["PDF", "DOCX"], "accreditation"),
            ]),
            ("Refusal and discharge against advice", [
                ("cns-lama", "LAMA / DAMA Form", "Leaving against medical advice, with risks explained and acknowledged.", "Treating doctor", "When the patient leaves against advice", ["PDF", "DOCX"], "accreditation"),
                ("cns-refusal", "Refusal of Treatment", "Documented informed refusal of a specific treatment or test.", "Treating doctor", "When treatment is refused", ["PDF", "DOCX"], "accreditation"),
            ]),
        ],
    },
    {
        "slug": "hospital-registers",
        "title": "Hospital Registers List",
        "short": "Department-wise registers with owners and review frequency",
        "icon": "📚",
        "meta": "Department-wise list of hospital registers for India with purpose, owner and review frequency — front office, nursing, OT, pharmacy, BMW, maintenance and more.",
        "intro": "The registers each department should keep, who owns them and how often they should be reviewed. Download a department pack for ready-to-print register formats.",
        "groups": [
            ("Front office and medical records", [
                ("reg-admission-discharge", "Admission and Discharge Register", "Every admission, discharge, transfer and death.", "Front office in-charge", "Daily", ["PDF", "XLSX"], "recommended"),
                ("reg-mlc", "Medico-Legal Case (MLC) Register", "MLC number, police intimation and handover details.", "Casualty medical officer", "Daily", ["PDF", "XLSX"], "statutory"),
                ("reg-birth-death", "Birth and Death Register", "Events reported to the local registrar.", "Medical records", "Daily", ["PDF", "XLSX"], "statutory"),
                ("reg-mrd-issue", "Medical Record Issue Register", "Movement of files out of MRD and their return.", "MRD in-charge", "Weekly", ["PDF", "XLSX"], "recommended"),
            ]),
            ("Nursing, ICU and OT", [
                ("reg-handover", "Nursing Shift Handover Register", "Patient-wise handover between shifts.", "Ward in-charge", "Every shift", ["PDF", "XLSX"], "accreditation"),
                ("reg-crash-cart", "Crash Cart Checklist Register", "Daily check of drugs, expiry and equipment.", "Ward / ICU in-charge", "Daily and after each use", ["PDF", "XLSX"], "accreditation"),
                ("reg-ot", "OT Register", "Surgeries done, team, anaesthesia type and timings.", "OT in-charge", "Daily", ["PDF", "XLSX"], "accreditation"),
                ("reg-cssd", "CSSD Sterilisation Register", "Load details, indicators and batch traceability.", "CSSD in-charge", "Every cycle", ["PDF", "XLSX"], "accreditation"),
            ]),
            ("Pharmacy and laboratory", [
                ("reg-narcotic", "Narcotic and Psychotropic Drug Register", "Receipt, issue and balance of controlled drugs.", "Pharmacist in-charge", "Every transaction", ["PDF", "XLSX"], "statutory"),
                ("reg-high-alert", "High-Alert Medication Register", "Storage checks and double-verification records.", "Pharmacist / ward in-charge", "Daily", ["PDF", "XLSX"], "accreditation"),
                ("reg-critical-results", "Critical Results Reporting Register", "Critical values, who was told and when.", "Lab in-charge", "Every critical result", ["PDF", "XLSX"], "accreditation"),
            ]),
            ("Infection control and facility", [
                ("reg-bmw", "Biomedical Waste Register", "Category-wise waste generated and handed to the CBWTF.", "Infection control nurse", "Daily", ["PDF", "XLSX"], "statutory"),
                ("reg-hai", "Hospital-Acquired Infection Surveillance Register", "Device-related and surgical-site infections.", "Infection control nurse", "Monthly review", ["PDF", "XLSX"], "accreditation"),
                ("reg-fire-drill", "Fire Drill and Equipment Register", "Mock drills, extinguisher checks and refills.", "Safety officer", "Monthly / quarterly", ["PDF", "XLSX"], "accreditation"),
                ("reg-equipment", "Equipment Breakdown and Maintenance Register", "Complaints, downtime, PM and calibration.", "Biomedical engineer", "Weekly", ["PDF", "XLSX"], "accreditation"),
                ("reg-dg", "DG Set and Power Log Book", "Running hours, fuel and auto-changeover tests.", "Maintenance in-charge", "Daily", ["PDF", "XLSX"], "recommended"),
            ]),
        ],
    },
    {
        "slug": "hospital-signage",
        "title": "NABH Hospital Signage List",
        "short": "Statutory, patient-rights, safety and wayfinding signage",
        "icon": "🪧",
        "meta": "NABH hospital signage master list for India — statutory, patient rights, fire, infection control, biomedical waste, radiation and wayfinding signs. Print-ready downloads.",
        "intro": "A master list of the signage a hospital needs, grouped by purpose and marked by whether it is a legal requirement, an accreditation expectation or good practice. Downloads are print-ready in English; add your local language before display. Several are editable.",
        "groups": [
            ("Statutory and legal", [
                ("sgn-pcpndt", "PC-PNDT Sex Determination Notice", "Notice that sex determination is not done and is punishable.", "Radiology / USG area", "Display at all USG points", ["PDF", "PNG"], "statutory"),
                ("sgn-no-smoking", "No Smoking Notice", "No-smoking signage under tobacco control law.", "All entrances", "Permanent display", ["PDF", "PNG"], "statutory"),
                ("sgn-registration-display", "Licence and Registration Display Board", "Layout for displaying registration certificates.", "Reception", "Permanent display", ["PDF", "DOCX"], "statutory"),
                ("sgn-tariff", "Rate List / Tariff Display", "Display format for service charges.", "Reception / billing", "Update on every revision", ["PDF", "DOCX"], "statutory"),
            ]),
            ("Patient rights and information", [
                ("sgn-rights", "Patient Rights and Responsibilities", "Bilingual board listing rights and responsibilities.", "Reception, wards", "Permanent display", ["PDF", "PNG"], "accreditation"),
                ("sgn-services", "Scope of Services Board", "Services available and timings.", "Reception", "Update when services change", ["PDF", "DOCX"], "accreditation"),
                ("sgn-grievance", "Grievance Redressal Display", "Contact person and process for complaints.", "Reception, wards", "Permanent display", ["PDF", "DOCX"], "accreditation"),
            ]),
            ("Safety and infection control", [
                ("sgn-fire-exit", "Fire Exit and Evacuation Plan", "Exit signs and floor-wise evacuation maps.", "Every floor", "Permanent display", ["PDF", "PNG"], "statutory"),
                ("sgn-code", "Emergency Codes Chart", "Code Blue, Red, Pink and others with responses.", "Nursing stations", "Permanent display", ["PDF", "PNG"], "accreditation"),
                ("sgn-hand-hygiene", "Hand Hygiene Steps", "Moments and steps of hand hygiene.", "Wash basins, patient areas", "Permanent display", ["PDF", "PNG"], "accreditation"),
                ("sgn-bmw", "Biomedical Waste Segregation Chart", "Colour-coded bin guidance.", "Near every waste station", "Permanent display", ["PDF", "PNG"], "statutory"),
                ("sgn-radiation", "Radiation Warning Signs", "Radiation symbol and pregnancy caution notice.", "X-ray, CT, cath lab", "Permanent display", ["PDF", "PNG"], "statutory"),
            ]),
            ("Wayfinding and departments", [
                ("sgn-wayfinding", "Directional and Wayfinding Pack", "Floor directory, arrows and department boards.", "Throughout the building", "As per layout", ["PDF", "PNG"], "recommended"),
                ("sgn-accessibility", "Accessibility Signage", "Ramps, lifts and accessible toilets.", "Entrances and common areas", "Permanent display", ["PDF", "PNG"], "recommended"),
            ]),
        ],
    },
    {
        "slug": "hospital-registration-licences-india",
        "title": "Hospital Registration and Licence Checklist (India)",
        "short": "Licences, NOCs and registrations with documents needed",
        "icon": "🏛️",
        "meta": "Checklist of hospital licences and registrations in India — clinical establishment, fire NOC, biomedical waste, pharmacy, AERB, PC-PNDT, lift, FSSAI, labour and empanelments.",
        "intro": "The licences, approvals and registrations a hospital in India usually needs, who issues them and which ones apply to which services. Download the checklist with the document list for each.",
        "notice": "Requirements differ by state and municipality and change often. Confirm the current rules with the issuing authority for your location before applying.",
        "groups": [
            ("Core establishment approvals", [
                ("lic-clinical-establishment", "Clinical Establishment / Nursing Home Registration", "Registration under the central Clinical Establishments Act or your state's nursing-home act.", "State health department / local authority", "Before starting services; renew as per state rule", ["PDF", "DOCX"], "statutory"),
                ("lic-municipal", "Municipal Building Permissions and Occupancy", "Approved plans, occupancy certificate and trade licence.", "Municipal corporation", "Before occupation", ["PDF", "DOCX"], "statutory"),
                ("lic-fire", "Fire NOC", "Fire safety compliance certificate for the building.", "State / local fire authority", "Before occupation; periodic renewal", ["PDF", "DOCX"], "statutory"),
            ]),
            ("Environment and waste", [
                ("lic-bmw", "Biomedical Waste Authorisation", "Authorisation under the Bio-Medical Waste Management Rules.", "State Pollution Control Board", "Before generating waste", ["PDF", "DOCX"], "statutory"),
                ("lic-pcb", "Consent to Establish / Operate", "Air and water consents where applicable to the facility.", "State Pollution Control Board", "Before construction / operation", ["PDF", "DOCX"], "statutory"),
            ]),
            ("Service-specific licences", [
                ("lic-pharmacy", "Pharmacy Drug Licence", "Retail drug licence for the in-house pharmacy.", "State FDA / drugs control department", "Before dispensing", ["PDF", "DOCX"], "statutory"),
                ("lic-blood", "Blood Centre / Blood Storage Centre Licence", "Approval for blood banking or storage.", "State FDA and CDSCO", "Before starting the service", ["PDF", "DOCX"], "statutory"),
                ("lic-aerb", "AERB Registration for X-ray / CT", "Registration of radiology equipment on the AERB eLORA portal.", "Atomic Energy Regulatory Board", "Before using the equipment", ["PDF", "DOCX"], "statutory"),
                ("lic-pcpndt", "PC-PNDT Registration", "Registration for ultrasound and imaging centres.", "District Appropriate Authority", "Before USG services; periodic renewal", ["PDF", "DOCX"], "statutory"),
                ("lic-lift", "Lift Licence", "Installation and operating licence for lifts.", "State lift inspectorate", "Before use; annual renewal", ["PDF", "DOCX"], "statutory"),
                ("lic-electrical", "Electrical Installation and DG Approval", "Approval of HT installation and generator sets.", "Electrical inspectorate", "Before energising", ["PDF", "DOCX"], "statutory"),
                ("lic-fssai", "FSSAI Registration / Licence", "For the hospital kitchen or canteen.", "Food Safety Department", "Before food service", ["PDF", "DOCX"], "statutory"),
                ("lic-ambulance", "Ambulance Registration", "Vehicle registration and fitness as an ambulance.", "Regional Transport Office", "Before use", ["PDF", "DOCX"], "statutory"),
            ]),
            ("Staff and labour", [
                ("lic-labour", "Labour and Employment Registrations", "Shops and Establishments, EPF, ESIC and professional tax.", "Labour department / EPFO / ESIC", "On hiring staff", ["PDF", "DOCX"], "statutory"),
            ]),
            ("Accreditation and empanelment", [
                ("lic-nabh", "NABH Accreditation", "Entry-level or full accreditation roadmap and documents.", "NABH", "When the hospital is ready", ["PDF", "DOCX"], "recommended"),
                ("lic-pmjay", "Ayushman Bharat (PM-JAY) and Government Empanelment", "Documents for government scheme empanelment.", "State Health Agency", "As per scheme cycles", ["PDF", "DOCX"], "recommended"),
                ("lic-tpa", "Insurance and TPA Empanelment", "Documents insurers and TPAs usually ask for.", "Insurers / TPAs", "Before cashless services", ["PDF", "XLSX"], "recommended"),
            ]),
        ],
    },
    {
        "slug": "pre-opening-checklist",
        "title": "Hospital Pre-Opening Readiness Checklist",
        "short": "Room readiness, equipment, staffing and go-live checks",
        "icon": "✅",
        "meta": "Hospital pre-opening readiness checklist — licences, infrastructure, equipment, manpower, HMIS, SOPs and mock drills before go-live.",
        "intro": "The checks VR Care runs before a new hospital or new wing opens. Work through it section by section in the weeks before go-live.",
        "groups": [
            ("Checklists", [
                ("pre-master", "Pre-Opening Master Checklist", "All go-live checks in one workbook with owners and dates.", "Project head", "8–12 weeks before opening", ["XLSX", "PDF"], "recommended"),
                ("pre-room", "Room Readiness Checklist", "Room-by-room check of civil, MEP, gases, furniture and signage.", "Facility / project engineer", "Before handover of each area", ["XLSX", "PDF"], "recommended"),
                ("pre-equipment", "Equipment Installation and Commissioning Tracker", "Delivery, installation, demo, training and calibration.", "Biomedical engineer", "As equipment arrives", ["XLSX"], "recommended"),
                ("pre-manpower", "Manpower Plan and Onboarding Tracker", "Positions by department, hiring status and induction.", "HR head", "12 weeks before opening", ["XLSX"], "recommended"),
                ("pre-mock", "Mock Drill and Dry-Run Plan", "Patient-flow dry runs, code drills and billing tests.", "Quality / nursing head", "2–3 weeks before opening", ["PDF", "DOCX"], "recommended"),
            ]),
        ],
    },
]


# ---- merge: the 173-form library (10 categories, shown first) + the earlier starter templates
from forms173 import LIBRARY173
for _c in CATEGORIES:
    _c.setdefault("set", "starter")
CATEGORIES = LIBRARY173 + CATEGORIES
