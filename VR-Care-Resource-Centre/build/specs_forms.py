"""Clinical and administrative forms (13) and consent forms (12)."""

FORMS = {}


def form(id_, title, no, blocks, orient="P"):
    FORMS[id_] = {"id": id_, "title": title, "formno": f"Form No: {no} · Rev 00", "orient": orient, "blocks": blocks, "kinds": ["pdf", "docx"]}


SIGN_STAFF = ("sig", ["Prepared by (name, designation)", "Verified by"])

form("frm-admission", "Patient Admission Form", "VRC/F/01", [
    ("h", "Patient details"), ("pat",),
    ("f", ["Date of admission", "Time of admission", "Date of birth"]),
    ("f", ["Gender", "Marital status", "Occupation"]),
    ("f", ["Residential address"]), ("f", ["City / PIN", "Mobile no.", "Alternate no."]),
    ("f", ["ID proof type", "ID proof no.", "Preferred language"]),
    ("h", "Attendant and emergency contact"),
    ("f", ["Attendant name", "Relationship", "Mobile no."]),
    ("f", ["Emergency contact (if different)", "Mobile no."]),
    ("h", "Admission details"),
    ("chk", "Admitted via", ["OPD", "Emergency", "Referred from another hospital", "Planned / elective", "Day care"]),
    ("f", ["Admitting consultant", "Department", "Room / bed category"]),
    ("ta", "Provisional diagnosis / reason for admission", 2),
    ("ta", "Known allergies (drug / food / latex)", 1),
    ("h", "Payer and billing"),
    ("chk", "Payer type", ["Self-pay", "Insurance", "TPA / cashless", "Corporate", "Government scheme (e.g. PM-JAY / state scheme)"]),
    ("f", ["Insurer / TPA / scheme", "Policy / card / e-card no.", "Pre-authorisation no."]),
    ("f", ["Advance deposit (Rs.)", "Receipt no."]),
    ("h", "Checks at admission"),
    ("cl", ["Identity verified against ID proof", "Patient identification band applied", "General admission consent signed (separate form)",
            "Patient rights and responsibilities explained", "Visiting rules and belongings policy explained", "Estimate of expected cost shared"],
     ["Yes", "No", "N/A", "Remarks"]),
    ("ta", "Valuables and belongings handed over to attendant (list)", 2),
    ("sig", ["Patient / attendant", "Admission desk staff"]),
])

form("frm-doctor-initial", "Doctor's Initial Assessment", "VRC/F/02", [
    ("h", "Patient"), ("pat",), ("f", ["Date seen", "Time seen", "Seen by (doctor)"]),
    ("h", "History"),
    ("ta", "Chief complaints with duration", 2), ("ta", "History of present illness", 4),
    ("ta", "Past history (medical / surgical / previous admissions)", 2), ("ta", "Current medications (name, dose, frequency)", 2),
    ("f", ["Known allergies", "Family history"]),
    ("chk", "Personal history", ["Smoking", "Alcohol", "Tobacco chewing", "Other substances", "Vegetarian", "Non-vegetarian"]),
    ("h", "Examination"),
    ("f", ["BP (mmHg)", "Pulse (/min)", "Temp", "Resp. rate (/min)"]),
    ("f", ["SpO2 (%)", "Weight (kg)", "Height (cm)", "Pain score (0–10)"]),
    ("ta", "General examination", 2), ("ta", "Systemic examination (CVS / RS / abdomen / CNS / other)", 4),
    ("h", "Assessment and plan"),
    ("ta", "Provisional diagnosis", 2), ("ta", "Investigations advised", 2), ("ta", "Initial treatment orders and care plan", 4),
    ("f", ["Expected length of stay", "Plan discussed with patient / family"]),
    ("chk", "Plan explained to patient / family", ["Yes", "No"]),
    ("sig", ["Doctor (name, registration no.)"]),
])

