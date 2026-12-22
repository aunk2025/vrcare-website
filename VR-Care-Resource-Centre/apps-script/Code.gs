/**
 * VR Care Resource Centre: lead capture + file release.
 *
 * Sheet tabs (created automatically on first run of setup()):
 *   Leads : every download request (timestamp, name, email, city, hospital, resource, page ...)
 *   Files : optional manual links. id | title | category | url
 *
 * How files are found (in this order):
 *   1. The "Files" tab: if a resource id has a url there, that link is returned (overrides everything).
 *   2. The Drive folder FILES_FOLDER_ID: it holds one sub-folder per resource id (frm-admission, reg-ot ...),
 *      each containing that resource's PDF / DOCX / XLSX / PNG files. All of them are offered for download.
 *
 * The website never contains file links. Links are returned only after a lead row is saved.
 */

var FILES_FOLDER_ID = "";   // Drive folder ID of the uploaded "downloads" folder (the part after /folders/ in its URL)
var REQUEST_EMAIL = "afzal@vrcare.in";   // gets an email for every "Request a resource" submission
var NOTIFY_EMAIL = "";      // optional, e.g. "info@vrcare.in": gets an email for each NEW lead (not repeat downloads)

function setup() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var leads = ss.getSheetByName("Leads") || ss.insertSheet("Leads");
  if (leads.getLastRow() === 0) {
    leads.appendRow(["Timestamp", "Name", "Email", "City", "Hospital", "Resource ID", "Resource", "Category", "Page", "Referrer", "Returning visitor"]);
    leads.setFrozenRows(1);
  }
  requestsSheet(ss);
  chatsSheet(ss);
  var files = ss.getSheetByName("Files") || ss.insertSheet("Files");
  if (files.getLastRow() === 0) {
    files.appendRow(["id", "title", "category", "url"]);
    files.setFrozenRows(1);
  }
}

function requestsSheet(ss) {
  var sh = ss.getSheetByName("Requests") || ss.insertSheet("Requests");
  if (sh.getLastRow() === 0) {
    sh.appendRow(["Timestamp", "Document requested", "Department", "Name", "Email", "Hospital", "Page"]);
    sh.setFrozenRows(1);
  }
  return sh;
}

// "Request a resource" form on the Resource Centre page
function handleRequest(d) {
  var doc = String(d.document || "").trim().slice(0, 150);
  var dept = String(d.department || "").trim().slice(0, 100);
  var name = String(d.name || "").trim().slice(0, 80);
  var email = String(d.email || "").trim().toLowerCase().slice(0, 120);
  var hospital = String(d.hospital || "").trim().slice(0, 120);
  if (doc.length < 2 || dept.length < 2 || name.length < 2 || hospital.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
    return json({ ok: false, error: "invalid" });
  }
  requestsSheet(SpreadsheetApp.getActiveSpreadsheet()).appendRow([new Date(), safe(doc), safe(dept), safe(name), safe(email), safe(hospital), safe(d.page)]);
  try {
    MailApp.sendEmail({
      to: REQUEST_EMAIL,
      replyTo: email,
      subject: "Resource request: " + doc + " (" + hospital + ")",
      body: "A visitor asked for a resource on the VR Care Resource Centre.\n\n" +
            "Document: " + doc + "\n" +
            "Department: " + dept + "\n" +
            "Name: " + name + "\n" +
            "Email: " + email + "\n" +
            "Hospital: " + hospital + "\n" +
            "Page: " + (d.page || "") + "\n\n" +
            "Reply to this email to answer them directly."
    });
  } catch (err) { /* the request is already saved in the Requests tab even if mail fails */ }
  return json({ ok: true });
}

function chatsSheet(ss) {
  var sh = ss.getSheetByName("Chats") || ss.insertSheet("Chats");
  if (sh.getLastRow() === 0) {
    sh.appendRow(["Timestamp", "Name", "Email", "Phone", "Hospital and city", "Message", "Page"]);
    sh.setFrozenRows(1);
  }
  return sh;
}

