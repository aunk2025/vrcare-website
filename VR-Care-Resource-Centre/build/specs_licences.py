"""Licence and registration checklists (17) and pre-opening tools (5)."""

LICENCES = {}
VERIFY = ("Requirements, forms, fees, validity and timelines differ by state, city and facility type and change often. Treat this checklist as a starting list and confirm the current "
          "rules and document list with the issuing authority before applying.")


def lic(id_, title, no, authority, applies, timing, validity, docs, steps, notes=None, xlsx=None):
    blocks = [("h", "At a glance"),
              ("rows", ["Item", "Details"], [["Issued by", authority], ["Applies to", applies], ["When to apply", timing], ["Validity / renewal", validity]], [1, 4]),
              ("note", VERIFY),
              ("h", "Documents usually required (tick when ready)"),
              ("cl", docs, ["Ready", "Remarks"]) if False else ("cl", docs, ["Done", "Remarks"]),
              ("h", "Typical process"), ("num", steps)]
    if notes:
        blocks += [("h", "Points to watch"), ("bul", notes)]
    blocks += [("h", "Application tracker"),
               ("tbl", ["Application date", "Portal / office", "Reference no.", "Status", "Inspection date", "Approved / valid from", "Valid until", "Renewal due"], 3),
               ("f", ["Responsible person", "Contact at authority"])]
    d = {"id": id_, "title": title, "formno": f"Checklist: {no} · Rev 00", "orient": "P", "blocks": blocks, "kinds": ["pdf", "docx"]}
    if xlsx:
        d["kinds"] = ["pdf", "xlsx"]; d.update(xlsx)
    LICENCES[id_] = d


lic("lic-clinical-establishment", "Clinical Establishment / Nursing Home Registration", "VRC/L/01",
    "State health department or District Registering Authority (under the Clinical Establishments (Registration and Regulation) Act, 2010 where adopted, or your state's nursing-home / clinical-establishment law)",
    "All hospitals, nursing homes, clinics and diagnostic centres", "Before the first patient is admitted or treated", "As specified in the registration; most states require periodic renewal",
    ["Application in the prescribed format, signed by the owner / authorised signatory", "Proof of identity and address of owner / partners / directors; constitution documents (partnership deed, company incorporation, trust deed)",
     "Proof of ownership or lease of the premises", "Approved building plan and completion / occupancy certificate", "Fire safety certificate / NOC", "Biomedical waste authorisation",
     "Pollution control consent (where applicable)", "List of doctors, nurses and paramedical staff with qualifications and council registration numbers", "List of equipment and facilities, bed strength and services offered",
     "Pharmacy licence and AERB registration (if these services are offered)", "Fee payment receipt", "Self-declaration of compliance with the applicable minimum standards"],
    ["Check which Act and rules apply in your state or union territory.", "Prepare the document set and confirm the fee.", "Submit the application on the portal or at the office.",
     "Respond to queries and host the inspection, if required.", "Receive the certificate and display it prominently.", "Track the validity and renew on time."],
    ["Staff registrations must be current with the state medical or nursing council.", "Services and bed strength must match what is registered. Update the registration if you add services."])

lic("lic-municipal", "Municipal Building Permissions and Occupancy", "VRC/L/02",
    "Municipal corporation / development authority / town planning department", "New hospital buildings, extensions and change of use",
    "Before construction (plan sanction) and before occupation (occupancy certificate)", "Plan sanction and occupancy are one-time; trade licence and some permissions renew periodically",
    ["Ownership documents and land-use / zoning confirmation that a hospital is permitted at the site", "Architect's drawings and structural design with registered professionals' certificates",
     "Plan sanction / building permit and commencement certificate", "Fire NOC and other departmental clearances required for plan approval", "Environmental clearance where applicable",
     "Completion certificate from the architect and structural engineer", "Occupancy / completion certificate from the authority", "Trade or health-establishment licence", "Property tax and utility connection proofs",
     "Accessibility compliance for persons with disabilities as required by the building bye-laws"],
    ["Confirm the land use and the permissible floor area ratio and height.", "Obtain sanction of building plans before starting construction.",
     "Keep approvals and any revised plans in a master file.", "Apply for the occupancy certificate after completion and necessary NOCs.", "Obtain the trade licence and display it."],
    ["Do not occupy or start services before the occupancy certificate where the rules require it.", "Deviations from the sanctioned plan can delay occupancy."])