form("frm-nursing-initial", "Nursing Initial Assessment", "VRC/F/03", [
    ("h", "Patient"), ("pat",), ("f", ["Date / time of arrival in ward", "Assessed by (nurse)"]),
    ("chk", "Arrived by", ["Walking", "Wheelchair", "Stretcher", "Carried"]),
    ("h", "Vital signs and measurements"),
    ("f", ["BP (mmHg)", "Pulse (/min)", "Temp", "Resp. rate (/min)"]), ("f", ["SpO2 (%)", "Weight (kg)", "Height (cm)", "Blood sugar (if done)"]),
    ("h", "Screening"),
    ("f", ["Known allergies", "Pain score (0–10) / site"]),
    ("chk", "Nutrition screening: recent weight loss", ["No", "Yes", "Not sure"]),
    ("chk", "Appetite", ["Good", "Reduced", "Poor"]), ("f", ["Diet type / restrictions"]),
    ("f", ["Fall risk score (Form VRC/F/06)", "Pressure injury risk score (Form VRC/F/07)"]),
    ("chk", "Skin condition", ["Intact", "Rash", "Wound", "Pressure injury", "Other"]),
    ("chk", "Mobility", ["Independent", "Needs assistance", "Dependent"]),
    ("chk", "Bladder / bowel", ["Normal", "Catheter", "Incontinence", "Constipation", "Other"]),
    ("chk", "Communication", ["No difficulty", "Hearing", "Vision", "Speech", "Language barrier"]),
    ("chk", "Psychosocial", ["Calm", "Anxious", "Low mood", "Needs counselling referral"]),
    ("ta", "Lines, tubes, drains and devices on arrival", 2),
    ("ta", "Nursing concerns identified and initial plan", 3),
    ("h", "Orientation given to patient and family"),
    ("cl", ["Call bell, bed controls and washroom", "Visiting hours and attendant policy", "Patient rights and responsibilities",
            "Hand hygiene and infection-prevention advice", "Identification band checked"], ["Done", "N/A", "Remarks"]),
    ("sig", ["Nurse (name, registration no.)"]),
])

form("frm-vitals", "Vital Signs and TPR Chart", "VRC/F/04", [
    ("h", "Patient"), ("pat",),
    ("note", "Record at the frequency ordered by the doctor or required by your hospital's early-warning policy. Escalate any abnormal value to the doctor and record the escalation."),
    ("tbl", ["Date", "Time", "Temp", "Pulse /min", "BP mmHg", "Resp /min", "SpO2 %", "Pain 0–10", "Sensorium", "I/O (mL)", "Initials"], 24,
     [1.1, 0.9, 0.9, 1, 1.1, 1, 0.9, 0.9, 1.2, 1, 0.9]),
    ("f", ["Escalation triggers defined by this hospital (reference)"]),
    ("f", ["Doctor informed (name / time)", "Action taken"]),
], orient="L")

form("frm-mar", "Medication Administration Record", "VRC/F/05", [
    ("h", "Patient"), ("pat",), ("f", ["Weight (kg)", "Known allergies (highlight)"]),
    ("note", "Verify patient identity, drug, dose, route, time and expiry before each administration. Initial each dose given; record reason if withheld."),
    ("tbl", ["Drug (generic)", "Dose", "Route", "Freq.", "Start date", "Stop date", "Ordered by", "Time 1", "Time 2", "Time 3", "Time 4", "Time 5", "Time 6"], 16,
     [2.4, 0.9, 0.8, 0.8, 1, 1, 1.2, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9]),
    ("f", ["Prepared by", "Checked by (high-alert / double check)", "Date"]),
    ("sig", ["Nurse signature specimen 1", "Nurse signature specimen 2", "Nurse signature specimen 3"]),
], orient="L")

