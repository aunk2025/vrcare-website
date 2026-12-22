/* VR Care Resource Centre: download gate.
 * No file link exists in the page HTML. When a visitor submits name + email + city + hospital, the lead is
 * sent to a Google Apps Script web app, saved in a Google Sheet, and only then does the script return the
 * download links for that resource.
 */
(function () {
  "use strict";

  // ======= SETTINGS =======
  // Paste your Apps Script Web App URL here (ends with /exec). Leave empty to run in demo mode.
  var LEAD_ENDPOINT = "https://script.google.com/macros/s/AKfycbwjacjArlhLYrYffRqGop7jZY3mHXXhnsdgEb0oFul6UUJQqJhENLJYG1sU-uPzJ4cD/exec";
  window.VRC_ENDPOINT = LEAD_ENDPOINT;
  var REMEMBER_DAYS = 90; // how long a visitor stays "unlocked" on this device
  // ========================

  var KEY = "vrcare_rc_lead_v3";
  var modal = document.getElementById("rc-gate");
  if (!modal) return;
  var form = document.getElementById("rc-gate-form");
  var errBox = form.querySelector(".rc-error");
  var linksBox = modal.querySelector("[data-file-links]");
  var doneMsg = modal.querySelector("[data-done-msg]");
  var current = null, lastFocus = null;
  var fName = form.elements["name"], fEmail = form.elements["email"], fCity = form.elements["city"], fHosp = form.elements["hospital"], fHp = form.elements["company"];

  function store(get, val) {
    try {
      if (!get) return localStorage.setItem(KEY, JSON.stringify(val));
      var v = JSON.parse(localStorage.getItem(KEY) || "null");
      if (v && v.email && Date.now() - v.t < REMEMBER_DAYS * 864e5) return v;
    } catch (e) {}
    return null;
  }
  function forget() { try { localStorage.removeItem(KEY); } catch (e) {} }

  function step(name) {
    modal.querySelectorAll("[data-step]").forEach(function (el) { el.hidden = el.getAttribute("data-step") !== name; });
  }
  function open(res) {
    current = res; lastFocus = document.activeElement;
    modal.querySelectorAll("[data-res-title]").forEach(function (el) { el.textContent = res.title; });
    modal.hidden = false; document.body.classList.add("rc-lock");
  }
  function close() {
    modal.hidden = true; document.body.classList.remove("rc-lock");
    if (lastFocus) lastFocus.focus();
  }

  function cleanEmail(raw) {
    var e = String(raw || "").trim().toLowerCase();
    return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e) ? e : null;
  }

  function showError(msg) { errBox.textContent = msg; errBox.hidden = !msg; }

  function request(lead) {
    var payload = {
      name: lead.name, email: lead.email, city: lead.city, hospital: lead.hospital,
      resourceId: current.id, resourceTitle: current.title, category: current.category,
      page: location.href, referrer: document.referrer || "", returning: !!lead.returning
    };
    if (!LEAD_ENDPOINT) {
      console.warn("[VR Care resources] LEAD_ENDPOINT not set: demo mode, lead not saved:", payload);
      // On a local dev server only, list the generated files so the flow can be tested end to end.
      if (/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) {
        var dir = "/VR-Care-Resource-Centre/downloads/" + current.id + "/";
        return fetch(dir).then(function (r) { return r.text(); }).then(function (html) {
          var files = [];
          html.replace(/href="([^"]+\.(pdf|docx|xlsx|png))"/gi, function (m, h, ext) {
            files.push({ label: ext.toUpperCase(), url: dir + h });
          });
          return { ok: true, files: files, demo: true };
        }).catch(function () { return { ok: true, files: [], demo: true }; });
      }
      return new Promise(function (r) { setTimeout(function () { r({ ok: true, files: [], demo: true }); }, 500); });
    }
    // text/plain keeps this a "simple" request, so Apps Script accepts it without a CORS preflight.
    return fetch(LEAD_ENDPOINT, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(payload) })
      .then(function (r) { return r.json(); });
  }

  function renderLinks(files) {
    linksBox.textContent = "";
    files.forEach(function (f) {
      var a = document.createElement("a");
      a.className = "rc-btn rc-btn-full"; a.href = f.url; a.setAttribute("download", ""); a.rel = "noopener";
      a.textContent = "Download " + (f.label || "file");
      linksBox.appendChild(a);
    });
    linksBox.hidden = files.length === 0;
  }

  function unlock(lead) {
    step("loading");
    request(lead).then(function (res) {
      if (!res || !res.ok) throw new Error(res && res.error || "failed");
      var files = res.files || (res.url ? [{ label: "file", url: res.url }] : []);
      var first = lead.name.split(" ")[0];
      if (files.length) {
        renderLinks(files);
        doneMsg.textContent = "Thanks, " + first + ". Choose a format to download “" + current.title + "”.";
      } else {
        renderLinks([]);
        doneMsg.textContent = res.demo
          ? "Demo mode: the form works, but no lead was saved. Add the Apps Script URL in resources.js to go live."
          : "Thanks, " + first + ". This file is being finalised. Our team will WhatsApp it to you shortly.";
      }
      step("done");
      if (window.gtag) gtag("event", "generate_lead", { resource_id: current.id, resource_title: current.title });
      if (window.fbq) fbq("track", "Lead", { content_name: current.title });
    }).catch(function () {
      step("form");
      showError("Something went wrong. Please try again, or WhatsApp us on +91 93263 30109.");
    });
  }

  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest("[data-resource]");
    if (btn) {
      ev.preventDefault();
      open({ id: btn.getAttribute("data-resource"), title: btn.getAttribute("data-title"), category: btn.getAttribute("data-category") || "" });
      var saved = store(true);
      // Always ask before a download; saved details are only used to pre-fill the form.
      step("form"); showError(""); form.reset();
      if (saved) { fName.value = saved.name || ""; fEmail.value = saved.email || ""; fCity.value = saved.city || ""; fHosp.value = saved.hospital || ""; }
      setTimeout(function () { fName.focus(); }, 30);
      return;
    }
    if (ev.target.closest("[data-close]") || ev.target === modal) close();
    if (ev.target.closest("[data-forget]")) { forget(); form.reset(); step("form"); fName.focus(); }
  });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && !modal.hidden) close(); });

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (fHp.value) return; // honeypot: bots fill hidden fields
    var name = fName.value.trim().replace(/\s+/g, " ");
    var email = cleanEmail(fEmail.value);
    var city = fCity.value.trim().replace(/\s+/g, " ");
    var hospital = fHosp.value.trim().replace(/\s+/g, " ");
    if (name.length < 2) return showError("Please enter your name.");
    if (!email) return showError("Please enter a valid email ID.");
    if (city.length < 2) return showError("Please enter your city.");
    if (hospital.length < 2) return showError("Please enter your hospital name.");
    showError("");
    store(false, { name: name, email: email, city: city, hospital: hospital, t: Date.now() });
    unlock({ name: name, email: email, city: city, hospital: hospital, returning: false });
  });

  // Search filter on category pages
  var search = document.querySelector(".rc-search");
  if (search) {
    var cards = Array.prototype.slice.call(document.querySelectorAll(".rc-card"));
    var groups = Array.prototype.slice.call(document.querySelectorAll(".rc-group"));
    var empty = document.querySelector(".rc-empty");
    search.addEventListener("input", function () {
      var q = search.value.trim().toLowerCase(), any = false;
      cards.forEach(function (c) { var hit = !q || c.textContent.toLowerCase().indexOf(q) > -1; c.hidden = !hit; any = any || hit; });
      groups.forEach(function (g) { g.hidden = !g.querySelector(".rc-card:not([hidden])"); });
      if (empty) empty.hidden = any;
    });
  }
})();