lic("lic-fire", "Fire NOC", "VRC/L/03", "State or local fire services department", "All hospitals (requirements depend on building height, area and occupancy)",
    "At plan stage (provisional) and before occupation (final); renew as required", "Usually periodic renewal, often annual or as the authority specifies",
    ["Application form and fee", "Building plans showing fire-safety provisions (exits, staircases, refuge areas, fire lifts as applicable)", "Details of fire-fighting systems: hydrants, sprinklers, alarm and detection, extinguishers, water storage and pumps",
     "Installation and test certificates from licensed agencies", "Electrical safety certificate", "Fire evacuation plan and floor-wise exit plans", "Fire-safety officer / team details and staff training records", "Previous NOC and renewal receipts (if any)"],
    ["Check the fire-safety code and local rules that apply to your building category.", "Obtain the provisional NOC at the plan stage.", "Complete installations and get them tested and certified.",
     "Apply for the final NOC and host the inspection.", "Keep fire equipment serviced and run regular drills."],
    ["Keep exits unobstructed and signage lit and visible.", "Record drills and equipment checks (see the Fire Drill and Equipment Register)."])

lic("lic-bmw", "Biomedical Waste Authorisation", "VRC/L/04", "State Pollution Control Board / Pollution Control Committee (under the Bio-Medical Waste Management Rules, 2016, as amended)",
    "Every health-care facility that generates biomedical waste", "Before starting operations", "Authorisation is time-bound; apply for renewal before expiry",
    ["Application in the prescribed form with fee", "Details of the facility: bed count, services, waste categories and quantities expected", "Agreement with an authorised common biomedical waste treatment facility (CBWTF)",
     "Waste management plan and standard operating procedures", "Training records for staff handling waste, and immunisation of waste handlers", "Details of the in-house waste storage area and colour-coded bins",
     "Previous authorisation and annual report (for renewals)"],
    ["Identify the CBWTF serving your area and sign an agreement.", "Submit the application to the SPCB with the required documents.", "Receive the authorisation and display it.",
     "Segregate waste at source as per colour codes and keep records.", "File the annual report by the due date and renew on time."],
    ["Maintain the Biomedical Waste Register daily.", "Report accidents and spills as required by the Rules."])

lic("lic-pcb", "Consent to Establish / Operate", "VRC/L/05", "State Pollution Control Board / Pollution Control Committee (Water and Air Acts)",
    "Hospitals in categories that need consent, depending on the pollution category and bed strength set by your state", "Consent to Establish before construction; Consent to Operate before operations", "Valid for the period stated; renew before expiry",
    ["Application form and fee", "Site plan and layout; land-use permission", "Water supply source and quantity; sewage treatment plant details", "Air emission details for the DG set and incinerator, if any",
     "Effluent and emission test reports", "Biomedical waste authorisation or application proof", "Fire NOC and building permissions (as required by the Board)"],
    ["Confirm whether your hospital falls in a category that requires consent.", "Apply for Consent to Establish before civil works.", "Install the treatment systems and pollution-control measures.",
     "Apply for Consent to Operate before starting operations.", "Renew and submit returns as conditioned."], ["Check conditions attached to the consent and comply with monitoring requirements."])

lic("lic-pharmacy", "Pharmacy Drug Licence", "VRC/L/06", "State Drugs Control Department / FDA (under the Drugs and Cosmetics Act and Rules)", "In-house or retail pharmacy dispensing medicines",
    "Before the pharmacy begins sale or dispensing", "Retained subject to annual fees; renewal as the authority specifies",
    ["Application for a retail sale licence with fee", "Proof of premises (ownership / lease) and layout plan showing the required area", "Constitution documents of the applicant firm / company",
     "Registered pharmacist's qualification, registration certificate and appointment letter / affidavit", "Refrigerator and storage facility details", "Narcotic / psychotropic licence, if such drugs will be stocked",
     "Previous licence and renewal receipt (if any)"],
    ["Confirm the licence types you need (retail, wholesale, narcotics, schedule H1).", "Appoint a registered pharmacist.", "Submit the application and host the inspection.", "Display the licence and keep the pharmacist present during working hours."],
    ["Maintain the registers required for scheduled and controlled drugs.", "Narcotic and psychotropic drugs need separate authorisation and records."])