form("frm-fall-risk", "Fall Risk Assessment (Morse Scale)", "VRC/F/06", [
    ("h", "Patient"), ("pat",), ("f", ["Date / time of assessment", "Assessed by"]),
    ("chk", "Assessed", ["On admission", "On transfer", "After a fall", "Change in condition", "Daily review"]),
    ("scale", [
        ("History of falling (now or within 3 months)", [("No", 0), ("Yes", 25)]),
        ("Secondary diagnosis (more than one medical diagnosis)", [("No", 0), ("Yes", 15)]),
        ("Ambulatory aid", [("None / bed rest / nurse assist", 0), ("Crutches / cane / walker", 15), ("Furniture", 30)]),
        ("IV therapy / heparin lock", [("No", 0), ("Yes", 20)]),
        ("Gait", [("Normal / bed rest / wheelchair", 0), ("Weak", 10), ("Impaired", 20)]),
        ("Mental status", [("Oriented to own ability", 0), ("Overestimates / forgets limitations", 15)]),
    ], "Many hospitals use: 0–24 low risk · 25–44 moderate risk · 45 and above high risk. Adopt the cut-offs in your hospital's fall-prevention policy."),
    ("chk", "Risk level", ["Low", "Moderate", "High"]),
    ("h", "Prevention actions (tick those in place)"),
    ("cl", ["Orientation to ward, call bell within reach", "Bed in lowest position, brakes on, side rails as per policy", "Non-slip footwear, clutter-free path, adequate lighting",
            "Toileting schedule / assistance offered", "Mobility aid within reach, assistance during mobilisation", "Medication review for sedatives / antihypertensives",
            "High-risk identification (wristband / sign) as per policy", "Patient and family educated on fall prevention"], ["Yes", "No", "N/A"]),
    ("f", ["Next reassessment due"]), ("sig", ["Nurse (name, signature)"]),
])

form("frm-braden", "Pressure Injury Risk (Braden Scale)", "VRC/F/07", [
    ("h", "Patient"), ("pat",), ("f", ["Date / time of assessment", "Assessed by"]),
    ("scale", [
        ("Sensory perception", [("Completely limited", 1), ("Very limited", 2), ("Slightly limited", 3), ("No impairment", 4)]),
        ("Moisture", [("Constantly moist", 1), ("Very moist", 2), ("Occasionally moist", 3), ("Rarely moist", 4)]),
        ("Activity", [("Bedfast", 1), ("Chairfast", 2), ("Walks occasionally", 3), ("Walks frequently", 4)]),
        ("Mobility", [("Completely immobile", 1), ("Very limited", 2), ("Slightly limited", 3), ("No limitations", 4)]),
        ("Nutrition", [("Very poor", 1), ("Probably inadequate", 2), ("Adequate", 3), ("Excellent", 4)]),
        ("Friction and shear", [("Problem", 1), ("Potential problem", 2), ("No apparent problem", 3)]),
    ], "Total 6–23. Commonly used bands: 15–18 mild risk · 13–14 moderate · 10–12 high · 9 or below very high. Adopt the bands in your hospital's policy."),
    ("chk", "Risk level", ["No risk", "Mild", "Moderate", "High", "Very high"]),
    ("h", "Repositioning and skin-care schedule"),
    ("tbl", ["Date", "Time", "Position (back / left / right / chair)", "Skin check (intact / redness / wound)", "Pressure-relief surface in use", "Initials"], 14, [1, 0.8, 2, 2, 1.6, 0.8]),
    ("f", ["Next reassessment due", "Dietitian / wound-care referral"]),
])

form("frm-preop", "Pre-operative Checklist", "VRC/F/08", [
    ("h", "Patient"), ("pat",), ("f", ["Planned procedure", "Surgeon", "Date / time of surgery"]),
    ("h", "Ward nurse checks before shifting to OT"),
    ("cl", ["Identification band checked and correct", "Surgical consent signed and matches the planned procedure", "Anaesthesia consent signed", "Blood / high-risk consent signed (if applicable)",
            "Operative site marked by surgeon (where applicable)", "Fasting (NPO) since: ______  (record time)", "Pre-operative investigations in file (list below)",
            "Blood group / cross-match / blood availability confirmed (if required)", "Known allergies recorded and communicated", "Pre-anaesthetic check-up completed",
            "Jewellery, dentures, hearing aids, nail polish and prostheses removed", "Pre-operative bath / skin preparation done", "Bladder emptied / catheter as ordered",
            "IV access secured and patent", "Pre-medication given as ordered (time: ______)", "Vital signs recorded before transfer", "Implants / special equipment requested from OT"],
     ["Yes", "No", "N/A", "Remarks"]),
    ("ta", "Investigations and reports sent with the patient", 2),
    ("f", ["Sent to OT at (time)", "Ward nurse", "OT nurse (received by)"]), ("sig", ["Ward nurse", "OT nurse"]),
])

