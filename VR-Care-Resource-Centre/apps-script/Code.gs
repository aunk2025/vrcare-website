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
var NOTIFY_EMAIL = "";      // optional, e.g. "info@vrcare.in": gets an email for each NEW lead (not repeat downloads)

function setup() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var leads = ss.getSheetByName("Leads") || ss.insertSheet("Leads");
  if (leads.getLastRow() === 0) {
    leads.appendRow(["Timestamp", "Name", "Email", "City", "Hospital", "Resource ID", "Resource", "Category", "Page", "Referrer", "Returning visitor"]);
    leads.setFrozenRows(1);
  }
  var files = ss.getSheetByName("Files") || ss.insertSheet("Files");
  if (files.getLastRow() === 0) {
    files.appendRow(["id", "title", "category", "url"]);
    files.setFrozenRows(1);
  }
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var d = JSON.parse(e.postData.contents || "{}");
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