lic("lic-blood", "Blood Centre / Blood Storage Centre Licence", "VRC/L/07", "State licensing authority (drugs control) with the Central Drugs Standard Control Organisation (CDSCO)", "Hospitals running a blood bank or a blood storage centre",
    "Before collecting, processing or storing blood", "Licence is time-bound; renew before expiry",
    ["Application with fee", "Proof of premises and layout meeting the prescribed space and zoning", "Qualified medical officer (registration, experience) and technical staff details", "Equipment list: refrigerators, freezers, centrifuges, cell counters, and their calibration records",
     "Standard operating procedures and quality manual", "Screening and testing arrangements for transfusion-transmissible infections", "Biomedical waste and fire clearances"],
    ["Confirm whether you need a blood bank or only a storage centre.", "Meet the staff, space and equipment standards prescribed in the Drugs and Cosmetics Rules.", "Apply and host the joint inspection.", "Keep stock, issue and discard records in the prescribed formats."],
    ["Blood storage centres have limits on what they may do; check the conditions of your licence."])

lic("lic-aerb", "AERB Registration for X-ray / CT", "VRC/L/08", "Atomic Energy Regulatory Board (AERB), through the eLORA portal", "Hospitals using X-ray, CT, cath lab, mammography, dental X-ray and other radiation equipment",
    "Before the equipment is put into use", "Licence / registration validity per equipment type; renew before expiry",
    ["Registration on the AERB eLORA portal", "Equipment details and proof that it is type-approved / of approved make", "Layout and shielding design approved by AERB where required (for example CT, cath lab)", "Radiological safety officer (RSO) nomination and certificate, where required",
     "Personnel monitoring (TLD / dosimeter) arrangements for staff", "Quality assurance test report by an authorised agency", "Safety procedures, emergency plan and signage", "Previous licence and renewal receipt (if any)"],
    ["Register on eLORA and choose the equipment category.", "Submit layout and shielding approval requests where required.", "Appoint the RSO and arrange personnel monitoring.", "Complete the QA tests and submit documents.", "Receive the licence and display radiation warning signs."],
    ["Display the Radiation Warning signs and the pregnancy caution notice."])

lic("lic-pcpndt", "PC-PNDT Registration", "VRC/L/09", "District Appropriate Authority (under the Pre-Conception and Pre-Natal Diagnostic Techniques Act, 1994)", "Every ultrasound, imaging or genetic clinic that can determine the sex of a foetus",
    "Before any ultrasound service begins", "Certificate valid for the period stated; apply for renewal before expiry",
    ["Application in the prescribed form (Form A) with fee", "Qualification, registration and experience certificates of the doctor performing ultrasound", "Details and invoice of each ultrasound machine, with serial numbers", "Proof of premises",
     "Undertaking to comply with the Act and the Rules", "Display of the registration certificate and the prohibition notice", "Record-keeping in the prescribed forms (for example Form F for each procedure) and monthly reports to the authority"],
    ["Apply to the District Appropriate Authority with documents.", "Respond to queries and host the inspection.", "Receive the certificate and display it with the PC-PNDT notice.", "Maintain all records as required and report on time."],
    ["Display the PC-PNDT Sex Determination Notice at every ultrasound point.", "Records are subject to inspection; keep them complete and legible."])

lic("lic-lift", "Lift Licence", "VRC/L/10", "State lift inspectorate / electrical inspector (as per your state's Lifts Act or rules)", "Passenger, bed and goods lifts and escalators",
    "Before the lift is put into use", "Periodic renewal, often annual, with an inspection",
    ["Application with fee", "Installation drawings and specifications", "Installer's / manufacturer's completion and test certificates", "Annual maintenance contract with an authorised agency", "Previous licence and inspection report (for renewals)"],
    ["Confirm the rules for lifts in your state.", "Apply after installation and testing.", "Host the inspection.", "Display the licence in the lift car and renew on time."],
    ["Bed lifts should meet hospital needs for size and emergency power backup."])