form("frm-surgical-safety", "Surgical Safety Checklist", "VRC/F/09", [
    ("note", "Based on the WHO Surgical Safety Checklist model. Confirm each item aloud with the team. Adapt wording to your hospital's policy."),
    ("h", "Patient"), ("pat",), ("f", ["Procedure", "Surgeon", "Anaesthetist"]),
    ("h", "SIGN IN: before induction of anaesthesia (nurse and anaesthetist)"),
    ("cl", ["Patient has confirmed identity, site, procedure and consent", "Site marked / not applicable", "Anaesthesia safety check complete",
            "Pulse oximeter on the patient and functioning", "Known allergy?", "Difficult airway / aspiration risk? Equipment and assistance available",
            "Risk of major blood loss? Adequate IV access and fluids / blood planned"], ["Yes", "No", "N/A"]),
    ("h", "TIME OUT: before skin incision (entire team)"),
    ("cl", ["All team members introduced by name and role", "Surgeon, anaesthetist and nurse verbally confirm patient, site and procedure",
            "Antibiotic prophylaxis given within the last 60 minutes (or not required)", "Anticipated critical events: surgeon reviews steps, duration, blood loss",
            "Anaesthesia team reviews patient-specific concerns", "Nursing team confirms sterility (indicators) and equipment issues",
            "Essential imaging displayed (if applicable)"], ["Yes", "No", "N/A"]),
    ("h", "SIGN OUT: before the patient leaves the operating room (nurse)"),
    ("cl", ["Nurse verbally confirms the name of the procedure recorded", "Instrument, sponge and needle counts are correct", "Specimen labelled (patient name, site, details)",
            "Equipment problems to be addressed", "Surgeon, anaesthetist and nurse review key concerns for recovery and care"], ["Yes", "No", "N/A"]),
    ("f", ["Checklist completed by", "Date / time"]), ("sig", ["Surgeon", "Anaesthetist", "Circulating nurse"]),
])

form("frm-discharge", "Discharge Summary", "VRC/F/10", [
    ("h", "Patient"), ("pat",),
    ("f", ["Date of admission", "Date of discharge", "Length of stay (days)"]),
    ("chk", "Type of discharge", ["Routine", "LAMA / DAMA", "Referred", "Absconded", "Death"]),
    ("h", "Clinical summary"),
    ("ta", "Final diagnosis (primary and secondary)", 2), ("ta", "Procedure(s) done and date", 2),
    ("ta", "Presenting complaints and relevant history", 3), ("ta", "Hospital course and treatment given", 5),
    ("ta", "Key investigations and results", 3), ("ta", "Condition at discharge (vitals, mobility, wound, diet)", 2),
    ("h", "Medicines on discharge"),
    ("tbl", ["Medicine (generic)", "Dose", "Route", "Frequency", "Duration", "Special instructions"], 8, [2.6, 1, 0.8, 1.2, 1, 2.4]),
    ("h", "Advice and follow-up"),
    ("ta", "Diet, activity, wound care and other instructions", 3),
    ("f", ["Follow-up date", "With (doctor / department)", "Place / phone"]),
    ("ta", "Warning signs: return to the hospital or call immediately if", 3),
    ("f", ["Hospital emergency number", "Pending reports to be collected"]),
    ("sig", ["Treating doctor (name, registration no.)", "Patient / attendant (acknowledged receipt and instructions understood)"]),
])

