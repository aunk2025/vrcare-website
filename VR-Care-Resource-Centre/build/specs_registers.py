"""Department registers (16): printable PDF (landscape) + XLSX with a Read-me sheet."""

REGISTERS = {}


def reg(id_, title, no, purpose, owner, freq, tables, extra_info=None):
    """tables: list of (name, [cols], [widths]|None)"""
    blocks = [("f", ["Department / unit", "Register no.", "Period (from – to)", "Custodian (name)"]),
              ("note", f"Purpose: {purpose}  ·  Owner: {owner}  ·  Review: {freq}")]
    for name, cols, widths in tables:
        if len(tables) > 1:
            blocks.append(("sub", name))
        blocks.append(("tbl", cols, 19 if len(tables) == 1 else 9, widths))
    blocks += [("f", ["Reviewed by (name)", "Date", "Remarks"])]
    info = [f"Purpose: {purpose}", f"Owner: {owner}", f"Review frequency: {freq}",
            "How to use: fill one row per entry, in ink, without overwriting. Cross out errors with a single line, initial and date them.",
            "Add your hospital's name, register number and your own columns as needed. Keep completed registers for the period required by law and your hospital's record-retention policy."]
    if extra_info: info += extra_info
    REGISTERS[id_] = {"id": id_, "title": title, "formno": f"Form No: {no} · Rev 00", "orient": "L", "blocks": blocks,
                      "tables": [(n[:31], c, 200, [max(10, min(28, len(x) + 6)) for x in c]) for n, c, w in tables], "info": info, "kinds": ["pdf", "xlsx"]}


reg("reg-admission-discharge", "Admission and Discharge Register", "VRC/R/01", "Record of every admission, discharge, transfer and death.", "Front office in-charge", "Daily",
    [("Register", ["S.No", "Date", "Time", "UHID", "IP No.", "Patient name", "Age / Sex", "Address / phone", "Diagnosis", "Consultant", "Ward / bed", "Payer", "Date / time of discharge", "Outcome (D / LAMA / Ref / Death)", "Staff sign"],
      [0.6, 0.9, 0.7, 1, 0.9, 1.6, 0.8, 1.6, 1.5, 1.2, 0.9, 0.9, 1.1, 1.2, 0.8])])

reg("reg-mlc", "Medico-Legal Case (MLC) Register", "VRC/R/02", "Record of cases that need police intimation or medico-legal documentation.", "Casualty medical officer", "Daily",
    [("Register", ["MLC no.", "Date / time", "UHID", "Patient name", "Age / Sex", "Address", "Brought by", "Nature of case (injury / poisoning / assault / RTA / burns / other)", "Brief history", "Injuries noted", "Police station informed (name, time)", "Intimation no. / officer", "Doctor (name, sign)", "Outcome / remarks"],
      [0.7, 1, 0.9, 1.5, 0.7, 1.4, 1, 1.6, 1.5, 1.5, 1.4, 1.2, 1.1, 1.2])],
    ["Follow your state's medico-legal procedures and keep MLC documents and records secure and confidential."])

reg("reg-birth-death", "Birth and Death Register", "VRC/R/03", "Record of births, stillbirths and deaths and their reporting to the local registrar.", "Medical records department", "Daily",
    [("Register", ["S.No", "Event (Birth / Stillbirth / Death)", "Date / time of event", "Name (baby's / deceased's)", "Mother's / deceased's age", "Father's / husband's name", "Sex", "UHID / IP no.", "Weight / mode of delivery / cause of death", "Address", "Informant name & phone", "Reported to registrar on", "Certificate no.", "Remarks"],
      [0.6, 1.1, 1, 1.5, 0.9, 1.4, 0.6, 1, 1.6, 1.4, 1.3, 1, 1, 1])],
    ["Report births and deaths to the local registrar within the time limit prescribed by the Registration of Births and Deaths Act and state rules."])

reg("reg-mrd-issue", "Medical Record Issue Register", "VRC/R/04", "Tracks every file leaving the medical records department and its return.", "MRD in-charge", "Weekly",
    [("Register", ["S.No", "Date", "File no. / UHID", "Patient name", "Issued to (name / dept)", "Purpose", "Issued by (sign)", "Expected return date", "Returned on", "Received by (sign)", "Remarks"],
      [0.6, 0.9, 1.1, 1.6, 1.6, 1.4, 1.1, 1, 0.9, 1.1, 1.4])])