lic("lic-electrical", "Electrical Installation and DG Approval", "VRC/L/11", "State electrical inspectorate (Chief Electrical Inspector)", "High-tension and large low-tension installations, transformers, and generator sets",
    "Before the installation is energised", "Periodic inspection and renewal as the inspectorate requires",
    ["Application with fee", "Single-line diagram and layout drawings", "Test reports: earth resistance, insulation, and protection settings", "Licensed electrical contractor and supervisor details", "DG set details with the manufacturer's certificate and emission certificate where applicable", "Fire safety clearance for the electrical room"],
    ["Prepare drawings and have the installation tested.", "Apply to the electrical inspectorate.", "Host the inspection and clear observations.", "Energise only after approval and keep records of periodic tests."],
    ["Keep the DG log book updated (see the DG Set and Power Log Book)."])

lic("lic-fssai", "FSSAI Registration / Licence", "VRC/L/12", "Food Safety and Standards Authority of India (State / Central licensing authority)", "Hospital kitchen, canteen or any food business on the premises",
    "Before food is prepared or served", "Valid for the period chosen (usually 1 to 5 years); renew before expiry",
    ["Application for registration (Form A) or licence (Form B), as applicable to your scale", "Photo ID and proof of address of the applicant", "Proof of premises and layout of the kitchen", "List of food products or menu and a food-safety management plan", "Water test report",
     "Medical fitness certificates of food handlers", "NOC from the municipal authority, where required", "Fee payment receipt"],
    ["Confirm whether you need registration or a state / central licence.", "Apply on the FSSAI portal with documents.", "Host the inspection, if any.", "Display the licence and keep hygiene and pest-control records."],
    ["Display the licence number on bills and menus where required."])

lic("lic-ambulance", "Ambulance Registration", "VRC/L/13", "Regional Transport Office (RTO) and state transport authority", "Hospitals operating their own ambulances",
    "Before the vehicle is used as an ambulance", "Registration and fitness certificates renew as for commercial vehicles",
    ["Vehicle registration certificate and insurance", "Approval of the ambulance conversion / body build as per the applicable standard (for example AIS-125)", "Fitness certificate and permit, if required", "Driver's licence, badge and training records",
     "Equipment and medicines list for the ambulance type (basic or advanced life support)", "Emergency contact and dispatch procedure"],
    ["Choose the ambulance type and standard.", "Complete conversion with an approved builder.", "Get the vehicle inspected and registered as an ambulance.", "Keep equipment checked and records of each trip."],
    ["Check the ambulance daily using a stock and equipment checklist."])

lic("lic-labour", "Labour and Employment Registrations", "VRC/L/14", "State labour department, EPFO, ESIC and state tax authorities", "Hospitals with employees (thresholds vary by law)",
    "On hiring staff, and when the thresholds for each law are crossed", "Registrations are continuing; returns and contributions are periodic",
    ["Shops and Establishments registration", "EPF registration (applies above the employee threshold prescribed in the Act)", "ESIC registration (applies above the employee and wage thresholds prescribed in the Act)", "Professional tax registration (in states where it applies)",
     "Contract labour registration and licence for the principal employer and contractors, where applicable", "Gratuity, bonus and minimum-wage compliance records", "Posters, registers and returns required by the applicable labour laws"],
    ["List the labour laws that apply to your headcount and state.", "Register under each law before or soon after hiring.", "Maintain registers, pay contributions and file returns on time.", "Review changes in labour codes with a labour-law adviser."],
    ["Labour law is changing; confirm current thresholds and procedures with a qualified adviser."])

lic("lic-nabh", "NABH Accreditation", "VRC/L/15", "National Accreditation Board for Hospitals and Healthcare Providers (NABH)", "Hospitals and healthcare organisations seeking accreditation",
    "When core systems, staffing and records have been running reliably", "Accreditation is for a fixed term with surveillance; refer to the NABH programme for current terms",
    ["Valid clinical establishment registration and statutory licences", "Gap assessment against the current NABH hospital standards", "SOPs, policies and quality manual", "Staff credentials, privileging and training records",
     "Patient safety, infection control and incident records", "Medication safety and equipment calibration records", "Quality indicators and management review minutes", "Application and fee as per the NABH programme"],
    ["Download the current NABH standards and programme documents.", "Run a gap assessment and appoint a quality team.", "Implement the SOPs and train staff.", "Run internal audits and a mock assessment.",
     "Apply to NABH and prepare for the assessment.", "Close non-conformities and maintain compliance after accreditation."],
    ["Accreditation does not replace statutory licences.", "Use only the current standards edition published by NABH."])

