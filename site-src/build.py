#!/usr/bin/env python3
"""Builds the Estate Legacy website into ../public.

Edit the page content below, then run:  python3 site-src/build.py
Every page shares one header, footer and inquiry form.

The main contact email is not written into the source. Pages carry the
placeholder __CONTACT_EMAIL__, which the Dockerfile replaces with the
CONTACT_EMAIL variable set on the Railway service when the site is built.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public")
SITE = "https://estatelegacy.us"

PHONE = "910-625-1704"
PHONE_LINK = "+19106251704"
EMAIL = "__CONTACT_EMAIL__"

NAV = [
    ("/buy/", "Buy"),
    ("/sell/", "Sell"),
    ("/property-management/", "Property management"),
    ("/rentals/", "Rentals"),
    ("/invest/", "Land & investment"),
    ("/team/", "Team"),
    ("/contact/", "Contact"),
]

TOPICS = [
    ("buy", "Buying a home or land"),
    ("sell", "Selling my property"),
    ("manage", "Property management for my rental"),
    ("rent", "Finding a rental"),
    ("invest", "Investment or development property"),
    ("other", "Something else"),
]

LAKE_MAP = """
<svg class="area-map" viewBox="0 0 560 520" role="img" aria-labelledby="mapTitle mapDesc" xmlns="http://www.w3.org/2000/svg">
  <title id="mapTitle">Area Estate Legacy serves</title>
  <desc id="mapDesc">A simple drawing of Lake Waccamaw, with Whiteville, Leland, Wilmington and the Brunswick County coast marked. Not to scale.</desc>
  <g class="map-contours" fill="none">
    <ellipse cx="200" cy="200" rx="168" ry="118" transform="rotate(-32 200 200)"/>
    <ellipse cx="200" cy="200" rx="146" ry="100" transform="rotate(-32 200 200)"/>
    <ellipse cx="200" cy="200" rx="124" ry="83" transform="rotate(-32 200 200)"/>
  </g>
  <ellipse class="map-lake" cx="200" cy="200" rx="102" ry="66" transform="rotate(-32 200 200)"/>
  <ellipse class="map-lake-sheen" cx="182" cy="188" rx="58" ry="22" transform="rotate(-32 182 188)"/>
  <path class="map-coast" d="M330 520 C 370 470, 400 470, 430 430 S 500 380, 560 360 L560 520 Z"/>
  <path class="map-route" d="M120 92 C 160 120, 190 140, 236 128 S 360 150, 420 190 S 470 250, 488 262 M236 128 C 300 210, 340 300, 372 420 M420 190 C 432 260, 450 330, 470 392"/>
  <g class="map-places">
    <circle cx="120" cy="92" r="6"/><text x="104" y="74" text-anchor="end">Whiteville</text>
    <circle class="home" cx="236" cy="128" r="9"/><text class="home" x="252" y="114">Lake Waccamaw</text>
    <circle cx="420" cy="190" r="6"/><text x="432" y="182">Leland</text>
    <circle cx="488" cy="262" r="6"/><text x="476" y="290" text-anchor="end">Wilmington</text>
    <circle cx="372" cy="420" r="6"/><text x="356" y="446" text-anchor="end">Ocean Isle Beach</text>
    <circle cx="470" cy="392" r="6"/><text x="456" y="414" text-anchor="end">Southport</text>
  </g>
  <text class="map-region" x="60" y="300">Columbus County</text>
  <text class="map-region" x="236" y="330">Brunswick County</text>
  <text class="map-region" x="470" y="226" text-anchor="middle">New Hanover</text>
  <text class="map-note" x="12" y="508">Not to scale</text>
</svg>
"""


def esc(s):
    return html.escape(s, quote=True)


def mail(addr, cls="email-link"):
    return f'<a class="{cls}" href="mailto:{addr}">{addr}</a>'


def header(path):
    links = "".join(
        f'<a href="{href}"' + (' aria-current="page"' if href == path else "") + f">{label}</a>"
        for href, label in NAV
    )
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="brand" href="/" aria-label="Estate Legacy LLC home"><img src="/images/logo.png" width="220" height="169" alt="Estate Legacy LLC"></a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
  <nav id="site-nav" class="site-nav" aria-label="Main">{links}</nav>
  <a class="header-call" href="tel:{PHONE_LINK}">Call {PHONE}</a>
</header>"""


