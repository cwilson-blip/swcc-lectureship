"""Shared layout/chrome for the SwCC Lectureship static site generator.
Run tools/generate.py to (re)write every .html file at the project root.
"""

SITE_NAME = "SwCC Lectureship"
MAIN_SITE_URL = "https://www.swcc.edu/"
REGISTER_URL = "https://lp.constantcontactpages.com/ev/reg/gv62awa"
VENDOR_REGISTER_URL = "https://lp.constantcontactpages.com/ev/reg/8ecb26dd-2cbc-48ec-a020-d6ff07c39996"
TICKET_TAILOR_URL = "https://www.tickettailor.com/events/southwesternchristiancollege/1233313"
PAYPAL_URL = "https://www.paypal.com/donate?business=swccbusiness"
CASHAPP_HANDLE = "$swccbusiness"

NAV = [
    ("Schedule", "schedule.html", []),
    ("Speakers", "speakers.html", []),
    ("Events", "events.html", [
        ("All Events", "events.html"),
        ("Founders Day", "events/founders-day.html"),
        ("Lectureship Musical", "events/musical.html"),
        ("Alumni Weekend", "events/alumni-weekend.html"),
        ("Family Festival", "events/family-festival.html"),
        ("Homecoming Basketball", "events/basketball-homecoming.html"),
        ("Midnight Madness", "events/midnight-madness.html"),
        ("Presidential Awards", "events/presidential-awards.html"),
        ("A Journey of Faith", "events/journey-of-faith.html"),
        ("Sunday Worship Services", "events/sunday-worship.html"),
        ("Praise & Worship Workshop", "events/praise-worship-workshop.html"),
        ("How to Study the Bible", "events/how-to-study-the-bible.html"),
        ("Marriage & Family Workshop", "events/marriage-family-workshop.html"),
        ("Church & Finance Workshop", "events/church-finance-workshop.html"),
        ("Church & Social Engagement", "events/church-social-engagement.html"),
    ]),
    ("Ladies & BAWS", "ladies.html", [
        ("Ladies Program", "ladies.html"),
        ("BAWS Weekend", "baws.html"),
    ]),
    ("Vendors", "vendors.html", []),
    ("Ads", "ads.html", []),
    ("Hotel", "hotel.html", []),
    ("Shop", "shop.html", []),
]

UTILITY = [
    ("Purchase Reserved Seats", TICKET_TAILOR_URL),
    ("Donate", "#support"),
    ("Southwestern Christian College", MAIN_SITE_URL),
]


def _dropdown(items):
    lis = "\n".join(
        f'<li><a href="{href}">{label}</a></li>' for label, href in items
    )
    return f'<ul class="dropdown">{lis}</ul>'


def render_nav(depth=0):
    prefix = "../" * depth
    parts = []
    for label, href, children in NAV:
        link = href if href.startswith("http") else prefix + href
        if children:
            dd_items = [(l, h if h.startswith("http") else prefix + h) for l, h in children]
            parts.append(f'''<li>
              <button aria-haspopup="true" aria-expanded="false">{label} <span class="caret">&#9662;</span></button>
              {_dropdown(dd_items)}
            </li>''')
        else:
            parts.append(f'<li><a href="{link}">{label}</a></li>')
    return "\n".join(parts)


def render_header(active=None, depth=0):
    prefix = "../" * depth
    utility_links = "\n".join(
        f'<a href="{href}" target="_blank" rel="noopener">{label}</a>' if href.startswith("http")
        else f'<a href="{href}">{label}</a>'
        for label, href in UTILITY
    )
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="site-header-backdrop"></div>
  <div class="utility-bar">
    <div class="container">
      <div class="utility-links">
        {utility_links}
      </div>
      <div class="utility-contact">
        <a href="tel:9725243341">972-524-3341</a>
        <a href="mailto:info@swcc.edu">info@swcc.edu</a>
        <span>200 Bowser Circle, Terrell, TX</span>
      </div>
    </div>
  </div>
  <div class="container nav-row">
    <a class="brand" href="{prefix}index.html">
      <img class="brand-mark" src="{prefix}assets/images/logo-shield-light.png" alt="Southwestern Christian College">
      <span class="brand-word">SwCC Lectureship<span>Southwestern Christian College</span></span>
    </a>
    <nav class="main-nav" aria-label="Primary">
      <ul>
        {render_nav(depth)}
      </ul>
    </nav>
    <div class="nav-cta">
      <a class="btn btn-brass btn-sm" href="{REGISTER_URL}" target="_blank" rel="noopener">Register</a>
      <button class="nav-toggle" aria-label="Toggle menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>
