"""Builds the static /hospital-resources/ section into the website root.
Run:  python build.py          -> writes ../../hospital-resources/ (hub + 6 library pages) and ../files-manifest.csv
Uses the site's own navbar and footer (copied from a finished service page) so the section always matches the site.
"""
import json, os, re, shutil, html
from content import SITE, TAGS, CATEGORIES
from seo_content import HUB, CATS, AUTHOR, MODIFIED

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(SITE_ROOT, "hospital-resources")
e = html.escape

# ---- site chrome (navbar + footer), taken from an existing service page one level deep
_tpl = open(os.path.join(SITE_ROOT, "hospital-feasibility-study-dpr", "index.html"), encoding="utf8").read()
_NAV = _tpl[_tpl.index("<body>"):_tpl.index("</nav>") + 6]
_FOOT = _tpl[_tpl.index("<!-- Footer -->"):_tpl.index("</footer>") + 9]
_SCRIPT = '<script src="{pre}script.js"></script>'


def chrome(depth):
    """Navbar + footer for a page `depth` folders below the site root (hub = 1, library pages = 2)."""
    nav, foot = _NAV, _FOOT
    if depth == 2:
        fix = lambda s: re.sub(r'(href|src)="\.\./(?!\.\.)', r'\1="../../', s)
        nav, foot = fix(nav), fix(foot)
    pre = "../" * depth
    nav = nav.replace(f'<a href="{pre}hospital-resources/index.html">Resources</a>', f'<a href="{pre}hospital-resources/index.html" class="active">Resources</a>')
    return nav.replace("<body>", '<body class="rc-body-page">'), foot


def head(title, desc, path, depth, jsonld):
    pre = "../" * depth
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    org = {"@context": "https://schema.org", "@type": "Organization", "@id": f"{SITE['base']}/#organization", "name": "VR Care India", "url": SITE["base"] + "/",
           "logo": {"@type": "ImageObject", "url": SITE["logo"]}, "sameAs": ["https://www.linkedin.com/company/vrcare-india"]}
    ld += f'<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>\n'
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)} | VR Care</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{SITE['base']}/{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)} | VR Care">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE['base']}/{path}">
<meta property="og:image" content="{SITE['base']}/og-image.png">
<meta property="og:site_name" content="VR Care India">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)} | VR Care">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE['base']}/og-image.png">
{ld}<link rel="stylesheet" href="{pre}styles.css">
<link rel="stylesheet" href="{pre.replace('../', '', 1) if depth == 2 else ''}assets/resources.css">
<link rel="icon" type="image/svg+xml" href="{pre}logo.png">
</head>
"""


GATE = f"""
<!-- Download gate: asks for name, email, city and hospital before any file is released -->
<div class="rc-modal" id="rc-gate" hidden role="dialog" aria-modal="true" aria-labelledby="rc-gate-title">
  <div class="rc-modal-box">
    <button class="rc-modal-x" type="button" data-close aria-label="Close">&times;</button>
    <div data-step="form">
      <p class="rc-eyebrow">Free download</p>
      <h2 id="rc-gate-title">Get <span data-res-title>this resource</span></h2>
      <p class="rc-muted">Tell us who you are and the download unlocks straight away.</p>
      <form id="rc-gate-form" novalidate>
        <label>Full name<input name="name" autocomplete="name" required maxlength="80" placeholder="Dr. / Mr. / Ms."></label>
        <label>Email ID<input name="email" type="email" inputmode="email" autocomplete="email" required maxlength="120" placeholder="you@hospital.com"></label>
        <label>City<input name="city" autocomplete="address-level2" required maxlength="60" placeholder="e.g. Mumbai"></label>
        <label>Hospital name<input name="hospital" autocomplete="organization" required maxlength="120" placeholder="e.g. Sunrise Hospital"></label>
        <input name="company" class="rc-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <p class="rc-error" role="alert" hidden></p>
        <button class="rc-btn rc-btn-full" type="submit">Unlock download</button>
        <p class="rc-fine">By continuing you agree that VR Care may contact you about this resource. We don't share your details. See our <a href="{{PRIVACY}}">Privacy Policy</a>.</p>
      </form>
    </div>
    <div data-step="loading" hidden><div class="rc-spinner"></div><p class="rc-muted">Preparing your download&hellip;</p></div>
    <div data-step="done" hidden>
      <p class="rc-eyebrow">Ready</p>
      <h2>Your download is ready</h2>
      <p class="rc-muted" data-done-msg>Choose a format to download <span data-res-title></span>.</p>
      <div class="rc-dl-links" data-file-links></div>
      <p class="rc-fine">Need it in your hospital's name and numbering? <a href="{SITE['whatsapp']}" target="_blank" rel="noopener">Ask us to customise it</a>.</p>
      <button type="button" class="rc-link" data-forget>Not you? Use different details</button>
    </div>
  </div>