def footer():
    links = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)
    return f"""<footer class="site-footer">
  <div class="footer-inner">
    <div>
      <p class="footer-name">Estate Legacy LLC</p>
      <p>Boutique real estate brokerage and property management<br>Lake Waccamaw, North Carolina</p>
      <p><a href="tel:{PHONE_LINK}">{PHONE}</a><span class="email-only"><br>{mail(EMAIL)}</span></p>
    </div>
    <ul class="footer-links">{links}</ul>
    <div class="footer-legal">
      <p>Serving Columbus, Brunswick and New Hanover counties in southeastern North Carolina, with brokers licensed in North and South Carolina.</p>
      <p class="eho"><svg viewBox="0 0 24 24" aria-hidden="true" width="22" height="22"><path d="M12 2 1 9h3v12h16V9h3L12 2Zm5 17H7v-8.5l5-3.2 5 3.2V19Zm-8-6h6v1.5H9V13Zm0 3h6v1.5H9V16Z" fill="currentColor"/></svg>Equal Housing Opportunity</p>
    </div>
  </div>
</footer>"""


def inquiry_form(default_topic="other", heading="Tell us what you need", extra=""):
    opts = "".join(
        f'<option value="{v}"' + (" selected" if v == default_topic else "") + f">{esc(l)}</option>" for v, l in TOPICS
    )
    return f"""<section class="inquiry" id="inquiry" aria-labelledby="inquiry-title">
  <div class="inquiry-intro">
    <h2 id="inquiry-title">{heading}</h2>
    <p>Genia or a member of the team will reply personally. Prefer to talk now? Call <a href="tel:{PHONE_LINK}">{PHONE}</a>.</p>
  </div>
  <form class="inquiry-form" novalidate data-email="{EMAIL}" data-phone="{PHONE}">
    <label>What can we help with?
      <select name="topic">{opts}</select>
    </label>
    {extra}
    <div class="row">
      <label>Your name <input name="name" autocomplete="name" required></label>
      <label>Phone <input name="phone" type="tel" autocomplete="tel" inputmode="tel"></label>
    </div>
    <label>Email <input name="email" type="email" autocomplete="email"></label>
    <label>Property address or area <input name="area" placeholder="For example: Lake Waccamaw, Leland, or a street address"></label>
    <label>Anything else we should know? <textarea name="message" rows="4" placeholder="Timing, budget, size, questions"></textarea></label>
    <p class="form-error" role="alert" hidden></p>
    <button class="btn" type="submit">Send my request</button>
    <p class="form-note">This opens your email app with your request filled in, ready to send.</p>
    <p class="form-done" role="status" hidden>Your email app should now be open with your request ready. Press send, and we'll get back to you. If nothing opened, call <a href="tel:{PHONE_LINK}">{PHONE}</a>.</p>
  </form>
</section>"""


SCHEMA = {
    "@context": "https://schema.org",
    "@type": "RealEstateAgent",
    "name": "Estate Legacy LLC",
    "url": SITE,
    "logo": SITE + "/images/logo.png",
    "telephone": "+1-910-625-1704",
    "slogan": "Your priorities. Our priorities.",
    "address": {"@type": "PostalAddress", "addressLocality": "Lake Waccamaw", "addressRegion": "NC", "addressCountry": "US"},
    "areaServed": ["Lake Waccamaw, NC", "Columbus County, NC", "Brunswick County, NC", "Wilmington, NC", "New Hanover County, NC"],
    "founder": {"@type": "Person", "name": "Eugenia Long"},
}


def page(path, title, description, body, schema=False):
    ld = f'<script type="application/ld+json">{json.dumps(SCHEMA)}</script>' if schema else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/images/logo.png">
<meta name="theme-color" content="#14305c">
<link rel="icon" href="/images/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Public+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css?v=3">
{ld}
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script src="/site.js?v=3" defer></script>
</body>
</html>
"""


def subpage_hero(title, lead, cta_label="Start the conversation"):
    return f"""<section class="page-hero">
  <div class="page-hero-inner">
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
    <p class="hero-actions"><a class="btn" href="#inquiry">{cta_label}</a> <a class="btn btn-quiet" href="tel:{PHONE_LINK}">Call {PHONE}</a></p>
  </div>