'''


def render_footer(depth=0):
    prefix = "../" * depth
    return f'''<footer class="site-footer">
  <div class="container footer-top">
    <div class="footer-brand">
      <a href="{prefix}index.html" class="footer-logo-word">SwCC Lectureship<span>Southwestern Christian College</span></a>
      <p>200 Bowser Circle, Terrell, Texas 75160. An annual gathering of preachers, scholars, and the Church of Christ family for a week of study in the Word.</p>
      <div class="footer-social">
        <a href="https://www.facebook.com/southwesternchristiancollegeterrell" target="_blank" rel="noopener" aria-label="Facebook">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17 3h-3a5 5 0 0 0-5 5v3H6v4h3v9h4v-9h3.2l.8-4H13V8a1 1 0 0 1 1-1h3z"/></svg>
        </a>
        <a href="https://www.instagram.com/officialswcc" target="_blank" rel="noopener" aria-label="Instagram">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1"/></svg>
        </a>
      </div>
    </div>
    <div class="footer-col">
      <h5>The Event</h5>
      <ul>
        <li><a href="{prefix}schedule.html">Full Schedule</a></li>
        <li><a href="{prefix}speakers.html">Speakers</a></li>
        <li><a href="{prefix}events.html">All Events</a></li>
        <li><a href="{prefix}hotel.html">Area Hotels</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h5>Get Involved</h5>
      <ul>
        <li><a href="{REGISTER_URL}" target="_blank" rel="noopener">Register to Attend</a></li>
        <li><a href="{TICKET_TAILOR_URL}" target="_blank" rel="noopener">Purchase Reserved Seats</a></li>
        <li><a href="{prefix}vendors.html">Become a Vendor</a></li>
        <li><a href="{prefix}ads.html">Purchase an Ad</a></li>
        <li><a href="{prefix}shop.html">Souvenir Book</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h5>Ladies &amp; BAWS</h5>
      <ul>
        <li><a href="{prefix}ladies.html">Ladies Program</a></li>
        <li><a href="{prefix}baws.html">BAWS Weekend</a></li>
        <li><a href="{MAIN_SITE_URL}" target="_blank" rel="noopener">Southwestern Christian College</a></li>
      </ul>
    </div>
  </div>
  <div class="container footer-bottom">
    <span>&copy; 2026 Southwestern Christian College Lectureship.</span>
    <div class="footer-bottom-links">
      <a href="mailto:info@swcc.edu">info@swcc.edu</a>
      <a href="tel:9725243341">972-524-3341</a>
    </div>
  </div>
</footer>
'''


def photo_hero(eyebrow, title, lede, image, alt, depth=0):
    prefix = "../" * depth
    return f'''<section class="page-hero">
  <div class="hero-media">
    <img src="{prefix}{image}" alt="{alt}">
    <div class="hero-scrim"></div>
  </div>
  <div class="container page-hero-inner">
    <p class="eyebrow eyebrow-invert">{eyebrow}</p>
    <h1>{title}</h1>
    <p class="lede hero-lede">{lede}</p>
  </div>
</section>
'''


def plain_hero(eyebrow, title, lede="", wine=False):
    lede_html = f'<p class="lede">{lede}</p>' if lede else ""
    eb_class = "eyebrow-wine" if wine else "eyebrow-invert"
    return f'''<section class="page-hero-plain">
  <div class="container">
    <p class="eyebrow {eb_class}">{eyebrow}</p>
    <h1>{title}</h1>
    {lede_html}
  </div>
</section>
'''


def donate_block(depth=0):
    return f'''<div class="donate-block" id="support">
  <div>
    <p class="eyebrow eyebrow-invert">Support SwCC</p>
    <h3>Help sustain the Lectureship and the college</h3>
    <p style="color:rgba(248,244,234,0.75); margin-top:8px;">Every gift benefits our church-supported school, Southwestern Christian College.</p>
  </div>
  <div class="donate-methods">
    <a class="donate-chip" href="{PAYPAL_URL}" target="_blank" rel="noopener">Donate via <strong>PayPal</strong></a>
    <span class="donate-chip">CashApp <strong>{CASHAPP_HANDLE}</strong></span>
  </div>
</div>
'''


def download_chip(label, href):
    return f'''<a class="download-chip" href="{href}" target="_blank" rel="noopener">
  <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M5 21h14"/></svg>
  {label}
</a>'''


def render_page(title, description, body, active=None, depth=0, extra_head=""):
    prefix = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | {SITE_NAME}</title>
<meta name="description" content="{description}">
<link rel="icon" type="image/png" href="{prefix}assets/images/logo-shield.png">
<link rel="stylesheet" href="{prefix}css/style.css">
{extra_head}</head>
<body>
{render_header(active, depth)}
<main id="main">
{body}
</main>
{render_footer(depth)}
<script src="{prefix}js/main.js"></script>
</body>
</html>
'''