form("frm-transfer", "Patient Transfer Form", "VRC/F/11", [
    ("h", "Patient"), ("pat",),
    ("chk", "Transfer type", ["Within the hospital", "To another hospital"]),
    ("f", ["From (ward / hospital)", "To (ward / hospital)", "Date / time of transfer"]),
    ("f", ["Reason for transfer"]), ("f", ["Accepting doctor", "Accepting hospital contact no.", "Bed confirmed (Y / N)"]),
    ("h", "Clinical summary"),
    ("ta", "Diagnosis and brief clinical summary", 4), ("ta", "Treatment given so far and medicines due", 3),
    ("f", ["BP", "Pulse", "SpO2", "Temp", "GCS / sensorium"]),
    ("ta", "Lines, tubes, drains, oxygen and devices in place", 2), ("ta", "Investigations done / pending, and documents sent", 2),
    ("h", "Transfer arrangements"),
    ("chk", "Mode", ["Wheelchair", "Stretcher", "Ambulance (BLS)", "Ambulance (ALS / ICU)", "Other"]),
    ("f", ["Escort (name / designation)", "Ambulance no.", "Departure time", "Arrival time"]),
    ("cl", ["Patient / family informed and consent for transfer taken", "Patient identity band checked", "Records, reports and medicines sent",
            "Verbal handover given to receiving team", "Belongings handed over"], ["Yes", "No", "N/A"]),
    ("sig", ["Transferring doctor", "Transferring nurse", "Receiving doctor / nurse"]),
])

form("frm-incident", "Incident Reporting Form", "VRC/F/12", [
    ("note", "Report incidents, near misses and sentinel events promptly and factually. The purpose is learning and system improvement, not blame. Do not file this form in the patient's medical record."),
    ("h", "Details of the event"),
    ("f", ["Date of event", "Time", "Location (ward / department)"]),
    ("chk", "Type", ["Patient fall", "Medication error", "Wrong patient / site / procedure", "Equipment failure", "Pressure injury", "Infection event", "Delay in care",
                     "Patient / staff injury", "Aggression / security", "Documentation / identification", "Near miss", "Other"]),
    ("f", ["Patient name / UHID (if involved)", "Staff involved (optional)"]),
    ("ta", "Description of what happened (facts only: who, what, when, where)", 5), ("ta", "Immediate action taken", 3),
    ("chk", "Outcome / harm level", ["No harm", "Minor", "Moderate", "Severe", "Death"]),
    ("chk", "Sentinel event (unanticipated death or major permanent harm)", ["Yes", "No"]),
    ("chk", "Informed", ["Treating doctor", "Patient / family", "Department head", "Quality team", "Management"]),
    ("f", ["Reported by (name, designation, optional)", "Date / time reported"]),
    ("h", "For quality department use"),
    ("f", ["Incident no.", "Date received", "Severity classification"]),
    ("ta", "Contributing factors / root-cause analysis summary", 3), ("ta", "Corrective and preventive actions (owner, due date)", 3),
    ("chk", "Root-cause analysis required", ["Yes", "No"]),
    ("f", ["Date closed", "Closed by", "Learning shared with staff on"]),
])

form("frm-feedback", "Patient Feedback Form", "VRC/F/13", [
    ("p", "Thank you for choosing us. Your feedback helps us improve. Please tick one box for each question (1 = very poor, 5 = excellent). You may leave your name blank."),
    ("f", ["Date", "Ward / department", "OPD / IPD"]),
    ("rows", ["How would you rate...", "1", "2", "3", "4", "5"],
     [[x, "☐", "☐", "☐", "☐", "☐"] for x in ["Registration and admission process", "Waiting time", "Doctor's explanation of your condition and treatment", "Nursing care and attention",
                                             "Cleanliness of the ward / washrooms", "Food and diet service", "Clarity of billing and cost information", "Discharge process and instructions",
                                             "Privacy and respect for dignity", "Overall experience"]], [5, 0.6, 0.6, 0.6, 0.6, 0.6]),
    ("p", "How likely are you to recommend this hospital to family and friends? (0 = not at all likely, 10 = extremely likely)"),
    ("p", "0   1   2   3   4   5   6   7   8   9   10      (circle one)"),
    ("ta", "What did we do well?", 3), ("ta", "What can we improve?", 3),
    ("chk", "May we contact you about your feedback", ["Yes", "No"]),
    ("f", ["Name (optional)", "Mobile (optional)"]),
])

# ------------------------------------------------------------------ CONSENTS
CONSENTS = {}