</section>"""


def steps(items, title):
    lis = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in items)
    return f'<section class="band"><div class="wrap"><h2>{title}</h2><ol class="steps">{lis}</ol></div></section>'


def points(items, title):
    lis = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in items)
    return f'<section class="band"><div class="wrap"><h2>{title}</h2><ul class="points">{lis}</ul></div></section>'


def bio(name):
    return open(os.path.join(ROOT, "content", f"bio-{name}.md")).read().split("\n", 2)[2].strip()


TEAM = [
    dict(name="Eugenia “Genia” Long", role="Owner and Broker-in-Charge",
         creds="Broker-in-Charge, North Carolina and South Carolina. More than 20 years in real estate.",
         photo="genia-long.jpg", phone=PHONE, email=EMAIL, bio=bio("genia")),
    dict(name="Sage McLelland", role="Broker and licensed loan officer",
         creds="Licensed in North Carolina and South Carolina.",
         photo="sage-mclelland.jpg", phone="910-770-2414", email="sage@estatelegacy.us", bio=bio("sage")),
    dict(name="Savanna Donoghue", role="Realtor®", creds="Licensed in North Carolina.",
         photo="savanna-donoghue.jpg", phone="910-625-4360", email="savanna@estatelegacy.us", bio=bio("savanna")),
    dict(name="AnnaAlease Gore", role="Business development", creds="Project engineer by background.",
         photo="annaalease-gore.jpg", phone=None, email=None, bio=bio("annaalease")),
]


def tel(p):
    return "+1" + p.replace("-", "")


def team_cards(full=True):
    out = []
    for m in TEAM:
        extra = ""
        if full:
            extra += f'<p class="person-creds">{esc(m["creds"])}</p>'
            extra += "".join(f"<p>{esc(p)}</p>" for p in m["bio"].split("\n\n"))
            if m["phone"]:
                cls = "email-only" if m["email"] == EMAIL else ""
                extra += (f'<p class="person-contact"><a href="tel:{tel(m["phone"])}">{m["phone"]}</a>'
                          f'<span class="{cls}"><br>{mail(m["email"])}</span></p>')
        out.append(f"""<article class="person">
  <img src="/images/team/{m['photo']}" alt="{esc(m['name'])}"{' loading="lazy"' if full else ''}>
  <div>
    <h3>{esc(m['name'])}</h3>
    <p class="person-role">{esc(m['role'])}</p>
    {extra}
  </div>
</article>""")
    return "".join(out)


PAGES = {}

PAGES["/"] = (
    "Estate Legacy LLC | Lake Waccamaw real estate and property management",
    "Boutique real estate brokerage and property management in Lake Waccamaw, Columbus County, Brunswick County and Wilmington, NC. One-on-one service from a local team.",
    f"""<section class="home-hero">
  <div class="home-hero-text">
    <p class="place">Lake Waccamaw, North Carolina</p>
    <h1>Your priorities. Our priorities.</h1>
    <p class="lead">Estate Legacy is a boutique real estate firm. You work one-on-one with an experienced local broker, never a call center, whether you're buying, selling, renting out a home or deciding what to do with land.</p>
    <div class="paths">
      <a class="path" href="/buy/"><span class="path-title">Buy a home or land</span><span class="path-sub">Tell us what you're looking for</span></a>
      <a class="path" href="/sell/"><span class="path-title">Sell your property</span><span class="path-sub">Ask what it's worth today</span></a>
      <a class="path path-feature" href="/property-management/"><span class="path-title">Own a rental?</span><span class="path-sub">See our property management plans</span></a>
    </div>
  </div>
  <div class="home-hero-map">{LAKE_MAP}</div>
</section>

<section class="band band-lake">
  <div class="wrap split">
    <div>
      <h2>Property management on your terms</h2>
      <p class="section-intro">Some owners want to hand over the keys and hear from us once a month. Others want help with just the leasing, or just the maintenance. You choose how involved you stay.</p>
      <p><a class="btn btn-light" href="/property-management/">Compare management plans</a></p>
    </div>
    <ul class="plan-glance">
      <li><h3>Full service</h3><p>We handle leasing, rent, maintenance, inspections and owner reporting from start to finish.</p></li>
      <li><h3>Choose what you need</h3><p>Pick only the services you want help with, and keep the rest yourself.</p></li>
    </ul>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2>How we help</h2>
    <ul class="services">
      <li><a href="/buy/"><h3>Buyers</h3><p>Lake homes, family homes near Wilmington, farmland and lots with room to grow.</p></a></li>
      <li><a href="/sell/"><h3>Sellers</h3><p>Pricing based on real nearby sales, a plan for presenting your home, and straight answers on every offer.</p></a></li>
      <li><a href="/rentals/"><h3>Renters</h3><p>Long-term homes and short stays near the lake and the coast.</p></a></li>
      <li><a href="/invest/"><h3>Investors and developers</h3><p>Rental property, land and development sites across Columbus and Brunswick counties.</p></a></li>
    </ul>
  </div>