lic("lic-pmjay", "Ayushman Bharat (PM-JAY) and Government Empanelment", "VRC/L/16", "State Health Agency / National Health Authority (through the hospital empanelment portal)", "Hospitals seeking to treat beneficiaries of government health schemes",
    "When you meet the scheme's criteria and want to serve scheme patients", "Empanelment is subject to periodic review; follow the scheme's guidelines",
    ["Clinical establishment registration and other statutory licences", "Details of bed strength, specialities, and number of staff", "PAN, GST and bank account details", "List of doctors with registration numbers and specialist qualifications", "Equipment and infrastructure details with photographs",
     "Fire safety and biomedical waste clearances", "NABH or other accreditation certificates (if any)", "Signed agreement / undertaking as required by the scheme"],
    ["Check scheme criteria for your location and speciality.", "Apply on the empanelment portal with documents.", "Host the verification or inspection.", "Sign the agreement and train the staff on the claims process.", "Submit claims within the permitted time and track rejections."],
    ["Different state schemes have their own packages and rules; read them before applying."])

lic("lic-tpa", "Insurance and TPA Empanelment", "VRC/L/17", "Insurance companies and TPAs", "Hospitals offering cashless treatment to insured patients",
    "Before offering cashless services", "As per each agreement; rates and terms are usually reviewed periodically",
    ["Clinical establishment registration and statutory licences", "PAN, GST, and cancelled cheque / bank details", "Tariff / rate card for services, rooms and packages", "List of specialists with registration numbers",
     "Infrastructure, bed and ICU / OT details, with photographs", "NABH / NABL certificates (if any)", "Hospital letterhead, authorised signatory and contact persons for claims", "Signed agreement (MoU) with each insurer or TPA"],
    ["List the insurers and TPAs important for your patient mix.", "Submit the empanelment documents with the tariff.", "Negotiate rates and package terms.", "Sign the agreement and register on each payer's portal.", "Train the TPA desk on pre-authorisation and claim documentation."],
    ["Keep a payer-wise tracker for agreements, rates, validity and renewal dates.", "Check turnaround time and claim rejection reasons for each payer."],
    xlsx={"tables": [("Empanelment tracker", ["S.No", "Insurer / TPA", "Contact person & phone", "Documents submitted on", "Tariff / rate card submitted", "Rates agreed on", "MoU signed on", "Valid until", "Portal login owner", "Pre-auth turnaround (hrs)", "Status", "Remarks"], 60,
                          [6, 26, 22, 16, 16, 14, 14, 12, 18, 14, 14, 30], None, {"Status": ["Not started", "Applied", "Under review", "Negotiating", "Empanelled", "Rejected", "Renewal due"]}),
                         ("Document checklist", ["Document", "Insurer / TPA", "Ready (Y/N)", "Date sent", "Remarks"], 40, [40, 24, 12, 14, 30])],
          "info": ["Use this workbook to track empanelment with insurers and TPAs.", VERIFY]})

# ------------------------------------------------------------------ PRE-OPENING
PRE = {}