</div>
"""


REQUEST = """
<!-- Request-a-resource form (hub page only) -->
<div class="rc-modal" id="rc-request" hidden role="dialog" aria-modal="true" aria-labelledby="rc-request-title">
  <div class="rc-modal-box">
    <button class="rc-modal-x" type="button" data-rq-close aria-label="Close">&times;</button>
    <div data-rq-step="form">
      <p class="rc-eyebrow">Request a resource</p>
      <h2 id="rc-request-title">Tell us what you need</h2>
      <p class="rc-muted">We will review your request and add it to the library.</p>
      <form id="rc-request-form" novalidate>
        <label>Name of the document<input name="document" required maxlength="150" placeholder="e.g. Pre-anaesthesia fitness certificate"></label>
        <label>Department it is used for<input name="department" required maxlength="100" placeholder="e.g. OT / Nursing / Pharmacy"></label>
        <label>Your name<input name="name" autocomplete="name" required maxlength="80" placeholder="Dr. / Mr. / Ms."></label>
        <label>Email ID<input name="email" type="email" inputmode="email" autocomplete="email" required maxlength="120" placeholder="you@hospital.com"></label>
        <label>Name of the hospital<input name="hospital" autocomplete="organization" required maxlength="120" placeholder="e.g. Sunrise Hospital, Pune"></label>
        <input name="company" class="rc-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <p class="rc-error" role="alert" hidden></p>
        <button class="rc-btn rc-btn-full" type="submit">Send request</button>
        <p class="rc-fine">We use these details only to respond to your request. See our <a href="{PRIVACY}">Privacy Policy</a>.</p>
      </form>
    </div>
    <div data-rq-step="loading" hidden><div class="rc-spinner"></div><p class="rc-muted">Sending&hellip;</p></div>
    <div data-rq-step="done" hidden>
      <p class="rc-eyebrow">Thank you</p>
      <h2>Request received</h2>
      <p class="rc-muted">We will look at it and write to you at the email you gave.</p>
      <button type="button" class="rc-btn rc-btn-full" data-rq-close>Close</button>
    </div>
  </div>
</div>
"""


def foot(depth):
    pre = "../" * depth
    _, f = chrome(depth)
    return f"""
{f}
{GATE.replace('{PRIVACY}', pre + 'privacy-policy.html')}
{REQUEST.replace('{PRIVACY}', pre + 'privacy-policy.html') if depth == 1 else ""}
<script src="{pre}script.js"></script>
<script src="{pre.replace('../', '', 1) if depth == 2 else ''}assets/resources.js" defer></script>
<script src="{pre}chatbot.js" defer></script>
</body>
</html>
"""


def cta():
    return f"""
<section class="rc-cta">
  <div class="rc-wrap rc-cta-in">
    <div>
      <h2>Want these customised for your hospital?</h2>
      <p>VR Care prepares hospital-branded forms, numbering, bilingual versions, SOPs and NABH documentation, and helps your team implement them.</p>
    </div>
    <div class="rc-cta-btns">
      <a class="rc-btn rc-btn-light" href="{SITE['whatsapp']}" target="_blank" rel="noopener">WhatsApp {SITE['phone']}</a>
      <a class="rc-btn rc-btn-ghost" href="mailto:{SITE['email']}?subject=Customised%20hospital%20resources">Email us</a>
    </div>
  </div>
</section>"""


def tag_html(key):
    label, tip = TAGS[key]
    return f'<span class="rc-tag rc-tag-{key}" title="{e(tip)}">{label}</span>'


def card(item, cat_title):
    rid, title, desc, owner, when, fmts, tag = item
    fm = "".join(f'<span class="rc-fmt">{f}</span>' for f in fmts)
    return f"""<article class="rc-card" id="{rid}">
  <div class="rc-card-top">{tag_html(tag)}<span class="rc-fmts">{fm}</span></div>
  <h3>{e(title)}</h3>
  <p>{e(desc)}</p>
  {f"<dl><div><dt>Who</dt><dd>{e(owner)}</dd></div><div><dt>When</dt><dd>{e(when)}</dd></div></dl>" if owner else ""}
  <button type="button" class="rc-btn rc-btn-dl" data-resource="{rid}" data-title="{e(title)}" data-category="{e(cat_title)}">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 3v12m0 0l-5-5m5 5l5-5M4 19h16"/></svg>Download</button>