</section>

<section class="band band-ivory">
  <div class="wrap">
    <h2>A small team, on purpose</h2>
    <p class="section-intro">Brokers licensed in North and South Carolina, a licensed loan officer and an engineer, led by Genia Long, Broker-in-Charge for more than 20 years.</p>
    <div class="team-strip">{team_cards(full=False)}</div>
    <p><a class="text-link" href="/team/">Meet the team</a></p>
  </div>
</section>

{inquiry_form()}
""",
)

PAGES["/buy/"] = (
    "Buy a home or land | Estate Legacy LLC",
    "Buy a lake home, family home, farmland or lot in Lake Waccamaw, Columbus County, Brunswick County or Wilmington with a local broker.",
    subpage_hero("Buy a home or land", "A lake house for summer weekends, a home closer to Wilmington, or acreage with room to grow. Tell us where you want to be and what the property needs to do for you, and we'll search for it with you.", "Start my home search")
    + steps([
        ("Tell us what matters", "Towns, budget, timing and must-haves. If financing is part of the plan, Sage, our licensed loan officer, can explain your options early."),
        ("See the right properties", "We narrow the search to homes and land that fit, including properties that are new to the market."),
        ("Make a confident offer", "We walk each property with your priorities in mind and talk through condition, flood zone, septic and well, access and ownership costs before you commit."),
        ("Close and settle in", "We keep inspections, appraisal and closing on schedule and tell you what's next at every step."),
    ], "How buying with us works")
    + inquiry_form("buy", "Start your home search", extra='<label>Price range <input name="budget" placeholder="For example: $250,000 to $350,000"></label>'),
)

PAGES["/sell/"] = (
    "Sell your property | Estate Legacy LLC",
    "Find out what your home, lake property or land is worth and plan your sale with an experienced Lake Waccamaw and southeastern NC broker.",
    subpage_hero("Sell your property", "If you're thinking about selling in Lake Waccamaw or southeastern North Carolina, start with your address. We'll look at real nearby sales, what makes your property different and the timing that suits you.", "Ask what my home is worth")
    + steps([
        ("A price grounded in real sales", "Lake access, acreage, updates and condition all change what buyers will pay. We compare your property with recent nearby sales, not a website estimate."),
        ("A plan for presenting it", "We talk through repairs worth making, photography, showings and how your property should be described."),
        ("Clear advice on every offer", "We compare price, terms, financing and timing so you can choose the offer that is best for you."),
        ("A steady path to closing", "We keep inspections, appraisal and paperwork moving and tell you plainly where things stand."),
    ], "How selling with us works")
    + inquiry_form("sell", "Ask what your property is worth"),
)

PM_SERVICES = [
    "Finding and screening tenants",
    "Leases and renewals",
    "Rent collection",
    "Maintenance and repairs",
    "Property inspections",
    "Monthly owner statements",
    "Short-term rental guest and turnover coordination",
]
pm_checks = "".join(
    f'<label class="check"><input type="checkbox" name="services" value="{esc(s)}"> {esc(s)}</label>' for s in PM_SERVICES
)

PAGES["/property-management/"] = (
    "Property management | Estate Legacy LLC",
    "Full-service or choose-what-you-need property management for long-term and short-term rentals in Lake Waccamaw, Columbus County, Brunswick County and Wilmington.",
    subpage_hero("Property management on your terms", "From a single lake house to a portfolio of rentals, we manage your property the way you want it managed. Hand it all to us, or choose only the help you need.", "Talk about my property")
    + f"""<section class="band">
  <div class="wrap">
    <h2>Two ways to work with us</h2>
    <div class="plans">
      <article class="plan">
        <h3>Full service</h3>
        <p>For owners who want a rental that runs without them. We take care of everything and keep you informed.</p>
        <ul class="ticks">{''.join(f'<li>{esc(s)}</li>' for s in PM_SERVICES[:6])}</ul>
      </article>
      <article class="plan plan-alt">
        <h3>Choose what you need</h3>
        <p>For owners who like to stay involved. Pick the services you want help with, keep the rest, and change your plan as your needs change.</p>
        <p>Tick the services you're interested in when you send your request below, and we'll suggest a plan.</p>
      </article>
    </div>
  </div>