def pre_master():
    sections = [
        ("Licences and legal", ["Clinical establishment registration", "Fire NOC (final)", "Biomedical waste authorisation and CBWTF agreement", "Pollution control consents (if applicable)", "Pharmacy drug licence", "AERB registration for radiology equipment",
                                "PC-PNDT registration (if ultrasound is offered)", "Lift and electrical inspectorate approvals", "FSSAI licence for the kitchen / canteen", "Labour registrations (EPF, ESIC, Shops and Establishments)", "Insurance: building, equipment, professional indemnity, public liability"]),
        ("Infrastructure and utilities", ["Occupancy / completion certificate", "Power: transformer, DG set, UPS, and changeover tested", "Water supply and storage, sewage treatment plant", "Medical gas pipeline and manifold tested and certified",
                                          "HVAC and OT air-handling validated", "Fire detection, alarm, hydrant and sprinkler systems tested", "Nurse call system, CCTV and access control", "Lifts commissioned", "Signage installed (statutory, wayfinding, safety)", "Housekeeping, laundry and CSSD areas ready"]),
        ("Equipment", ["Equipment list finalised against the service plan", "All equipment delivered, installed and tested", "User training done by vendors", "Calibration and safety tests completed and recorded", "AMC / CMC in place for critical equipment", "Biomedical equipment register created"]),
        ("People", ["Organisation chart and department-wise manpower plan approved", "Key leaders appointed (medical director, nursing head, operations head, quality head)", "Doctors onboarded; privileging completed", "Nurses, technicians and support staff recruited",
                    "Credentials and registrations verified", "Induction and department orientation completed", "Duty rosters for the first month prepared", "Competency sign-off for critical skills (BLS, ACLS where required)"]),
        ("Clinical processes and quality", ["Patient journey maps for OPD, IPD, emergency and diagnostics approved", "SOPs approved and issued to departments", "Consent forms, clinical forms and registers printed", "Infection control programme and hand-hygiene stations ready",
                                            "Medication management policy and high-alert medicine list", "Emergency codes and response plan defined", "Incident reporting and patient-safety process live", "Quality indicators defined"]),
        ("Pharmacy, stores and supply chain", ["Formulary and consumables list finalised", "Vendor contracts and purchase process set up", "Opening stock received and verified", "Storage, cold chain and expiry controls ready", "Narcotics and controlled-drug procedures ready"]),
        ("Laboratory and radiology", ["Test menu and reporting formats finalised", "Sample collection and transport process defined", "Critical value reporting process in place", "Radiology protocols and radiation-safety measures ready", "Internal quality control and external quality assessment enrolment"]),
        ("IT, HMIS and billing", ["HMIS configured: masters, tariffs, packages, user roles", "Network, Wi-Fi, printers and backups tested", "Billing, TPA and accounts workflow tested", "Data privacy and access controls defined", "Downtime procedures and paper forms ready", "Staff trained and users tested with mock patients"]),
        ("Finance, insurance and marketing", ["Tariff approved and displayed", "TPA / insurance empanelments in progress or complete", "Bank, payment gateway and petty cash set up", "Opening budget and cash-flow plan approved", "Brand identity, website and Google business profile ready", "Referral and community outreach plan launched"]),
        ("Safety, drills and go-live", ["Fire drill and evacuation drill done", "Mock code (cardiac arrest) conducted", "Power-failure and medical-gas-failure drills done", "IT downtime drill done", "Mock patient journeys done for OPD, emergency, IPD, OT and discharge", "Go / no-go meeting held with sign-off from each department",
                                       "Day-1 command centre and escalation plan ready", "Opening-day communications ready"]),
    ]
    rows = []
    n = 1
    for sec, items in sections:
        for it in items:
            rows.append([f"{n:03d}", sec, it, "", "", "Not started", "", ""]); n += 1
    return rows


PRE["pre-master"] = {"id": "pre-master", "title": "Pre-Opening Master Checklist", "formno": "Workbook: VRC/P/01 · Rev 00", "kinds": ["xlsx", "pdf"], "orient": "L",
                     "info": ["Use this workbook to track readiness for opening a new hospital or a new wing.", "Update the status for every line weekly; hold a go / no-go meeting when all critical lines are Done.",
                              "Add, delete or reword items to match your hospital's services. Statuses: Not started / In progress / Done / Blocked / Not applicable."],
                     "tables": [("Master checklist", ["Ref", "Section", "Check item", "Owner", "Due date", "Status", "Evidence / document", "Remarks"], 20, [7, 26, 62, 18, 12, 14, 26, 30], None,
                                 {"Status": ["Not started", "In progress", "Done", "Blocked", "Not applicable"]})],
                     "prefill": {"Master checklist": pre_master()}}
PRE["pre-master"]["blocks"] = [("note", "Print or share this master list with every department head. Track the full version in the Excel workbook."),
                               ("rows", ["Ref", "Section", "Check item", "Owner", "Due", "Status"], [[r[0], r[1], r[2], "", "", "☐"] for r in pre_master()], [0.5, 2, 5, 1.3, 0.9, 0.7])]

