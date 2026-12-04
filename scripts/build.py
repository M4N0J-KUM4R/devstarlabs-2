"""Generate the static pages and sitemap. No third-party dependencies."""
from html import escape as h
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "site-config.json").read_text(encoding="utf-8"))
BASE = CONFIG["site_url"].rstrip("/")
EMAIL = CONFIG.get("contact_email", "").strip()
BOOKING = CONFIG.get("booking_url", "").strip()
assert urlsplit(BASE).scheme == "https" and urlsplit(BASE).netloc
assert not EMAIL or re.fullmatch(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", EMAIL)
assert not BOOKING or (urlsplit(BOOKING).scheme == "https" and urlsplit(BOOKING).netloc)

NAV = [("index.html", "Home"), ("cloud-devops.html", "Cloud & DevOps"),
       ("ai-automation.html", "AI infrastructure"), ("training.html", "Training"),
       ("contact.html", "Contact")]
PAGES = {}
CLOUD = "contact.html?topic=cloud"
AI = "contact.html?topic=ai"
TRAINING = "contact.html?topic=training"
SECURITY = "contact.html?topic=security"
PILOT = "contact.html?topic=pilot"


def button(label, url, secondary=False):
    klass = "btn secondary" if secondary else "btn"
    return f'<a class="{klass}" href="{h(url)}">{h(label)}</a>'


def hero(label, title, description, actions="", home=False, extra=""):
    modifier = " home" if home else ""
    wrapper = "wrap hero-layout" if extra else "wrap"
    ctas = f'<div class="actions">{actions}</div>' if actions else ""
    return f'''<div class="hero{modifier}"><div class="{wrapper}">
<div><p class="eyebrow">{h(label)}</p><h1>{h(title)}</h1>
<p class="lede">{h(description)}</p>{ctas}</div>{extra}
</div></div>'''


def section(title, content, description="", band=False, prose=False, id=""):
    attr = f' id="{id}"' if id else ""
    klass = ' class="band"' if band else ""
    wrap = "wrap prose" if prose else "wrap"
    intro = f'<p>{h(description)}</p>' if description else ""
    return f'''<section{klass}{attr}><div class="{wrap}">
<div class="section-top"><h2>{h(title)}</h2>{intro}</div>
{content}</div></section>'''


def cards(items):
    blocks = []
    for title, description, link in items:
        action = f'<a href="{h(link[1])}">{h(link[0])}</a>' if link else ""
        blocks.append(f'<article class="card"><h3>{h(title)}</h3><p>{h(description)}</p>{action}</article>')
    return '<div class="grid">' + "\n".join(blocks) + '</div>'


def listing(items):
    return '<ul>' + "".join(f"<li>{h(item)}</li>" for item in items) + '</ul>'


def page(path, title, description, body, canonical=None):
    PAGES[path] = (title, description, body, canonical)


first_steps = '''<ol class="steps">
<li><strong>Pick one problem.</strong><p>Tell us what is slowing you down and what a useful outcome would look like.</p></li>
<li><strong>Agree on scope.</strong><p>We put the deliverables, timeline, access needs and price in writing before work starts.</p></li>
<li><strong>Review the result.</strong><p>Use the findings to decide what to fix next and whether ongoing support makes sense.</p></li>
</ol>'''
diagram = '''<figure class="diagram"><figcaption>A typical cloud engagement</figcaption>
<div class="stage"><span>01</span><strong>Review</strong><small>Risk, cloud spend and delivery bottlenecks</small></div>
<div class="stage"><span>02</span><strong>Improve</strong><small>Changes to infrastructure, pipelines or monitoring</small></div>
<div class="stage"><span>03</span><strong>Hand over</strong><small>Documentation, checks and next steps</small></div>
</figure>'''

page("index.html", "DevStarLabs | Cloud, DevOps and Hands-on Training",
     "DevStarLabs helps teams with AWS, DevOps and AI infrastructure, and runs hands-on corporate and campus training from Chennai.",
     hero("Chennai · Remote delivery", "Cloud and DevOps that your team can run.",
          "DevStarLabs helps startups and growing teams improve deployments, cloud costs and reliability. We also run hands-on training for companies and colleges.",
          button("Explore services", "#services") + button("Discuss a project", "contact.html", True), True, diagram)
     + section("Choose where you need help", cards([
         ("Cloud & DevOps", "Set up AWS infrastructure, automate releases and bring monitoring, backup and cost controls into one workflow.", ("Explore cloud services", "cloud-devops.html")),
         ("AI startup infrastructure", "Set up deployment, visibility and cost tracking for an AI workload before adding more complexity.", ("Explore AI infrastructure", "ai-automation.html")),
         ("Corporate & campus training", "Use guided labs and assessments to teach Linux, AWS, Docker, Kubernetes, Terraform and CI/CD.", ("Explore training", "training.html")),
     ]), id="services")
     + section("Start with one well-defined problem", first_steps
               + '<div class="actions">' + button("See the paid pilot", "pilot.html") + '</div>', band=True)
     + section("Security is part of the work", '<p>We can review AWS access, CI/CD permissions and recovery readiness as part of a focused engineering engagement.</p><div class="actions">'
               + button("See security scope", "security.html", True) + '</div>', prose=True))

page("cloud-devops.html", "AWS Cloud & DevOps Services | DevStarLabs",
     "AWS infrastructure, Terraform, CI/CD, Kubernetes, monitoring and cost reviews for startups and growing teams.",
     hero("Cloud engineering", "Make releases routine. Make AWS easier to run.",
          "Get help with one change or set up ongoing support. We start with the bottleneck your team is dealing with now.",
          button("Discuss a cloud project", CLOUD) + button("See the paid pilot", "pilot.html", True))
     + section("What we can work on", cards([
         ("Infrastructure", "AWS environments and Terraform, with versioned configuration and clear ownership.", None),
         ("Delivery", "CI/CD for applications and infrastructure, container deployment and documented rollback steps.", None),
         ("Operations", "Monitoring, backup review, recovery runbooks and a prioritized look at the AWS bill.", None),
     ]))
     + section("How we scope the work", listing([
         "For a new project: agree on the environment, handoff and release checks.",
         "For an existing system: start with an assessment before changing production.",
         "For ongoing work: define support hours, responsibilities and reporting before committing.",
     ]), band=True, prose=True))

page("ai-automation.html", "AI Startup Infrastructure & AWS FinOps | DevStarLabs",
     "Cloud and DevOps support for AI products: deployment, workload monitoring and AWS cost per workflow.",
     hero("AI startup support", "Ship AI workloads you can monitor and afford.",
          "DevOps support for AI teams that need a dependable release process or a clearer view of what each workload costs.",
          button("Discuss an AI workload", AI))
     + section("Where we can help", cards([
         ("Deploy one workload", "Set up a repeatable path to run an inference service, API or agent workflow across environments.", None),
         ("Measure costs", "Pair attributable cloud spend with completed workflows for the same period. Review credits and retry costs separately where the data allows.", None),
         ("Operate it", "Set up logs, health checks and alerts for practical signals such as errors, latency and unexpected AWS spend.", None),
     ]))
     + section("A useful starting point", '<p>Bring one workflow, a rough usage range and the problem you want to solve. We can start with aggregate figures; do not send prompts, customer data or credentials in your initial enquiry.</p>', band=True, prose=True))

page("training.html", "Corporate and Campus DevOps Training | DevStarLabs",
     "Hands-on corporate workshops and campus training with guided labs for Linux, AWS, Docker, Kubernetes, Terraform and CI/CD.",
     hero("Instructor-led training", "Build skills by doing the work.",
          "Practical programs for engineering teams and colleges, with guided labs, troubleshooting exercises and a capstone matched to the learners.",
          button("Request a training outline", TRAINING))
     + section("Choose the format", cards([
         ("Corporate workshops", "Practice skills your team can use at work, such as infrastructure as code, container deployment or secure CI/CD.", None),
         ("Campus programs", "Start from Linux, networking and Git; move into containers, cloud basics and a team deployment project.", None),
         ("Assessments and capstones", "Use hands-on tasks with clear completion criteria to see what learners can deploy, debug and explain.", None),
     ]))
     + section("What to include in a training enquiry", listing([
         "Audience size, experience and the skills learners should leave with.",
         "Preferred dates, format and approximate contact hours.",
         "Available lab environment, device constraints and assessment needs.",
     ]), band=True, prose=True))

page("security.html", "Cloud & CI/CD Hardening | DevStarLabs",
     "Review AWS access, CI/CD security and recovery readiness as part of a scoped DevOps engagement.",
     hero("Cloud security", "Find gaps in access, delivery and recovery.",
          "A focused engineering review for AWS and CI/CD. Support scope and response hours are agreed up front.",
          button("Discuss a security review", SECURITY))
     + section("What a review can cover", cards([
         ("Access", "Review IAM roles, permissions, MFA and long-lived credentials.", None),
         ("Pipelines", "Review build permissions, dependency checks, deployment controls and secrets handling.", None),
         ("Recovery", "Review backup settings, restore procedures and the evidence needed to trust them.", None),
     ]))
     + section("Clear scope", '<p>We focus on defensive hardening and practical fixes. This is not a compliance certification, penetration test or 24/7 security operations service.</p>', band=True, prose=True))

page("pilot.html", "Fixed-scope AWS Cloud Health Check | DevStarLabs",
     "Start with a paid, fixed-scope review of one AWS environment or a deployment bottleneck.",
     hero("First engagement", "Start with an AWS Cloud Health Check.",
          "A paid, fixed-scope review of one environment or deployment workflow. Agree on deliverables and a quote before work starts.",
          button("Discuss a pilot", PILOT))
     + section("What you get", cards([
         ("A baseline", "A concise picture of the agreed areas: spending, access, releases, monitoring or recovery.", None),
         ("Prioritized findings", "A short list of issues and opportunities with an explanation of what to fix first.", None),
         ("A handoff", "A walkthrough and next steps. Implementation or ongoing maintenance can be scoped separately.", None),
     ]))
     + section("What we need to start", '<p>Tell us the issue, the AWS environment or workflow involved, and what outcome matters most. We agree on what data or read-only access is needed. Do not share secrets in your enquiry.</p>', band=True, prose=True))

page("about.html", "About DevStarLabs | Cloud Engineering and Training",
     "DevStarLabs is a Chennai-based cloud engineering and training practice serving startups, engineering teams and colleges.",
     hero("About DevStarLabs", "Hands-on engineering. Practical training.",
          "DevStarLabs works at the intersection of cloud engineering and technical training. The goal is to leave teams with systems they can operate and skills they can use.",
          button("Discuss your project", "contact.html"))
     + section("How we work", listing([
         "Scope the work around a problem you can describe and an outcome you can verify.",
         "Keep infrastructure and accounts under your control.",
         "Document the changes and decisions so your team can maintain the work.",
     ]), prose=True))

options = [("", "Choose a service"), ("cloud", "Cloud & DevOps"), ("ai", "AI infrastructure"),
           ("training", "Corporate or campus training"), ("security", "Cloud and CI/CD hardening"),
           ("pilot", "AWS Cloud Health Check"), ("other", "Other")]
select_options = "".join(f'<option value="{value}">{h(label)}</option>' for value, label in options)
contacts = ""
if EMAIL:
    contacts += f'<p>Email <a class="contact-link" href="mailto:{h(EMAIL)}">{h(EMAIL)}</a>.</p>'
if BOOKING:
    contacts += '<div class="actions">' + button("Open booking calendar", BOOKING) + '</div>'
if not contacts:
    contacts = '<p>Online booking and email delivery are not enabled on this page. You can prepare a brief and copy it for your records.</p>'
email_action = '<a class="btn secondary" id="email-brief">Open email draft</a>' if EMAIL else ""
contact = f'''<div class="form-layout">
<form class="card" id="enquiry" data-email="{h(EMAIL)}">
<h3>Prepare a brief</h3><p id="form-hint" class="hint">Your details stay in this browser tab unless you copy the brief or choose to send it yourself. Do not include passwords, keys or private customer data.</p>
<fieldset id="enquiry-fields" disabled aria-describedby="form-hint">
<label class="field">Your name<input name="name" autocomplete="name" maxlength="100" required></label>
<label class="field">Work email<input name="email" type="email" autocomplete="email" maxlength="254" required></label>
<label class="field">Organization (optional)<input name="organization" autocomplete="organization" maxlength="160"></label>
<label class="field">What do you need?<select name="service" required>{select_options}</select></label>
<label class="field">What would a good outcome look like?<textarea name="details" maxlength="2000" required></textarea></label>
<div class="actions" id="form-actions"><button class="btn" type="submit">Prepare enquiry</button></div>
</fieldset>
<p id="contact-status" role="status"></p>
<div class="result" id="brief-output" hidden>
<label class="field">Your brief<textarea readonly id="brief"></textarea></label>
<div class="actions"><button class="btn" type="button" id="copy-brief">Copy brief</button>{email_action}</div>
</div>
<noscript><p class="hint">Enable JavaScript to prepare a brief in your browser.</p></noscript>
</form>
<aside class="card"><h3>Contact options</h3>{contacts}<p>For a project, include your current setup and goal. For training, include audience size, experience and preferred dates.</p></aside>
</div>'''
page("contact.html", "Contact DevStarLabs | Project & Training Enquiries",
     "Prepare an enquiry about cloud engineering, AI infrastructure or corporate and campus training.",
     hero("Chennai · Remote delivery", "Tell us what you want to improve.",
          "Describe the project, workload or training plan. A few useful details are enough to get started.")
     + section("Project and training enquiries", contact))

for old, name, message, target, label in [
    ("outsourced-it.html", "Outsourced IT", "See our current scope for AWS, deployments and ongoing cloud support.", "cloud-devops.html", "View Cloud & DevOps"),
    ("government-enterprise.html", "Enterprise enquiries", "For an enterprise cloud, DevOps or training enquiry, share your scope and procurement requirements.", "contact.html", "View contact options"),
    ("case-studies.html", "Case studies", "No client case studies are currently published here. See what a typical first cloud engagement includes.", "pilot.html", "View the Cloud Health Check"),
]:
    page(old, f"{name} | DevStarLabs", message,
         hero("DevStarLabs", name, message, button(label, target)), canonical=target)


def render(path, entry):
    title, description, body, legacy = entry
    canonical_path = legacy or path
    canonical = BASE + ("/" if canonical_path == "index.html" else "/" + canonical_path)
    nav = "".join(
        f'<a href="{url}"' + (' aria-current="page"' if path == url else "") + f'>{h(label)}</a>'
        for url, label in NAV
    )
    indexing = '<meta name="robots" content="noindex,follow">\n' if legacy else ""
    script = '<script src="assets/contact.js" defer></script>' if path == "contact.html" else ""
    data = {"@context": "https://schema.org", "@type": "Organization", "name": "DevStarLabs",
            "url": BASE + "/", "logo": BASE + "/favicon.svg"}
    if EMAIL:
        data["email"] = EMAIL
    schema = '<script type="application/ld+json">' + json.dumps(data) + '</script>' if path == "index.html" else ""
    return f'''<!doctype html>
<html lang="en-IN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title>
<meta name="description" content="{h(description)}">
{indexing}<link rel="canonical" href="{h(canonical)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DevStarLabs">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(description)}">
<meta property="og:url" content="{h(canonical)}">
<meta property="og:image" content="{h(BASE)}/assets/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
{schema}{script}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap head"><a href="index.html" class="brand"><img src="favicon.svg" width="32" height="32" alt="">DevStarLabs</a>
<nav class="nav" aria-label="Main navigation">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap foot"><p>DevStarLabs · Chennai, Tamil Nadu</p>
<nav class="nav" aria-label="Footer"><a href="about.html">About</a><a href="pilot.html">Paid pilot</a><a href="contact.html">Contact</a></nav>
</div></footer>
</body></html>
'''


for path, entry in PAGES.items():
    (ROOT / path).write_text(render(path, entry), encoding="utf-8")

urls = [BASE + ("/" if path == "index.html" else "/" + path)
        for path, entry in PAGES.items() if not entry[3]]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{h(url)}</loc></url>\n" for url in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