def consent(id_, title, no, intro_blocks, statements, extra=None, sigs=None):
    blocks = [("h", "Patient details"), ("pat",), ("f", ["Date", "Time", "Language in which this was explained"])]
    blocks += intro_blocks
    blocks += [("h", "Consent statements"), ("num", statements)]
    if extra: blocks += extra
    blocks += [("h", "Signatures"),
               ("chk", "Signed by", ["Patient", "Legally authorised representative (patient is a minor / lacks capacity / unconscious)"]),
               ("f", ["Representative's name", "Relationship", "Reason patient could not sign"]),
               ("sig", sigs or ["Patient / representative", "Witness (not a treating team member)", "Doctor who explained (name, registration no.)"]),
               ("chk", "Interpreter used", ["No", "Yes (name and signature below)"]), ("f", ["Interpreter's name and signature"]),
               ("note", "Consent must be voluntary and given in a language the patient understands. Patients have the right to ask questions and to withdraw consent before the procedure. This is a reference template; review it against your state's laws and your speciality before use.")]
    CONSENTS[id_] = {"id": id_, "title": title, "formno": f"Form No: {no} · Rev 00", "orient": "P", "blocks": blocks, "kinds": ["pdf", "docx"]}


consent("cns-general", "General Admission Consent", "VRC/C/01", [],
        ["I am being admitted to [Hospital name] for diagnosis and treatment under the care of Dr. ______________________.",
         "I consent to routine examinations, nursing care, investigations (including blood and urine tests, X-rays and ultrasound) and medicines considered necessary by my treating doctors.",
         "I understand that specific procedures, surgery, anaesthesia, blood transfusion or high-risk treatment will need separate written consent after explanation.",
         "I have been told about the hospital's rules, visiting hours, estimated charges and payment terms, and my rights and responsibilities as a patient.",
         "I understand that in an emergency, doctors may give life-saving treatment without delay if it is not possible to obtain my consent first.",
         "I consent to my information being shared with my treating team, and, as required, with my insurer / TPA or authorities where the law requires.",
         "I have kept valuables with my attendant. The hospital is not responsible for items kept at the bedside.",
         "I have had the chance to ask questions and they have been answered."])

consent("cns-photo-data", "Photography and Data-Use Consent", "VRC/C/02",
        [("chk", "I give permission for (tick all that apply)", ["Clinical photographs / video for my medical record", "Use of my images for teaching with identity concealed",
                                                                  "Use of my images / story in hospital publications with my name", "Sharing my medical information for research (anonymised)",
                                                                  "Receiving health reminders and updates by SMS / WhatsApp / e-mail"])],
        ["Photographs or recordings of my treatment will only be taken for the purposes I have ticked above.",
         "I understand that treatment will not be affected if I decline any of these permissions.",
         "My personal information will be handled in line with the hospital's privacy policy and applicable law, including the Digital Personal Data Protection Act, 2023 where it applies.",
         "I can withdraw any permission in writing at any time; this will not affect uses already made before withdrawal.",
         "I have not been offered any payment or benefit for giving this consent."])

consent("cns-telemedicine", "Telemedicine Consent", "VRC/C/03", [],
        ["I understand that teleconsultation uses video, audio or messaging technology and does not allow a physical examination.",
         "I understand its limits: some conditions cannot be diagnosed or treated remotely, and the doctor may advise an in-person visit or emergency care.",
         "I confirm the details I give about my identity, age, location and medical history are correct and complete.",
         "The doctor may prescribe medicines as permitted by the applicable telemedicine guidelines.",
         "I understand that my consultation record and prescription will be kept confidential and stored as part of my medical record.",
         "I will not record the consultation without the doctor's permission.",
         "I know whom to contact, and where to go, if my condition worsens or I have an emergency."])

consent("cns-surgical", "Surgical Consent", "VRC/C/04",
        [("f", ["Diagnosis / indication"]), ("f", ["Name of the proposed procedure (in full, plain language)"]), ("f", ["Side / site (if applicable)", "Surgeon"]),
         ("ta", "Expected benefits explained", 2), ("ta", "Material risks and possible complications explained (general and specific to this procedure)", 3),
         ("ta", "Alternatives, including not operating, explained", 2)],
        ["The doctor has explained my condition, the proposed procedure, its expected benefits and the reasons for it, in a language I understand.",
         "I have been told about the main risks and possible complications, including bleeding, infection, reactions to anaesthesia, and the possibility of further procedures.",
         "I understand there are alternatives to this procedure, including no treatment, and I have discussed them.",
         "I understand that the surgeon may need to change or extend the procedure if an unexpected finding makes this necessary for my safety.",
         "I consent to the use of anaesthesia (separate consent will be taken), blood products if essential, and to the handling of tissue removed, as required by law and hospital policy.",
         "I understand that no guarantee has been made about the result.",
         "I have had the opportunity to ask questions and I agree to the procedure named above."])