/* Request-a-resource form (hub page). Posts {type:"request", ...} to the same Apps Script web app. */
(function () {
  "use strict";
  var box = document.getElementById("rc-request");
  if (!box) return;
  var form = document.getElementById("rc-request-form");
  var err = form.querySelector(".rc-error");
  function step(n) { box.querySelectorAll("[data-rq-step]").forEach(function (el) { el.hidden = el.getAttribute("data-rq-step") !== n; }); }
  function openBox() { box.hidden = false; document.body.classList.add("rc-lock"); step("form"); err.hidden = true; form.reset(); setTimeout(function () { form.elements["document"].focus(); }, 30); }
  function closeBox() { box.hidden = true; document.body.classList.remove("rc-lock"); }
  function fail(msg) { err.textContent = msg; err.hidden = !msg; }

  document.addEventListener("click", function (ev) {
    if (ev.target.closest("[data-open-request]")) { ev.preventDefault(); openBox(); return; }
    if (ev.target.closest("[data-rq-close]") || ev.target === box) closeBox();
  });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && !box.hidden) closeBox(); });

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var f = form.elements;
    if (f["company"].value) return; // honeypot
    var clean = function (v) { return String(v || "").trim().replace(/\s+/g, " "); };
    var d = { type: "request", document: clean(f["document"].value), department: clean(f["department"].value), name: clean(f["name"].value),
              email: clean(f["email"].value).toLowerCase(), hospital: clean(f["hospital"].value), page: location.href };
    if (d.document.length < 2) return fail("Please enter the name of the document.");
    if (d.department.length < 2) return fail("Please enter the department it is used for.");
    if (d.name.length < 2) return fail("Please enter your name.");
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email)) return fail("Please enter a valid email ID.");
    if (d.hospital.length < 2) return fail("Please enter the name of your hospital.");
    fail(""); step("loading");
    var endpoint = window.VRC_ENDPOINT;
    var send = endpoint
      ? fetch(endpoint, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(d) }).then(function (r) { return r.json(); })
      : Promise.resolve({ ok: true });
    send.then(function (res) {
      if (!res || !res.ok) throw new Error("failed");
      step("done");
      if (window.gtag) gtag("event", "generate_lead", { resource_title: "request: " + d.document });
    }).catch(function () { step("form"); fail("Something went wrong. Please try again, or WhatsApp us on +91 93263 30109."); });
  });
})();