</article>"""


def legend():
    return '<div class="rc-legend"><span>Labels:</span>' + "".join(
        f'<span class="rc-leg">{tag_html(k)}<small>{e(TAGS[k][1])}</small></span>' for k in TAGS) + "</div>"


def breadcrumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE['base']}/{p}"} for i, (n, p) in enumerate(items)]}


def author_ld(pre_abs=True):
    return {"@type": "Person", "name": AUTHOR["name"], "jobTitle": AUTHOR["role"], "url": f"{SITE['base']}/{AUTHOR['path']}",
            "worksFor": {"@id": f"{SITE['base']}/#organization"}}


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_html(faq):
    items = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    return f'<section class="rc-faq"><h2>Frequently asked questions</h2>{items}</section>'


def byline(depth):
    pre = "../" * depth
    return (f'<p class="rc-byline">Reviewed by <a href="{pre}{AUTHOR["path"]}index.html">{AUTHOR["name"]}</a>, {AUTHOR["role"]}, VR Care '
            f'&middot; Updated <time datetime="{MODIFIED}">{SITE["last_reviewed"]}</time></p>')


def build_category(c):
    path = f"hospital-resources/{c['slug']}/"
    count = sum(len(g[1]) for g in c["groups"])
    sc = CATS[c["slug"]]
    flat = [it for g in c["groups"] for it in g[1]]
    ld = [breadcrumbs_ld([("Home", ""), ("Hospital Resources", "hospital-resources/"), (c["title"], path)]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["title"], "description": sc["meta"],
           "url": f"{SITE['base']}/{path}", "inLanguage": "en-IN", "dateModified": MODIFIED, "about": "Hospital documentation and compliance in India",
           "author": author_ld(), "publisher": {"@id": f"{SITE['base']}/#organization"},
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(flat), "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "name": it[1], "description": it[2]} for i, it in enumerate(flat)]}},
          faq_ld(sc["faq"])]
    about = '<section class="rc-about"><h2>About this library</h2>' + "".join(f"<p>{e(p)}</p>" for p in sc["about"]) + "</section>"
    toc = "".join(f'<a href="#g{i}">{e(g[0])}</a>' for i, g in enumerate(c["groups"]))
    groups = ""
    for i, (gname, items) in enumerate(c["groups"]):
        groups += f'<section class="rc-group" id="g{i}"><h2>{e(gname)}</h2><div class="rc-grid">' + "".join(card(it, c["title"]) for it in items) + "</div></section>"
    note = sc.get("notice") or c.get("notice")
    notice = f'<div class="rc-notice"><strong>Please note:</strong> {e(note)}</div>' if note else ""
    intro = sc.get("intro") or c["intro"]
    nav, _ = chrome(2)
    body = f"""{nav}
<main class="rc-page">
<section class="rc-hero rc-hero-sm">
  <div class="rc-wrap">
    <nav class="rc-crumbs" aria-label="Breadcrumb"><a href="../../index.html">Home</a> / <a href="../index.html">Hospital Resources</a> / <span>{e(c['title'])}</span></nav>
    <h1>{e(c['title'])}</h1>
    <p class="rc-lead">{e(intro)}</p>
    <p class="rc-meta">{count} resources &middot; Last reviewed {SITE['last_reviewed']}</p>
    {byline(2)}
  </div>
</section>
<div class="rc-body-bg"><div class="rc-wrap rc-body">
  {notice}
  <div class="rc-toolbar">
    <nav class="rc-toc" aria-label="Sections">{toc}</nav>
    <input type="search" class="rc-search" placeholder="Search this page…" aria-label="Search resources">
  </div>
  {legend()}
  {groups}
  <p class="rc-empty" hidden>No resources match your search.</p>
  {about}
  {faq_html(sc["faq"])}