// "Talk to our team" form inside the website chatbot
function handleChat(d) {
  var name = String(d.name || "").trim().slice(0, 80);
  var email = String(d.email || "").trim().toLowerCase().slice(0, 120);
  var phone = String(d.phone || "").trim().slice(0, 25);
  var hospital = String(d.hospital || "").trim().slice(0, 120);
  var message = String(d.message || "").trim().slice(0, 600);
  if (name.length < 2 || hospital.length < 2 || message.length < 3 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
    return json({ ok: false, error: "invalid" });
  }
  chatsSheet(SpreadsheetApp.getActiveSpreadsheet()).appendRow([new Date(), safe(name), safe(email), safe(phone), safe(hospital), safe(message), safe(d.page)]);
  try {
    MailApp.sendEmail({
      to: REQUEST_EMAIL,
      replyTo: email,
      subject: "Website chat enquiry: " + name + " (" + hospital + ")",
      body: "A visitor left details in the website chatbot.\n\n" +
            "Name: " + name + "\n" +
            "Email: " + email + "\n" +
            "Phone: " + (phone || "-") + "\n" +
            "Hospital and city: " + hospital + "\n" +
            "Message: " + message + "\n" +
            "Page: " + (d.page || "") + "\n\n" +
            "Reply to this email to answer them directly."
    });
  } catch (err) { /* the enquiry is already saved in the Chats tab even if mail fails */ }
  return json({ ok: true });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var d = JSON.parse(e.postData.contents || "{}");
    if (d.type === "request") return handleRequest(d);
    if (d.type === "chat") return handleChat(d);
    var name = String(d.name || "").trim().slice(0, 80);
    var email = String(d.email || "").trim().toLowerCase().slice(0, 120);
    var city = String(d.city || "").trim().slice(0, 60);
    var hospital = String(d.hospital || "").trim().slice(0, 120);
    var id = String(d.resourceId || "").trim().slice(0, 60);

    if (name.length < 2 || city.length < 2 || hospital.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || !/^[a-z0-9-]+$/.test(id)) {
      return json({ ok: false, error: "invalid" });
    }

    var ss = SpreadsheetApp.getActiveSpreadsheet();
    ss.getSheetByName("Leads").appendRow([
      new Date(), safe(name), safe(email), safe(city), safe(hospital), id, safe(d.resourceTitle), safe(d.category),
      safe(d.page), safe(d.referrer), d.returning ? "yes" : "no"
    ]);

    if (NOTIFY_EMAIL && !d.returning) {
      MailApp.sendEmail(NOTIFY_EMAIL, "New resource download lead: " + name,
        name + " <" + email + ">, " + hospital + ", " + city + " downloaded: " + d.resourceTitle + "\n" + d.page);
    }

    return json({ ok: true, files: lookupFiles(ss, id) });
  } catch (err) {
    return json({ ok: false, error: "server" });
  } finally {
    lock.releaseLock();
  }
}

function lookupFiles(ss, id) {
  // 1) manual override in the Files tab
  var rows = ss.getSheetByName("Files").getDataRange().getValues();
  for (var i = 1; i < rows.length; i++) {
    if (String(rows[i][0]).trim() === id) {
      var u = String(rows[i][3] || "").trim();
      if (u) return [{ label: "file", url: u }];
    }
  }
  // 2) Drive folder
  if (!FILES_FOLDER_ID) return [];
  var cache = CacheService.getScriptCache();
  var hit = cache.get("files:" + id);
  if (hit) return JSON.parse(hit);

  var out = [];
  var folders = DriveApp.getFolderById(FILES_FOLDER_ID).getFoldersByName(id);
  if (folders.hasNext()) {
    var it = folders.next().getFiles();
    while (it.hasNext()) {
      var f = it.next();
      var ext = String(f.getName()).split(".").pop().toLowerCase();
      out.push({ label: labelFor(ext), url: "https://drive.google.com/uc?export=download&id=" + f.getId(), ext: ext });
    }
  }
  var order = { pdf: 1, docx: 2, xlsx: 3, png: 4 };
  out.sort(function (a, b) { return (order[a.ext] || 9) - (order[b.ext] || 9); });
  out = out.map(function (o) { return { label: o.label, url: o.url }; });
  if (out.length) cache.put("files:" + id, JSON.stringify(out), 600);
  return out;
}

function labelFor(ext) {
  return { pdf: "PDF", docx: "Word", xlsx: "Excel", png: "PNG image" }[ext] || ext.toUpperCase();
}

// Stops values like "=HYPERLINK(...)" being run as formulas in the sheet.
function safe(v) {
  v = String(v || "").slice(0, 500);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