ROOM_ITEMS = [
    ("Civil and finishes", ["Walls, ceiling and flooring complete, clean and defect-free", "Doors, locks and door width suitable for beds and trolleys", "Windows, blinds and privacy curtains fitted", "Skirting, corners and joints sealed (clean areas)"]),
    ("Electrical and lighting", ["Lighting (general, examination, night) working", "Sockets, switches and emergency (UPS / DG) power points tested", "Earthing and RCCB tested where required", "Nurse call and emergency call working"]),
    ("Mechanical and plumbing", ["HVAC supply, return and temperature / pressure as designed", "Water supply, drainage and wash basin working; no leaks", "Medical gases (O2, air, vacuum) outlets tested and labelled", "Hand-hygiene station and dispensers installed"]),
    ("Safety and fire", ["Smoke detector, sprinkler and fire extinguisher in place and checked", "Exit route, signage and evacuation plan displayed", "Emergency lighting working"]),
    ("Furniture and equipment", ["Bed, mattress, bedside locker, chair as per list", "Clinical equipment installed, tested and tagged", "IT: computer / tablet, network point, printer working"]),
    ("Final readiness", ["Housekeeping clean and infection-control check done", "Signage and room identifiers fixed", "Snag list closed and room formally handed over"]),
]


def pre_room():
    rows = []
    n = 1
    for sec, items in ROOM_ITEMS:
        for it in items:
            rows.append([f"{n:02d}", "", sec, it, "Not checked", "", "", "", ""]); n += 1
    return rows


PRE["pre-room"] = {"id": "pre-room", "title": "Room Readiness Checklist", "formno": "Workbook: VRC/P/02 · Rev 00", "kinds": ["xlsx", "pdf"], "orient": "L",
                   "info": ["Copy the 'Room checklist' sheet for each room or area (ward room, ICU bay, OT, emergency, lab, etc.) and fill the room name in column B.", "Record each snag with details, owner and target date, and close it before the area is handed over.",
                            "Statuses: Not checked / OK / Snag / Closed."],
                   "tables": [("Room checklist", ["No.", "Room / area", "Category", "Check", "Status", "Snag details", "Owner", "Target date", "Closed on"], 20, [6, 18, 22, 60, 14, 32, 16, 12, 12], None,
                              {"Status": ["Not checked", "OK", "Snag", "Closed", "Not applicable"]})],
                   "prefill": {"Room checklist": pre_room()}}
PRE["pre-room"]["blocks"] = [("f", ["Room / area", "Floor", "Inspected on", "Inspected by"]),
                             ("rows", ["No.", "Category", "Check", "OK", "Snag", "Closed"], [[r[0], r[2], r[3], "☐", "☐", "☐"] for r in pre_room()], [0.4, 1.4, 5, 0.5, 0.5, 0.6]),
                             ("ta", "Snag list (item, owner, target date)", 5), ("sig", ["Project engineer", "Facility / department head (accepted)"])]

PRE["pre-equipment"] = {"id": "pre-equipment", "title": "Equipment Installation and Commissioning Tracker", "formno": "Workbook: VRC/P/03 · Rev 00", "kinds": ["xlsx"], "orient": "L",
                        "info": ["Track every item of equipment from purchase order to commissioning.", "Do not use equipment on patients until installation, safety checks, calibration and user training are recorded.", "Statuses: Ordered / In transit / Delivered / Installed / Commissioned / Snag."],
                        "tables": [("Equipment tracker", ["S.No", "Department", "Equipment", "Make / model", "Qty", "Vendor", "PO no. / date", "Expected delivery", "Delivered on", "Installed on", "User training done (Y/N)", "Safety / calibration test done (Y/N)", "AMC / CMC (Y/N, till)", "Warranty till", "Status", "Remarks"], 80,
                                    [6, 16, 26, 20, 6, 18, 16, 14, 12, 12, 12, 14, 14, 12, 14, 26], None,
                                    {"Status": ["Ordered", "In transit", "Delivered", "Installed", "Commissioned", "Snag"]})]}