</div></div>
{cta()}
</main>"""
    os.makedirs(os.path.join(OUT, c["slug"]), exist_ok=True)
    with open(os.path.join(OUT, c["slug"], "index.html"), "w", encoding="utf8", newline="\n") as f:
        f.write(head(sc["title"], sc["meta"], path, 2, ld) + body + foot(2))


def build_hub():
    path = "hospital-resources/"
    title, desc = HUB["title"], HUB["meta"]
    total = sum(sum(len(g[1]) for g in c["groups"]) for c in CATEGORIES)
    ld = [breadcrumbs_ld([("Home", ""), ("Hospital Resources", path)]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": "VR Care Hospital Resource Centre", "description": desc, "url": f"{SITE['base']}/{path}",
           "inLanguage": "en-IN", "dateModified": MODIFIED, "author": author_ld(), "publisher": {"@id": f"{SITE['base']}/#organization"},
           "hasPart": [{"@type": "CollectionPage", "name": c["title"], "url": f"{SITE['base']}/{path}{c['slug']}/"} for c in CATEGORIES]},
          faq_ld(HUB["faq"])]
    def cat_card(c):
        n = sum(len(g[1]) for g in c["groups"])
        if c.get("soon"):
            return f"""<div class="rc-cat rc-cat-soon">
  <span class="rc-cat-ic" aria-hidden="true">{c['icon']}</span>
  <h3>{e(c['title'])}</h3><p>{e(c['short'])}</p><span class="rc-cat-n">Coming soon</span></div>"""
        return f"""<a class="rc-cat" href="{c['slug']}/index.html">
  <span class="rc-cat-ic" aria-hidden="true">{c['icon']}</span>
  <h3>{e(c['title'])}</h3><p>{e(c['short'])}</p><span class="rc-cat-n">{n} resource{'s' if n != 1 else ''} &rarr;</span></a>"""
    lib = [c for c in CATEGORIES if c.get("set") == "library"]
    starter = [c for c in CATEGORIES if c.get("set") != "library"]
    n_lib = sum(sum(len(g[1]) for g in c["groups"]) for c in lib)
    cards = (f'<h2 class="rc-sec">Hospital forms library <span>{n_lib} forms in {len(lib)} categories</span></h2>'
             f'<div class="rc-cats">{"".join(cat_card(c) for c in lib)}</div>'
             f'<h2 class="rc-sec">Starter templates and checklists <span>Word, Excel and print-ready posters</span></h2>'
             f'<div class="rc-cats">{"".join(cat_card(c) for c in starter)}</div>')
    soon = ["SOP Library", "Audit Checklists", "KPI Templates", "HR Formats", "Equipment and Manpower Planning", "State-wise Licensing Guides"]
    soon_html = "".join(f"<li>{s}</li>" for s in soon)
    nav, _ = chrome(1)
    body = f"""{nav}
<main class="rc-page">
<section class="rc-hero">
  <div class="rc-wrap">
    <p class="rc-eyebrow">VR Care Hospital Resource Centre</p>
    <h1>Forms, consents and compliance tools for Indian hospitals</h1>
    <p class="rc-lead">Practical templates and checklists from VR Care's hospital operations, audit and NABH team. Free to download. Built for hospital owners, administrators, quality teams and project consultants.</p>
    {byline(1)}
    <div class="rc-stats"><div><strong>{total}</strong><span>resources</span></div><div><strong>{sum(1 for c in CATEGORIES if not c.get("soon"))}</strong><span>libraries</span></div><div><strong>PDF &middot; Word &middot; Excel &middot; PNG</strong><span>formats</span></div></div>
  </div>
</section>
<div class="rc-body-bg"><div class="rc-wrap rc-body">
  {cards}
  <section class="rc-how">
    <h2>How downloads work</h2>
    <ol><li><strong>Pick a resource</strong> from any library above.</li><li><strong>Enter your name, email ID, city and hospital name</strong> once. We remember you on this device.</li><li><strong>Download</strong> the PDF, Word, Excel or print-ready image.</li></ol>
  </section>
  {faq_html(HUB["faq"])}
  <section class="rc-soon"><h2>Coming next</h2><ul>{soon_html}</ul></section>
  <section class="rc-ask">
    <div><h2>Need a specific resource?</h2><p>If you want any specific form, register, checklist or SOP that is not listed here, let us know and we will add it.</p></div>
    <button type="button" class="rc-btn" data-open-request>Request a resource</button>
  </section>
  {legend()}
</div></div>
{cta()}
</main>"""
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf8", newline="\n") as f:
        f.write(head(title, desc, path, 1, ld) + body + foot(1))


def build_manifest():
    """files-manifest.csv: optional. Paste into the 'Files' tab only if you prefer manual links over the Drive folder."""
    rows = ["id,title,category,url"]
    for c in CATEGORIES:
        for _, items in c["groups"]:
            for it in items:
                rows.append(f'{it[0]},"{it[1]}","{c["title"]}",')
    with open(os.path.join(HERE, "..", "files-manifest.csv"), "w", encoding="utf8", newline="\n") as f:
        f.write("\n".join(rows) + "\n")
    return len(rows) - 1


if __name__ == "__main__":
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"))
    build_hub()
    for c in CATEGORIES:
        if not c.get("soon"):
            build_category(c)
    print("built", sum(1 for c in CATEGORIES if not c.get("soon")) + 1, "pages,", build_manifest(), "resources ->", OUT)