reg("reg-handover", "Nursing Shift Handover Register", "VRC/R/05", "Patient-wise handover of care between nursing shifts.", "Ward in-charge", "Every shift",
    [("Register", ["Date", "Shift (from → to)", "Bed / UHID", "Patient name", "Diagnosis / procedure", "Condition and latest vitals", "Lines, drains, devices", "Pending tasks, medicines, investigations", "Alerts (fall, isolation, allergy, NPO)", "Handing over nurse", "Receiving nurse"],
      [0.8, 1, 0.9, 1.5, 1.4, 1.6, 1.3, 1.7, 1.4, 1, 1])])

reg("reg-crash-cart", "Crash Cart Checklist Register", "VRC/R/06", "Daily check that the emergency trolley is complete, in date and ready to use.", "Ward / ICU in-charge", "Daily and after each use",
    [("Register", ["Date", "Time", "Seal intact (Y / N)", "Seal no. (new, if opened)", "Defibrillator tested / charged", "Oxygen and suction working", "Airway and breathing items complete", "Emergency drugs complete and in date", "Items used / replaced", "Expiry due within 30 days (list)", "Checked by", "Verified by (in-charge)"],
      [0.8, 0.7, 0.9, 1, 1.1, 1.1, 1.2, 1.3, 1.5, 1.4, 0.9, 1])])

reg("reg-ot", "OT Register", "VRC/R/07", "Record of surgeries done, the team, anaesthesia and timings.", "OT in-charge", "Daily",
    [("Register", ["Date", "OT no.", "Case no.", "UHID", "Patient name", "Age / Sex", "Diagnosis", "Procedure", "Surgeon", "Assistant", "Anaesthetist", "Anaesthesia type", "Scrub nurse", "Circulating nurse", "Start", "End", "Wound class", "Implant / special equipment", "Remarks"],
      [0.8, 0.5, 0.6, 0.9, 1.3, 0.7, 1.1, 1.4, 1, 0.9, 1, 0.9, 0.9, 0.9, 0.6, 0.6, 0.7, 1, 1])])

reg("reg-cssd", "CSSD Sterilisation Register", "VRC/R/08", "Load details, indicator results and batch traceability for sterilised items.", "CSSD in-charge", "Every cycle",
    [("Register", ["Date", "Load / batch no.", "Autoclave no. / cycle no.", "Items / sets", "Department", "Temp / pressure / time", "Chemical indicator (pass / fail)", "Biological indicator (date / result)", "Loaded by", "Unloaded by", "Issued to (dept)", "Use-by date", "Remarks"],
      [0.8, 1, 1.1, 1.7, 1, 1.2, 1.1, 1.2, 0.9, 0.9, 1, 0.9, 1.1])])

reg("reg-narcotic", "Narcotic and Psychotropic Drug Register", "VRC/R/09", "Receipt, issue and balance of controlled drugs.", "Pharmacist in-charge", "Every transaction; physical stock check as per rules",
    [("Register", ["Date", "Drug name / strength / form", "Opening balance", "Received (qty, invoice no.)", "Issued (qty)", "Issued to (patient / UHID / ward)", "Prescribing doctor (reg. no.)", "Wastage / return (qty, witnessed)", "Closing balance", "Pharmacist sign", "Verified by"],
      [0.8, 1.7, 0.9, 1.3, 0.8, 1.6, 1.4, 1.4, 0.9, 1, 1])],
    ["Maintain this register in line with the Narcotic Drugs and Psychotropic Substances Act and Rules and your licence conditions; use the exact format prescribed by your licensing authority where one exists."])

reg("reg-high-alert", "High-Alert Medication Register", "VRC/R/10", "Storage checks and independent double-verification records for high-alert medicines.", "Pharmacist / ward in-charge", "Daily",
    [("Storage check", ["Date", "Drug / strength", "Storage location", "Labelled and segregated (Y / N)", "Expiry checked (Y / N)", "Stock level", "Checked by"], [0.8, 1.8, 1.4, 1.3, 1.1, 0.9, 1]),
     ("Double-check of administration", ["Date / time", "Patient / UHID", "Drug", "Dose / rate / route", "Checked by nurse 1", "Checked by nurse 2", "Remarks"], [1, 1.5, 1.4, 1.5, 1.1, 1.1, 1.2])])