consent("cns-anaesthesia", "Anaesthesia Consent", "VRC/C/05",
        [("chk", "Type of anaesthesia planned", ["General", "Spinal / epidural", "Regional block", "Local with sedation", "Local"]),
         ("f", ["Procedure", "Anaesthetist"]), ("f", ["Fasting since", "Known allergies", "Previous anaesthesia problems"]),
         ("ta", "Specific risks discussed for this patient", 2)],
        ["The anaesthetist has examined me and explained the type of anaesthesia planned and why it is suitable for me.",
         "I have been told about common effects (nausea, sore throat, drowsiness, headache) and uncommon risks (allergic reaction, breathing or heart problems, nerve injury, awareness during anaesthesia, damage to teeth).",
         "I understand that the type of anaesthesia may need to change during the procedure for my safety.",
         "I have given a true account of my health, medicines, allergies, previous anaesthesia and fasting.",
         "I understand that I may be monitored and receive blood or fluids and that post-operative pain relief options have been discussed.",
         "I consent to the planned anaesthesia."])

consent("cns-high-risk", "High-Risk Consent", "VRC/C/06",
        [("f", ["Procedure / treatment"]), ("f", ["Specific high-risk factors in this patient (e.g. age, comorbidities, emergency, anatomy)"]),
         ("ta", "Estimated risk of serious harm or death, in words the patient can understand", 3),
         ("ta", "Expected benefits and what may happen without this treatment", 2), ("ta", "Alternatives and consequences of declining", 2)],
        ["I have been told that this procedure or treatment carries a higher than usual risk of serious complications, permanent harm or death, for the reasons written above.",
         "The doctor has explained the benefits, the risks, the alternatives and what is likely to happen if I choose not to go ahead.",
         "I understand that despite all precautions the result cannot be guaranteed.",
         "I have been given enough time to discuss with my family and to ask questions, and I have no unanswered doubts.",
         "I understand that I may need intensive care, ventilation, blood transfusion or further procedures, and I agree to these if needed to save my life.",
         "I voluntarily consent to proceed."])

consent("cns-procedure", "Procedure-Specific Consent", "VRC/C/07",
        [("f", ["Name of procedure (e.g. endoscopy, central line, biopsy, angiography)"]), ("f", ["Indication", "Site / side", "Operator"]),
         ("ta", "Purpose and expected benefit", 2), ("ta", "Specific risks and complications of this procedure", 3),
         ("ta", "Alternatives, including no procedure", 2), ("chk", "Sedation / anaesthesia planned", ["None", "Local", "Sedation", "General (separate consent)"])],
        ["The doctor has explained the procedure named above, why it is advised, how it is done and what to expect afterwards.",
         "I have been told about the risks and possible complications, including those listed above and the chance that the procedure may not give the expected result.",
         "I understand the alternatives and that I may decline the procedure.",
         "I consent to the procedure, and to the steps needed for my safety if a complication occurs.",
         "I have disclosed my allergies, current medicines (including blood thinners) and relevant medical conditions.",
         "I understand that tissue or fluid taken may be sent for tests and disposed of according to law and hospital policy."])

