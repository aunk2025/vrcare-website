/* VR Care guided FAQ chatbot.
 * Self-contained: injects its own styles and chat bubble. No third-party service.
 * Answers come from the KNOWLEDGE list below (edit it to change what the bot says).
 * "Talk to our team" collects name, email, phone, hospital and a message and posts it to the same Google Apps Script
 * web app as the Resource Centre (type "chat"), which saves it in the Chats tab and emails the team.
 */
(function () {
  "use strict";
  if (window.__vrcChat) return;
  window.__vrcChat = true;

  // ======= SETTINGS =======
  var LEAD_ENDPOINT = "https://script.google.com/macros/s/AKfycbwjacjArlhLYrYffRqGop7jZY3mHXXhnsdgEb0oFul6UUJQqJhENLJYG1sU-uPzJ4cD/exec";
  var PHONE = "+91 93263 30109", PHONE_LINK = "tel:+919326330109", WHATSAPP = "https://wa.me/919326330109", EMAIL = "info@vrcare.in";
  // ========================

  var script = document.currentScript || (function () { var s = document.getElementsByTagName("script"); return s[s.length - 1]; })();
  var BASE = new URL(".", script.src).href;
  var L = function (p) { return BASE + p; };

  var SERVICES = [
    ["Hospital Operations & Management", "hospital-operations-and-management/index.html"],
    ["Operational & Management Audit", "hospital-operational-and-management-audit/index.html"],
    ["Turnaround & Profitability", "hospital-turnaround-and-profitability/index.html"],
    ["New Hospital Project Planning", "new-hospital-project-planning/index.html"],
    ["NABH & JCI Accreditation", "nabh-jci-and-international-healthcare-accreditations/index.html"],
    ["Feasibility Study & DPR", "hospital-feasibility-study-dpr/index.html"],
    ["Digital Transformation, HMIS & AI", "hospital-digital-transformation-hmis-ai/index.html"],
    ["Training & Capacity Building", "hospital-training-capacity-building/index.html"]
  ];

  var KNOWLEDGE = [
    { id: "services", kw: ["service", "services", "offer", "what do you do", "help with", "consult"],
      text: "VR Care is a hospital operations and management consulting firm. We support hospitals across India with operations, audits, turnarounds, new-hospital planning, accreditation, digital systems and training. Pick an area:",
      links: SERVICES },
    { id: "om", kw: ["operation", "operations", "management", "o&m", "o and m", "run my hospital", "manage my hospital", "takeover", "outsourc"],
      text: "Our Hospital Operations & Management service helps hospitals run efficiently, profitably and predictably, from structured management support to full operations takeover.",
      links: [["Hospital Operations & Management", "hospital-operations-and-management/index.html"], ["O&M pricing and engagement models", "hospital-o-and-m-pricing/index.html"]] },
    { id: "audit", kw: ["audit", "gap", "leakage", "inefficien", "review my hospital", "assessment"],
      text: "Our Operational & Management Audit is a deep-dive review that identifies inefficiencies, compliance gaps and revenue leakage, and ends with a clear improvement roadmap.",
      links: [["Operational & Management Audit", "hospital-operational-and-management-audit/index.html"]] },
    { id: "turnaround", kw: ["turnaround", "loss", "losses", "profit", "profitability", "revenue", "not performing", "underperform", "ebitda"],
      text: "If your hospital is making losses or underperforming, our Turnaround & Profitability service works on financial losses, operational inefficiency and patient satisfaction to restore sustainable growth.",
      links: [["Turnaround & Profitability", "hospital-turnaround-and-profitability/index.html"], ["Blog: why hospitals underperform", "blog/why-hospitals-underperform.html"]] },
    { id: "new", kw: ["new hospital", "start a hospital", "open a hospital", "setup", "set up", "planning", "build a hospital", "launch", "commission", "project"],
      text: "Planning a new hospital? We support the full journey: feasibility, layout, licensing, staffing, SOPs, equipment and launch readiness.",
      links: [["New Hospital Project Planning", "new-hospital-project-planning/index.html"], ["Feasibility Study & DPR", "hospital-feasibility-study-dpr/index.html"], ["Pre-opening checklists (free)", "hospital-resources/pre-opening-checklist/index.html"]] },
    { id: "feasibility", kw: ["feasibility", "dpr", "detailed project report", "investment", "viability", "financial model"],
      text: "We prepare hospital feasibility studies and Detailed Project Reports covering market analysis, financial modelling and investment viability for new and expanding hospitals.",
      links: [["Feasibility Study & DPR", "hospital-feasibility-study-dpr/index.html"]] },
    { id: "nabh", kw: ["nabh", "jci", "accreditation", "accredit", "quality standard", "nabl"],
      text: "We provide end-to-end NABH and JCI accreditation consulting: gap analysis, documentation, audit preparation and compliance. You can also download free NABH-ready formats from our Resource Centre.",
      links: [["NABH & JCI Accreditation", "nabh-jci-and-international-healthcare-accreditations/index.html"], ["NABH Readiness forms (free)", "hospital-resources/nabh-readiness/index.html"]] },
    { id: "digital", kw: ["hmis", "his ", "emr", "software", "digital", "super dr", "ai ", "artificial", "crm", "automation", "dashboard"],
      text: "Our Digital Transformation service covers integrated HMIS and EMR, AI-assisted automation, patient engagement and real-time dashboards, including Super Dr\u2122.",
      links: [["Digital Transformation, HMIS & AI", "hospital-digital-transformation-hmis-ai/index.html"]] },
    { id: "training", kw: ["training", "capacity", "workshop", "staff skills", "nurse training", "leadership development", "upskill"],
      text: "We run practical training in leadership, nursing, operations, patient experience, TPA, marketing, SOPs, HMIS and AI to improve staff performance.",
      links: [["Training & Capacity Building", "hospital-training-capacity-building/index.html"]] },
    { id: "pricing", kw: ["price", "pricing", "cost", "costs", "fee", "fees", "charges", "how much", "quote", "quotation", "rate", "budget", "engagement model"],
      text: "Pricing depends on the size and complexity of your hospital and how closely we are involved, so we do not publish fixed rates. Our engagement models page explains the options, and our team can give you a proposal after a short discussion.",
      links: [["O&M pricing and engagement models", "hospital-o-and-m-pricing/index.html"]], chips: ["Talk to our team"] },
    { id: "resources", kw: ["resource", "resources", "form", "forms", "download", "template", "templates", "consent", "register", "registers", "signage", "checklist", "sop", "sops", "format", "free"],
      text: "Our free Resource Centre has hundreds of ready-to-use hospital documents: clinical and nursing forms, consent forms, registers, NABH readiness formats, signage, licence checklists and pre-opening checklists. You enter your name, email, city and hospital to download.",
      links: [["Open the Resource Centre", "hospital-resources/index.html"], ["Consent forms", "hospital-resources/consent-forms/index.html"], ["Clinical forms", "hospital-resources/clinical-forms/index.html"]],
      chips: ["Request a document"] },
    { id: "request", kw: ["request a document", "specific document", "missing form", "need a form", "not listed"],
      text: "If you cannot find a document you need, use the \u201cNeed a specific resource?\u201d form near the bottom of the Resource Centre page and tell us the document and department. We will review it and add it.",
      links: [["Resource Centre", "hospital-resources/index.html"]] },
    { id: "afzal", kw: ["afzal", "founder", "who are you", "who runs", "about vr care", "about you", "experience", "team", "leadership"],
      text: "VR Care is led by Afzal Shaikh, a hospital operations and turnaround consultant with over 25 years of experience in hospital management, and founder of Super Dr\u2122.",
      links: [["About Afzal Shaikh", "afzal-shaikh-hospital-operations-consultant/index.html"], ["About VR Care", "about.html"]] },
    { id: "ranchi", kw: ["ranchi", "jharkhand"],
      text: "Yes, we support hospitals in Ranchi and across Jharkhand with operations, staffing, billing, TPA and growth.",
      links: [["Hospital Management in Ranchi", "hospital-operations-management-ranchi/index.html"]] },
    { id: "blog", kw: ["blog", "article", "articles", "read", "insights", "learn"],
      text: "Our blog covers hospital KPIs, EBITDA, manpower planning, TPA claims, NABH vs NABL, SOPs, revenue leakage and more.",
      links: [["Read the blog", "blog/index.html"]] },
    { id: "circle", kw: ["community", "circle", "network", "leaders circle", "join"],
      text: "The Global Healthcare Leaders Circle is a curated community of hospital operations leaders, administrators and healthcare executives.",
      links: [["Leaders Circle", "global-healthcare-leaders-circle/index.html"]] },
    { id: "contact", kw: ["contact", "call", "phone", "email", "address", "office", "location", "where are you", "mumbai", "reach", "whatsapp", "book", "consultation", "meeting", "appointment"],
      text: "You can reach VR Care at " + PHONE + " (call or WhatsApp) or " + EMAIL + ". Our office is at First Floor, Pinnacle Business Park, Andheri East, Mumbai.",
      links: [["Call " + PHONE, null, PHONE_LINK], ["WhatsApp us", null, WHATSAPP], ["Contact page", "contact.html"]], chips: ["Talk to our team"] },
    { id: "hello", kw: ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "namaste"],
      text: "Hello! I can answer questions about VR Care's services, pricing, free resources and accreditation. What would you like to know?" },
    { id: "thanks", kw: ["thank", "thanks", "thx"], text: "You're welcome! If you would like a person to follow up, choose \u201cTalk to our team\u201d." }
  ];

  var CHIPS = ["Our services", "Pricing", "Free resources", "NABH accreditation", "Start a new hospital", "Talk to our team"];
  var CHIP_MAP = { "Our services": "services", "Pricing": "pricing", "Free resources": "resources", "NABH accreditation": "nabh",
                   "Start a new hospital": "new", "Request a document": "request" };

  // ---------- styles ----------
  var css = '' +
  '.vrc-fab{position:fixed;right:30px;bottom:180px;width:60px;height:60px;border:3px solid #00c9a7;border-radius:50%;background:#fff;color:#0b1120;cursor:pointer;z-index:1001;box-shadow:0 4px 20px rgba(0,0,0,.3);display:flex;align-items:center;justify-content:center;transition:transform .2s,box-shadow .2s;font-family:inherit}' +
  '.vrc-fab.vrc-solo{bottom:30px}.vrc-fab:hover{transform:scale(1.08);box-shadow:0 8px 28px rgba(0,201,167,.45)}.vrc-fab:focus-visible,.vrc-x:focus-visible,.vrc-chip:focus-visible,.vrc-send:focus-visible{outline:3px solid #00c9a7;outline-offset:2px}' +
  '.vrc-fab svg{width:28px;height:28px}.vrc-fab .vrc-dot{position:absolute;top:6px;right:6px;width:12px;height:12px;border-radius:50%;background:#00c9a7;border:2px solid #fff}' +
  '.vrc-tip{position:fixed;right:100px;bottom:192px;background:#fff;color:#0b1120;padding:10px 14px;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.2);font:600 14px/1.3 Inter,system-ui,sans-serif;z-index:1001;max-width:210px}' +
  '.vrc-fab.vrc-solo~.vrc-tip{bottom:42px}.vrc-tip[hidden]{display:none}' +
  '.vrc-panel{position:fixed;right:30px;bottom:30px;width:380px;max-width:calc(100vw - 24px);height:min(600px,calc(100vh - 60px));background:#fff;border-radius:18px;box-shadow:0 18px 60px rgba(0,0,0,.35);z-index:1002;display:flex;flex-direction:column;overflow:hidden;font:15px/1.5 Inter,system-ui,sans-serif;color:#1b2433}' +
  '.vrc-panel[hidden]{display:none}.vrc-head{background:#0b1120;color:#fff;padding:14px 16px;display:flex;align-items:center;gap:12px}' +
  '.vrc-av{width:38px;height:38px;border-radius:50%;background:#00c9a7;color:#0b1120;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}' +
  '.vrc-head h2{font-size:16px;margin:0;color:#fff;line-height:1.2}.vrc-head p{margin:2px 0 0;font-size:12.5px;color:rgba(255,255,255,.75)}' +
  '.vrc-x{margin-left:auto;background:none;border:0;color:#fff;font-size:26px;line-height:1;cursor:pointer;padding:4px 8px;border-radius:8px}.vrc-x:hover{background:rgba(255,255,255,.12)}' +
  '.vrc-log{flex:1;overflow-y:auto;padding:16px;background:#f4f7fa;display:flex;flex-direction:column;gap:10px}' +
  '.vrc-m{max-width:88%;padding:10px 13px;border-radius:14px;word-wrap:break-word}.vrc-bot{background:#fff;border:1px solid #e3e9f0;align-self:flex-start;border-bottom-left-radius:4px}' +
  '.vrc-me{background:#00a88a;color:#fff;align-self:flex-end;border-bottom-right-radius:4px}' +
  '.vrc-links{display:flex;flex-direction:column;gap:6px;margin-top:8px}.vrc-links a{display:block;padding:8px 11px;border:1px solid #cfe9e3;background:#effaf7;color:#067a64;border-radius:9px;text-decoration:none;font-weight:600;font-size:14px}.vrc-links a:hover{background:#dff5ef}' +
  '.vrc-chips{display:flex;flex-wrap:wrap;gap:7px;padding:0 16px 12px;background:#f4f7fa}.vrc-chip{border:1px solid #00a88a;background:#fff;color:#067a64;border-radius:999px;padding:6px 12px;font:600 13.5px Inter,system-ui,sans-serif;cursor:pointer}.vrc-chip:hover{background:#effaf7}' +
  '.vrc-form[hidden]{display:none}.vrc-form{padding:12px 16px;background:#fff;border-top:1px solid #e3e9f0;display:flex;gap:8px}.vrc-form input{flex:1;border:1px solid #cdd6e0;border-radius:999px;padding:10px 14px;font:15px Inter,system-ui,sans-serif;min-width:0}.vrc-form input:focus{outline:2px solid #00c9a7;border-color:transparent}' +
  '.vrc-send{border:0;background:#00a88a;color:#fff;border-radius:999px;padding:0 16px;font-weight:700;cursor:pointer}' +
  '.vrc-lead{background:#fff;border:1px solid #e3e9f0;border-radius:14px;padding:12px;align-self:stretch;display:flex;flex-direction:column;gap:8px}.vrc-lead label{font-size:12.5px;font-weight:600;color:#3b4658;display:flex;flex-direction:column;gap:3px}' +
  '.vrc-lead input,.vrc-lead textarea{border:1px solid #cdd6e0;border-radius:9px;padding:8px 10px;font:14.5px Inter,system-ui,sans-serif;width:100%;box-sizing:border-box}.vrc-lead textarea{resize:vertical;min-height:60px}' +
  '.vrc-lead button{border:0;background:#00a88a;color:#fff;border-radius:9px;padding:10px;font-weight:700;cursor:pointer;font-size:14.5px}.vrc-err{color:#b3261e;font-size:13px;margin:0}.vrc-hp{position:absolute!important;left:-9999px!important;opacity:0}' +
  '.vrc-note{font-size:11.5px;color:#6b7690;text-align:center;padding:0 16px 10px;background:#fff;margin:0}.vrc-note a{color:#067a64}' +
  '@media(max-width:768px){.vrc-fab{right:20px;bottom:150px;width:50px;height:50px}.vrc-fab.vrc-solo{bottom:20px}.vrc-fab svg{width:24px;height:24px}.vrc-tip{right:80px;bottom:158px}.vrc-fab.vrc-solo~.vrc-tip{bottom:28px}' +
  '.vrc-panel{right:0;bottom:0;width:100vw;max-width:100vw;height:86vh;border-radius:18px 18px 0 0}}' +
  '@media(prefers-reduced-motion:reduce){.vrc-fab{transition:none}}';
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  // ---------- DOM ----------
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }

  var fab = el("button", "vrc-fab");
  fab.type = "button"; fab.setAttribute("aria-label", "Open VR Care chat"); fab.setAttribute("aria-haspopup", "dialog");
  fab.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg><span class="vrc-dot"></span>';
  var tip = el("div", "vrc-tip", "Questions? Ask VR Care"); tip.hidden = true;

  var panel = el("div", "vrc-panel"); panel.hidden = true; panel.setAttribute("role", "dialog"); panel.setAttribute("aria-label", "VR Care chat assistant");
  var head = el("div", "vrc-head");
  var av = el("div", "vrc-av", "VR");
  var ht = el("div"); var h2 = el("h2", "", "VR Care Assistant"); var hp = el("p", "", "Hospital operations and management");
  ht.appendChild(h2); ht.appendChild(hp);
  var xb = el("button", "vrc-x", "\u00d7"); xb.type = "button"; xb.setAttribute("aria-label", "Close chat");
  head.appendChild(av); head.appendChild(ht); head.appendChild(xb);
  var log = el("div", "vrc-log"); log.setAttribute("role", "log"); log.setAttribute("aria-live", "polite");
  var chips = el("div", "vrc-chips");
  var form = el("form", "vrc-form"); form.setAttribute("autocomplete", "off");
  var input = el("input"); input.type = "text"; input.maxLength = 200; input.placeholder = "Type your question\u2026"; input.setAttribute("aria-label", "Type your question");
  var send = el("button", "vrc-send", "Send"); send.type = "submit";
  form.appendChild(input); form.appendChild(send);
  var note = el("p", "vrc-note"); note.appendChild(document.createTextNode("Automated assistant. For advice specific to your hospital, talk to our team. "));
  var pl = el("a", "", "Privacy"); pl.href = L("privacy-policy.html"); note.appendChild(pl);
  panel.appendChild(head); panel.appendChild(log); panel.appendChild(chips); panel.appendChild(form); panel.appendChild(note);

  document.body.appendChild(fab); document.body.appendChild(tip); document.body.appendChild(panel);
  if (!document.querySelector(".phone-float")) fab.classList.add("vrc-solo");

  // ---------- chat helpers ----------
  function say(text, links, who) {
    var m = el("div", "vrc-m " + (who === "me" ? "vrc-me" : "vrc-bot"));
    m.appendChild(document.createTextNode(text));
    if (links && links.length) {
      var box = el("div", "vrc-links");
      links.forEach(function (l) {
        var a = el("a", "", l[0]);
        a.href = l[2] ? l[2] : L(l[1]);
        if (l[2] && l[2].indexOf("http") === 0) { a.target = "_blank"; a.rel = "noopener"; }
        box.appendChild(a);
      });
      m.appendChild(box);
    }
    log.appendChild(m); log.scrollTop = log.scrollHeight;
    return m;
  }
  function setChips(list) {
    chips.textContent = "";
    list.forEach(function (c) {
      var b = el("button", "vrc-chip", c); b.type = "button";
      b.addEventListener("click", function () { ask(c, true); });
      chips.appendChild(b);
    });
  }

  function norm(s) { return " " + String(s).toLowerCase().replace(/[^a-z0-9&+ ]+/g, " ").replace(/\s+/g, " ").trim() + " "; }
  function match(q) {
    var n = norm(q), best = null, bestScore = 0;
    KNOWLEDGE.forEach(function (t) {
      var score = 0;
      t.kw.forEach(function (k) {
        var kk = k.trim().toLowerCase();
        // short keywords must be whole words ("hi" must not match "which"); longer ones match word starts
        var hit = kk.length <= 4 ? n.indexOf(" " + kk + " ") > -1 : n.indexOf(" " + kk) > -1;
        if (hit) score += kk.length > 6 ? 3 : 2;
      });
      if (score > bestScore) { bestScore = score; best = t; }
    });
    return bestScore >= 2 ? best : null;
  }

  function ask(q, fromChip) {
    q = String(q).trim(); if (!q) return;
    say(q, null, "me");
    if (q === "Talk to our team") { return showLead(); }
    var topic = (fromChip && CHIP_MAP[q]) ? KNOWLEDGE.filter(function (t) { return t.id === CHIP_MAP[q]; })[0] : match(q);
    if (window.gtag) gtag("event", "chatbot_question", { topic: topic ? topic.id : "none" });
    setTimeout(function () {
      if (topic) { say(topic.text, topic.links); setChips(topic.chips ? topic.chips.concat(["Our services"]) : CHIPS); }
      else {
        say("I am not sure I understood that. I can help with our services, pricing, free resources, NABH accreditation and new-hospital planning, or a person from our team can reply to you.");
        setChips(CHIPS);
      }
    }, 250);
  }

  // ---------- lead form ----------
  function showLead() {
    var wrap = el("form", "vrc-lead"); wrap.noValidate = true;
    function field(label, name, type, ph, req) {
      var l = el("label", "", label); var i = el(type === "textarea" ? "textarea" : "input");
      if (type !== "textarea") i.type = type; i.name = name; i.placeholder = ph || ""; i.maxLength = type === "textarea" ? 600 : 120; if (req) i.required = true;
      l.appendChild(i); wrap.appendChild(l); return i;
    }
    var hint = el("p", "", "Leave your details and our team will get back to you.");
    hint.style.cssText = "margin:0;font-size:13.5px;color:#3b4658"; wrap.appendChild(hint);
    var fName = field("Your name", "name", "text", "Dr. / Mr. / Ms.", true);
    var fEmail = field("Email ID", "email", "email", "you@hospital.com", true);
    var fPhone = field("Phone (optional)", "phone", "tel", "+91 98XXXXXXXX", false);
    var fHosp = field("Hospital and city", "hospital", "text", "e.g. Sunrise Hospital, Pune", true);
    var fMsg = field("How can we help?", "message", "textarea", "Tell us briefly", true);
    var hpIn = el("input", "vrc-hp"); hpIn.name = "company"; hpIn.tabIndex = -1; hpIn.setAttribute("autocomplete", "off"); hpIn.setAttribute("aria-hidden", "true"); wrap.appendChild(hpIn);
    var err = el("p", "vrc-err"); err.setAttribute("role", "alert"); err.hidden = true; wrap.appendChild(err);
    var btn = el("button", "", "Send to our team"); btn.type = "submit"; wrap.appendChild(btn);
    log.appendChild(wrap); log.scrollTop = log.scrollHeight; setChips([]); form.hidden = true; fName.focus();

    wrap.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (hpIn.value) return;
      var c = function (v) { return String(v || "").trim().replace(/\s+/g, " "); };
      var d = { type: "chat", name: c(fName.value), email: c(fEmail.value).toLowerCase(), phone: c(fPhone.value), hospital: c(fHosp.value), message: c(fMsg.value), page: location.href };
      var bad = d.name.length < 2 ? "Please enter your name."
        : !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email) ? "Please enter a valid email ID."
        : (d.phone && !/^[+\d][\d ()-]{6,18}$/.test(d.phone)) ? "Please check the phone number."
        : d.hospital.length < 2 ? "Please enter your hospital and city."
        : d.message.length < 3 ? "Please tell us how we can help." : "";
      if (bad) { err.textContent = bad; err.hidden = false; return; }
      err.hidden = true; btn.disabled = true; btn.textContent = "Sending\u2026";
      fetch(LEAD_ENDPOINT, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(d) })
        .then(function (r) { return r.json(); })
        .then(function (res) {
          if (!res || !res.ok) throw new Error("failed");
          wrap.remove(); form.hidden = false;
          say("Thank you, " + d.name.split(" ")[0] + ". Our team will write to you at " + d.email + " soon. For something urgent you can also call or WhatsApp us.",
              [["Call " + PHONE, null, PHONE_LINK], ["WhatsApp us", null, WHATSAPP]]);
          setChips(CHIPS);
          if (window.gtag) gtag("event", "generate_lead", { method: "chatbot" });
          if (window.fbq) fbq("track", "Lead", { content_name: "chatbot" });
        })
        .catch(function () {
          btn.disabled = false; btn.textContent = "Send to our team";
          err.textContent = "Something went wrong. Please try again, or WhatsApp us on " + PHONE + "."; err.hidden = false;
        });
    });
  }

  // ---------- open / close ----------
  var started = false;
  function open() {
    panel.hidden = false; fab.hidden = true; tip.hidden = true;
    if (!started) {
      started = true;
      say("Hi, I am the VR Care assistant. I can answer questions about our hospital consulting services, pricing, free resources and accreditation.");
      setChips(CHIPS);
    }
    setTimeout(function () { input.focus(); }, 30);
  }
  function close() { panel.hidden = true; fab.hidden = false; fab.focus(); }
  fab.addEventListener("click", open);
  xb.addEventListener("click", close);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) close(); });
  form.addEventListener("submit", function (e) { e.preventDefault(); var v = input.value; input.value = ""; ask(v, false); });

  if (location.hash === "#chat") open();

  // gentle one-time nudge per session
  try {
    if (!sessionStorage.getItem("vrc_tip")) {
      setTimeout(function () { if (panel.hidden) { tip.hidden = false; sessionStorage.setItem("vrc_tip", "1"); setTimeout(function () { tip.hidden = true; }, 7000); } }, 6000);
    }
  } catch (e) {}
})();