reg("reg-critical-results", "Critical Results Reporting Register", "VRC/R/11", "Critical test values, who was informed and how quickly.", "Laboratory in-charge", "Every critical result",
    [("Register", ["Date / time result available", "UHID", "Patient name", "Ward / dept", "Test", "Critical value", "Reported by (lab)", "Informed to (name, designation)", "Time informed", "Read-back done (Y / N)", "Action taken", "Time taken (min)", "Remarks"],
      [1.1, 0.9, 1.4, 0.9, 1.1, 0.9, 1, 1.5, 0.8, 0.8, 1.3, 0.8, 1])])

reg("reg-bmw", "Biomedical Waste Register", "VRC/R/12", "Category-wise waste generated and handed to the common biomedical waste treatment facility (CBWTF).", "Infection control nurse", "Daily",
    [("Register", ["Date", "Department / ward", "Yellow (kg)", "Red (kg)", "White / translucent (kg)", "Blue (kg)", "Total (kg)", "Handed to CBWTF (name)", "Vehicle no.", "Pick-up time", "Manifest / receipt no.", "Hospital signature", "CBWTF signature", "Remarks"],
      [0.8, 1.3, 0.8, 0.8, 1, 0.8, 0.8, 1.4, 1, 0.8, 1.1, 1, 1, 1])],
    ["Maintain records as required by the Bio-Medical Waste Management Rules, 2016 (as amended) and your state pollution control board's conditions."])

reg("reg-hai", "Hospital-Acquired Infection Surveillance Register", "VRC/R/13", "Device-associated and surgical-site infections, for surveillance and review.", "Infection control nurse", "Monthly review",
    [("Register", ["Date identified", "UHID", "Patient name", "Ward / ICU", "Infection type (CLABSI / CAUTI / VAP / SSI / other)", "Device or procedure", "Date of insertion / surgery", "Date of onset", "Site", "Culture date / organism", "Device days at onset", "Action taken", "Reviewed by", "Remarks"],
      [0.9, 0.9, 1.3, 0.9, 1.5, 1.2, 1, 0.9, 0.9, 1.3, 0.8, 1.3, 0.9, 1])])

reg("reg-fire-drill", "Fire Drill and Equipment Register", "VRC/R/14", "Mock drills, extinguisher checks and refills.", "Safety officer", "Monthly / quarterly",
    [("Drill record", ["Date", "Type (fire / evacuation / mock)", "Area / department", "Participants (no.)", "Time to respond / evacuate", "Observations", "Gaps and actions (owner, date)", "Conducted by"], [0.8, 1.3, 1.3, 0.9, 1.1, 1.8, 1.8, 1.1]),
     ("Fire extinguisher and equipment check", ["Location", "Type / capacity", "Serial no.", "Last refill date", "Next refill due", "Date checked", "Pressure / seal ok (Y / N)", "Initials"], [1.6, 1.2, 1, 1, 1, 0.9, 1.2, 0.7])])

reg("reg-equipment", "Equipment Breakdown and Maintenance Register", "VRC/R/15", "Complaints, downtime, preventive maintenance and calibration.", "Biomedical engineer", "Weekly",
    [("Register", ["Date / time of complaint", "Dept", "Equipment / asset no.", "Problem reported", "Reported by", "Attended by / time", "Cause found", "Action / parts replaced", "Restored date / time", "Downtime (hrs)", "Vendor involved", "Cost (Rs.)", "PM / calibration due", "Sign"],
      [1, 0.8, 1.2, 1.5, 0.9, 1, 1.1, 1.5, 1, 0.7, 0.9, 0.7, 1, 0.7])])

reg("reg-dg", "DG Set and Power Log Book", "VRC/R/16", "Running hours, fuel and automatic changeover tests of the generator.", "Maintenance in-charge", "Daily",
    [("Log", ["Date", "Mains failure (time)", "DG started (time)", "Load taken (time)", "Mains restored (time)", "DG stopped (time)", "Meter reading start", "Meter reading end", "Running hours", "Fuel level start", "Fuel level end", "Fuel added (litres)", "Oil / coolant ok (Y / N)", "Auto-changeover test (Y / N)", "Operator sign", "Remarks"],
      [0.8, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.8, 0.8, 0.8, 0.8, 0.8, 0.9, 0.8, 1])])