consent("cns-blood", "Blood Transfusion Consent", "VRC/C/08",
        [("chk", "Product(s) planned", ["Whole blood", "Packed red cells", "Platelets", "Fresh frozen plasma", "Cryoprecipitate"]),
         ("f", ["Indication for transfusion", "Blood group (patient)", "Previous transfusion / reaction"]),
         ("ta", "Alternatives discussed (including no transfusion or other treatments)", 2)],
        ["The doctor has explained why a transfusion of blood or blood components is recommended and the possible benefits.",
         "I have been told about risks, including fever, chills, allergic reactions, fluid overload, and, rarely, serious reactions or infection even though donated blood is screened.",
         "I understand there are alternatives, which have been discussed, and that I may refuse transfusion.",
         "I agree that further transfusions during this admission may be given if needed, unless I withdraw this consent in writing.",
         "I have told the doctor of any past transfusion reactions, allergies and religious or personal beliefs about transfusion.",
         "I consent to the transfusion of the product(s) ticked above."])

consent("cns-icu", "ICU Admission Consent", "VRC/C/09", [],
        ["The doctor has explained that the patient needs intensive care for close monitoring and life-supporting treatment, and has explained why.",
         "I understand that intensive care may include invasive lines, catheters, tubes, medicines through the vein, monitoring, and, if needed, a breathing machine, dialysis or other organ support (separate consent where required).",
         "I understand that the condition is serious, that outcomes cannot be guaranteed and that the condition may become worse despite best efforts.",
         "I have been informed of the ICU visiting rules, the update schedule, the need for one authorised contact person and an approximate cost range.",
         "I understand that in an emergency the doctors will give life-saving treatment without waiting for consent.",
         "I will inform the team if my wishes or those of the patient about the extent of treatment change."])

consent("cns-ventilator", "Ventilator / Life-Support Consent", "VRC/C/10",
        [("chk", "Support planned", ["Intubation and mechanical ventilation", "Non-invasive ventilation", "Tracheostomy (separate consent)", "Vasopressors", "Dialysis", "Other"]),
         ("f", ["Condition requiring support"]), ("ta", "Expected benefits and possible duration, and risks explained", 3)],
        ["The doctor has explained why breathing or other organ support is advised, what it involves and its expected benefit.",
         "I have been told about risks, including discomfort needing sedation, throat or airway injury, lung infection, lung injury, and difficulty in weaning off the machine.",
         "I understand that the treatment may continue for days or weeks and that it does not guarantee recovery.",
         "I understand that the treating team will regularly review whether continuing support is helping, and will discuss this with me or my representative.",
         "I have been told about the approximate cost and the visiting and communication arrangements.",
         "I consent to the life support treatment above and to any urgent procedures needed to deliver it safely."])

consent("cns-lama", "LAMA / DAMA Form (Leaving / Discharge Against Medical Advice)", "VRC/C/11",
        [("f", ["Diagnosis", "Date of admission"]), ("ta", "Treatment still required and what the doctor advised", 3),
         ("ta", "Risks of leaving now explained (including worsening, disability or death)", 3), ("f", ["Reason for wishing to leave"]),
         ("f", ["Treating doctor", "Time doctor discussed this with patient / family"])],
        ["I have been advised by my doctor that I need to stay in hospital for further treatment.",
         "The doctor has explained that leaving now may harm my health, cause permanent disability or result in death.",
         "I am leaving of my own free will and understand that the hospital and its doctors cannot be held responsible for the consequences of my decision.",
         "I have been advised to seek treatment elsewhere without delay, and I know that I can return at any time.",
         "I have been given the discharge summary and prescription (if available), my reports and instructions on warning signs.",
         "Outstanding bills have been explained to me."],
        extra=[("chk", "Patient / family declined to sign", ["Yes (witnessed note below)", "No"]), ("f", ["Details of refusal to sign, witnessed by"])])

consent("cns-refusal", "Refusal of Treatment", "VRC/C/12",
        [("f", ["Treatment, test or procedure refused"]), ("ta", "Why it was recommended, and the likely results of refusing", 3), ("ta", "Alternatives offered", 2),
         ("f", ["Reason given by patient for refusal"])],
        ["The doctor has recommended the treatment, test or procedure named above and has explained the reasons.",
         "I have been told what may happen if I do not have it, including worsening of my condition, permanent harm or death.",
         "I have been offered alternatives and have had the chance to ask questions.",
         "I understand that I can change my mind at any time and ask for the treatment.",
         "I refuse the treatment, test or procedure named above of my own free will, understanding the consequences.",
         "I understand that I will continue to receive other appropriate care."])