</section>"""
    + points([
        ("Long-term rentals", "Leasing, rent collection, routine maintenance, inspections, and owner updates as often as you want them."),
        ("Short-term and vacation rentals", "Guest communication, turnovers between stays, maintenance, and blocking dates for your own use."),
        ("Current owners and tenants", "For routine questions, contact the office with your property address. For urgent maintenance, use the emergency contact in your lease."),
    ], "What we manage")
    + inquiry_form("manage", "Tell us about your property",
                   extra=f'<fieldset class="checks"><legend>Services you\'d like help with (optional)</legend>{pm_checks}</fieldset>'),
)

PAGES["/rentals/"] = (
    "Rentals near Lake Waccamaw | Estate Legacy LLC",
    "Ask about long-term rental homes and short-term stays near Lake Waccamaw, Brunswick County and Wilmington, NC.",
    subpage_hero("Find a rental that fits", "Looking for a few nights near the lake or a place to settle for the year? Tell us your dates and preferred area, and we'll let you know what's available.", "Ask about availability")
    + points([
        ("Short stays", "Tell us your arrival and departure dates, the size of your group and where you'd like to be."),
        ("Long-term homes", "Tell us your move-in date, monthly budget, how many bedrooms you need, and any pets or accessibility needs."),
    ], "What to include")
    + inquiry_form("rent", "Ask about rental availability", extra='<label>Dates or move-in date <input name="dates" placeholder="For example: June 12 to 19, or August 1"></label>'),
)

PAGES["/invest/"] = (
    "Land, investment and development property | Estate Legacy LLC",
    "Buy, hold or plan investment property, farmland and development land in Columbus County, Brunswick County and southeastern North Carolina.",
    subpage_hero("Land, investment and development", "Rental homes, farmland, lots and development sites across Columbus and Brunswick counties. We help you look at a property the way an owner should: what it costs to hold, what it can earn and what comes next.", "Discuss a property")
    + points([
        ("Buying an investment", "Tell us your location, budget and goals. We'll talk through purchase price, expected expenses, rent and management before you buy."),
        ("Keep, rent or sell", "Inherited a property or own one you no longer use? We'll compare keeping it, renting it and selling it, so you can choose with the numbers in front of you."),
        ("Land and development", "Acreage, timber, farmland and building sites. With an engineer on our team, we know which questions to ask about access, utilities and site work."),
    ], "Where we can help")
    + inquiry_form("invest", "Tell us about your plans"),
)

PAGES["/team/"] = (
    "Meet the team | Estate Legacy LLC",
    "Meet Genia Long, Broker-in-Charge in North and South Carolina, and the Estate Legacy team serving Lake Waccamaw and southeastern North Carolina.",
    """<section class="page-hero"><div class="page-hero-inner"><h1>Meet the team</h1>
<p class="lead">A local team serving buyers, sellers, investors and rental owners across Columbus, Brunswick and New Hanover counties. Every client works one-on-one with someone who knows this place.</p></div></section>
<section class="band"><div class="wrap team-full">""" + team_cards(full=True) + "</div></section>" + inquiry_form(),
)

PAGES["/contact/"] = (
    "Contact Estate Legacy LLC | Lake Waccamaw, NC",
    f"Call {PHONE} to talk with Estate Legacy about buying, selling, renting or property management in southeastern North Carolina.",
    f"""<section class="page-hero"><div class="page-hero-inner"><h1>Let's talk about your next move</h1>
<p class="lead">Call, email, or send the request below. You'll hear back from a person, not an automated system.</p>
<p class="contact-lines"><a href="tel:{PHONE_LINK}">{PHONE}</a><span class="email-only"><br>{mail(EMAIL)}</span><br>Lake Waccamaw, North Carolina</p></div></section>"""
    + inquiry_form("other", "Send a request"),
)

PAGES["/404.html"] = (
    "Page not found | Estate Legacy LLC",
    "This page could not be found.",
    f"""<section class="page-hero"><div class="page-hero-inner"><h1>We couldn't find that page</h1>
<p class="lead">The page may have moved. Start from the <a href="/">home page</a>, or call <a href="tel:{PHONE_LINK}">{PHONE}</a> and we'll help you directly.</p></div></section>""",
)


def main():
    for path, (title, desc, body) in PAGES.items():
        if path.endswith(".html"):
            target = os.path.join(OUT, path.lstrip("/"))
        elif path == "/":
            target = os.path.join(OUT, "index.html")
        else:
            target = os.path.join(OUT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w") as f:
            f.write(page(path, title, desc, body, schema=(path == "/")))
    urls = "".join(f"<url><loc>{SITE}{p}</loc></url>" for p in PAGES if not p.endswith(".html"))
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("Built", len(PAGES), "pages")


if __name__ == "__main__":
    main()