PRE["pre-manpower"] = {"id": "pre-manpower", "title": "Manpower Plan and Onboarding Tracker", "formno": "Workbook: VRC/P/04 · Rev 00", "kinds": ["xlsx"], "orient": "L",
                       "info": ["Plan positions by department and track each person from offer to competency sign-off.", "Check council registration and credentials before the joining date.", "Do not allow independent practice until privileging and competency sign-off are complete."],
                       "tables": [("Manpower plan", ["S.No", "Department", "Designation", "Positions planned", "Filled", "Vacant", "Shift pattern", "Recruitment status", "Target joining date", "Remarks"], 60,
                                   [6, 20, 26, 12, 8, 8, 18, 18, 14, 30], None, {"Recruitment status": ["Not started", "Advertised", "Interviewing", "Offer issued", "Joined", "On hold"]}),
                                  ("Onboarding", ["S.No", "Employee name", "Department", "Designation", "Joining date", "Registration no. verified (Y/N)", "Credentials verified (Y/N)", "Induction done", "Dept. orientation done", "Competency sign-off", "Privileging done (clinicians)", "Remarks"], 80,
                                   [6, 26, 18, 20, 12, 16, 16, 12, 14, 14, 14, 28])]}

PRE["pre-mock"] = {"id": "pre-mock", "title": "Mock Drill and Dry-Run Plan", "formno": "Plan: VRC/P/05 · Rev 00", "kinds": ["pdf", "docx"], "orient": "P",
                   "blocks": [("h", "Purpose"), ("p", "Mock drills and patient-journey dry runs test whether people, equipment, processes and systems work together before real patients arrive. Run each drill, record what failed and fix it before go-live."),
                              ("h", "Drill and dry-run schedule"),
                              ("rows", ["Scenario", "What to test", "Who takes part", "Date", "Lead"],
                               [["Cardiac arrest (Code Blue)", "Alarm, response time, crash cart, defibrillator, roles", "Ward / ICU / emergency teams", "", ""],
                                ["Fire and evacuation", "Alarm, RACE steps, evacuation routes, assembly point, headcount", "All departments", "", ""],
                                ["Power failure", "DG start, UPS, essential services, ventilators, OT lights", "Maintenance, ICU, OT, ER", "", ""],
                                ["Medical gas failure", "Alarm, cylinder backup, patient safety, escalation", "Maintenance, ICU, OT", "", ""],
                                ["IT / HMIS downtime", "Paper forms, manual billing, patient identification, data entry afterwards", "Front office, billing, wards", "", ""],
                                ["Emergency arrival and MLC case", "Triage, registration, MLC documentation, police intimation", "Casualty, front office, security", "", ""],
                                ["Patient fall / incident", "Immediate care, reporting, family communication", "Nursing, quality", "", ""],
                                ["Biomedical waste spill / needle-stick injury", "Spill kit, PEP process, reporting", "Housekeeping, nursing, infection control", "", ""],
                                ["Mass casualty / patient surge", "Activation, triage, bed capacity, staff call-in", "All departments", "", ""],
                                ["Mock patient journeys (OPD, IPD, OT, discharge, TPA)", "Registration to billing and discharge, using the HMIS and paper forms", "Front office, doctors, nurses, billing, pharmacy, lab", "", ""]],
                               [2.2, 3, 2.4, 0.8, 0.9]),
                              ("h", "Observation sheet (one per drill)"),
                              ("f", ["Scenario", "Date / time", "Observer"]),
                              ("tbl", ["Step / expected action", "Done on time (Y / N)", "Problem observed", "Owner", "Due date"], 8, [3, 1.2, 3, 1, 1]),
                              ("h", "Debrief"),
                              ("ta", "What went well", 3), ("ta", "What failed or was unclear", 3), ("ta", "Corrective actions", 3),
                              ("chk", "Drill outcome", ["Passed", "Passed with actions", "Repeat required"]),
                              ("h", "Go-live criteria (agree these before the first drill)"),
                              ("bul", ["Each critical drill passed or repeated until passed", "All critical corrective actions closed with evidence", "Each department head signs the go / no-go record"]),
                              ("sig", ["Project head", "Medical director", "Operations head"])]}
