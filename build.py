#!/usr/bin/env python3
"""Builds the Estate Legacy static site into public/. Run: python3 build.py"""
import os, textwrap

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
PHONE, PHONE_T, EMAIL = "910-625-1704", "+19106251704", "genia@estatelegacy.us"

COL = ('<svg viewBox="0 0 34 26" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true">'
       '<path d="M2 4h30M4 2h26M2 24h30M4 22h26"/><path d="M8 5v16M12 5v16M16 5v16M20 5v16M24 5v16"/></svg>')
ORN = f'<div class="ornament">{COL}</div>'

NAV = [("/buy/", "Buy"), ("/sell/", "Sell"), ("/rentals/", "Rentals"),
       ("/property-management/", "Property Management"), ("/team/", "Our Team")]


def nav(cur):
    links = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    return links


def page(path, title, desc, body, cur="", script=""):
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://estatelegacy.us/images/lake/pier-blue-sky.jpg">
<meta name="theme-color" content="#072c5c">
<link rel="icon" href="/images/logo.webp">
<link rel="preload" href="/fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/montserrat-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span class="tb-l">Lake Waccamaw · Columbus County · Brunswick County · Wilmington</span><span class="tb-r"><a href="tel:{PHONE_T}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></span></div></div>
<header class="site-head"><div class="wrap">
<a class="brand" href="/"><img src="/images/logo.webp" alt="" width="74" height="57"><div><span>Estate Legacy</span><small>Real Estate · Property Management</small></div></a>
<nav class="nav" aria-label="Main">{nav(cur)}<a class="btn" href="/contact/">Contact</a></nav>
<details class="menu"><summary>Menu</summary><nav aria-label="Mobile">{nav(cur)}<a href="/invest/">Investors</a><a href="/fee-files/">The Fee Files</a><a href="/contact/">Contact</a></nav></details>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
<div class="top">
<div><div class="fbrand"><img src="/images/logo.webp" alt=""><span>Estate Legacy</span></div><p class="motto">Your priorities. Our priorities.</p><p>A boutique real estate brokerage and property management firm based in Lake Waccamaw, North Carolina.</p></div>
<div><h4>Explore</h4><ul><li><a href="/buy/">Buy a home</a></li><li><a href="/sell/">Sell your home</a></li><li><a href="/rentals/">Find a rental</a></li><li><a href="/property-management/">Property management</a></li><li><a href="/invest/">Investors &amp; land</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="/team/">Our team</a></li><li><a href="/fee-files/">The Fee Files checklist</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><h4>Get in touch</h4><ul><li><a href="tel:{PHONE_T}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Lake Waccamaw, North Carolina</li></ul></div>
</div>
<div class="bottom"><span>© 2026 Estate Legacy LLC. Licensed real estate brokerage in North Carolina and South Carolina.</span><span>Equal Housing Opportunity</span></div>
</div></footer>
{script}
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(html)


def phero(img, pos, crumb, kicker, h1, lead, btns=""):
    return f"""<section class="phero"><img src="{img}" alt="" style="object-position:{pos}" fetchpriority="high">
<div class="wrap"><div class="crumbs"><a href="/">Home</a> &nbsp;/&nbsp; {crumb}</div><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p>{btns}</div></section>"""


FORM_JS = f"""<script>
document.querySelectorAll('form[data-mail]').forEach(function(f){{
  f.addEventListener('submit',function(e){{
    e.preventDefault();
    var lines=[];
    f.querySelectorAll('input,select,textarea').forEach(function(el){{
      if(!el.name||!el.value)return;
      var lab=f.querySelector('label[for="'+el.id+'"]');
      lines.push((lab?lab.textContent:el.name)+': '+el.value);
    }});
    var subj=f.getAttribute('data-mail');
    window.location.href='mailto:{EMAIL}?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(lines.join('\\n'));
  }});
}});
</script>"""


def form(subject, title, sub, fields, button="Send to Estate Legacy"):
    rows = []
    for fid, label, kind, full, extra in fields:
        cls = "field full" if full else "field"
        if kind == "select":
            opts = "".join(f"<option>{o}</option>" for o in extra)
            ctl = f'<select id="{fid}" name="{fid}">{opts}</select>'
        elif kind == "textarea":
            ctl = f'<textarea id="{fid}" name="{fid}" placeholder="{extra or ""}"></textarea>'
        else:
            req = " required" if fid in ("name",) else ""
            ctl = f'<input id="{fid}" name="{fid}" type="{kind}" placeholder="{extra or ""}"{req}>'
        rows.append(f'<div class="{cls}"><label for="{fid}">{label}</label>{ctl}</div>')
    return f"""<form class="form" data-mail="{subject}"><h3>{title}</h3><p class="sub">{sub}</p>
<div class="fgrid">{''.join(rows)}</div><button class="btn" type="submit">{button}</button>
<p class="fine">This opens a pre-filled email to {EMAIL}. Prefer to talk? Call <a href="tel:{PHONE_T}">{PHONE}</a>.</p></form>"""


BASIC = [("name", "Your name", "text", False, ""), ("phone", "Phone", "tel", False, ""),
         ("email", "Email", "email", True, "")]

REVIEWS = """<section class="sec reviews"><div class="wrap">
<div class="sec-head center"><p class="kicker">Client reviews</p><h2>In their own words</h2></div>
<div class="revs">
<figure class="rev"><div class="stars" aria-label="Five stars">★★★★★</div><blockquote>Working with Estate Legacy LLC to buy my home was an incredible experience from start to finish. Buying a house can feel overwhelming, but their deep local knowledge, constant communication, and sharp attention to detail made the entire process smooth and stress-free. They truly listened to what I was looking for, negotiated fiercely on my behalf, and guided me through every step right up to the closing table. I couldn't be happier with my new home and highly recommend Estate Legacy LLC to anyone looking to buy!</blockquote><figcaption>Kim <span>· Buyer</span></figcaption></figure>
<figure class="rev"><div class="stars" aria-label="Five stars">★★★★★</div><blockquote>Buying a home in today's market takes an experienced advocate, and Estate Legacy LLC delivered above and beyond. From our first conversation to closing day, they were proactive, transparent, and always one step ahead of any potential hurdles. Their market expertise saved me time and money, and I felt completely supported through every decision. Five stars all around!</blockquote><figcaption>Jennifer R. <span>· Buyer</span></figcaption></figure>
<figure class="rev"><div class="stars" aria-label="Five stars">★★★★★</div><blockquote>I cannot say enough great things about Estate Legacy LLC! They helped me find and buy my dream home and made the entire process effortless. Professional, responsive, and genuinely caring. If you are looking to buy a house, this is the team you want in your corner.</blockquote><figcaption>Beth B. <span>· Buyer</span></figcaption></figure>
</div></div></section>"""

TEAM = [
    ("genia-long", "Eugenia “Genia” Long", "Owner &amp; Broker-in-Charge"),
    ("sage-mclelland", "Sage McLelland", "Broker &amp; Loan Officer"),
    ("savanna-donoghue", "Savanna Donoghue", "Realtor®"),
    ("annaalease-gore", "AnnaAlease Gore", "Business Development"),
]
TEAM_GRID = '<div class="team">' + "".join(
    f'<a class="member" href="/team/#{s}"><div class="ph"><img src="/images/team/{s}.jpg" alt="{n}" loading="lazy"></div><h3>{n}</h3><p>{r}</p></a>'
    for s, n, r in TEAM) + "</div>"


def band(img, pos, h2, p, btns):
    return f"""<section class="band"><img src="{img}" alt="" loading="lazy" style="object-position:{pos}"><div class="wrap">{ORN}<h2>{h2}</h2><p>{p}</p><div class="btns">{btns}</div></div></section>"""


CTA_BAND = band("/images/lake/pier-sunshine.jpg", "50% 70%", "Let’s talk about <em>your</em> priorities.",
                "A real person answers, usually the same day. No call center, no hand-offs.",
                f'<a class="btn btn-gold" href="/contact/">Start the conversation</a><a class="btn btn-white" href="tel:{PHONE_T}">Call {PHONE}</a>')

# ---------------------------------------------------------------- HOME
home = f"""
<section class="hero"><img src="/images/lake/pier-blue-sky.jpg" alt="A wooden pier over Lake Waccamaw under a bright blue sky" fetchpriority="high">
<div class="wrap">
<p class="kicker">Estate Legacy · Lake Waccamaw, North Carolina</p>
<h1>Your priorities. <em>Our priorities.</em></h1>
<p class="lead">Boutique real estate and property management from the shores of Lake Waccamaw to Wilmington and the Brunswick County coast.</p>
<form class="search" action="/contact/" method="get" role="search"><label for="q">What are you looking for?</label><input id="q" name="looking-for" type="text" placeholder="Town, lake home, land, rental…"><button class="btn" type="submit">Start my search</button></form>
<div class="quick"><a href="/sell/">What’s my home worth?</a><a href="/property-management/">Manage my rental</a><a href="/rentals/">Find a rental</a></div>
</div><div class="place">Lake Waccamaw, North Carolina</div></section>

<section class="stats" aria-label="At a glance"><div class="wrap">
<div><b>$8.6 million</b><span>Closed in under a year</span></div>
<div><b>20+ years</b><span>Broker-in-Charge · NC &amp; SC</span></div>
<div><b>One-on-one</b><span>From first call to closing</span></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head split"><div><p class="kicker">How can we help?</p><h2>Wherever you’re <em>headed next</em></h2></div><p class="lead" style="margin:0;max-width:44ch">Buying, selling, renting or handing off the keys to a rental you own, you work with the same small team from start to finish.</p></div>
<div class="cards">
<a class="card" href="/buy/"><img src="/images/sold/closing-2.jpg" alt="" loading="lazy" style="object-position:50% 55%"><div><h3>Buy</h3><p>Lake homes, land and family homes, with a local guide from first showing to closing.</p><span>Start your search →</span></div></a>
<a class="card" href="/sell/"><img src="/images/sold/closing-1.jpg" alt="" loading="lazy" style="object-position:50% 40%"><div><h3>Sell</h3><p>Pricing, marketing and negotiation built around your timeline and your bottom line.</p><span>Get your home value →</span></div></a>
<a class="card" href="/property-management/"><img src="/images/lake/pier-sunshine.jpg" alt="" loading="lazy" style="object-position:50% 75%"><div><h3>Property Management</h3><p>Full-service or pick only what you need. Your rental, cared for like our own.</p><span>See management plans →</span></div></a>
</div></div></section>

<section class="sec cream"><div class="wrap split">
<div class="frame"><img src="/images/team/genia-long.jpg" alt="Eugenia “Genia” Long, Owner and Broker-in-Charge" loading="lazy" style="object-position:50% 20%"><div class="badge"><b>20+</b><span>Years as Broker-in-Charge in two states</span></div></div>
<div><p class="kicker">Meet your broker</p><h2>Eugenia “Genia” Long</h2>
<blockquote class="pull">Big-firm know-how, with the one-on-one attention you only get from a boutique.</blockquote>
<p>Genia has been a Broker-in-Charge in North Carolina and South Carolina for more than 20 years. She built Estate Legacy as a boutique firm on purpose: a hand-picked team of brokers, a licensed loan officer and an engineer, so every client gets experienced people who answer their own phones.</p>
<p>Whether it’s a first home, a lakefront property, land, an investment or a rental that needs expert management, Genia and her team can bring any deal to the table.</p>
<div class="btns"><a class="btn" href="/team/">Meet the team</a><a class="btn btn-line" href="/contact/">Talk with Genia</a></div></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head split"><div><p class="kicker">The Estate Legacy team</p><h2>Four people. <em>One standard.</em></h2></div><a class="link" href="/team/">Read their stories</a></div>
{TEAM_GRID}
</div></section>

<section class="sec cream"><div class="wrap">
<div class="sec-head split"><div><p class="kicker">Recently sold by our team</p><h2>Every closing is a <em>team effort</em></h2></div><p class="lead" style="margin:0;max-width:44ch">Whatever the price of the home, every client gets the same commitment from the whole team.</p></div>
<div class="sold">
<figure><img src="/images/sold/closing-1.jpg" alt="A new homeowner holding a Sold sign on the porch of her white brick home" loading="lazy"><figcaption><b>Sold</b> · Represented the buyer</figcaption></figure>
<figure><img src="/images/sold/closing-2.jpg" alt="A couple holding a Sold sign on the steps of their new gray home" loading="lazy"><figcaption><b>Sold</b> · Represented the buyer</figcaption></figure>
<figure><img src="/images/sold/closing-3.jpg" alt="A couple holding a Sold sign in front of their new home" loading="lazy" style="object-position:50% 50%"><figcaption><b>Sold</b> · Represented the buyer</figcaption></figure>
</div>
<div class="sold-notes">
<div class="note"><span class="tag">Sold · Southeastern North Carolina</span><h3>Coastal Estate Home</h3><p>A stately two-story home with a full front porch and a double-level rear porch. Out back are a private swim spa, multi-level decking and a putting green. We helped our buyers find a home built for entertaining and relaxing.</p></div>
<div class="note"><span class="tag">Sold · Southeastern North Carolina</span><h3>Raised Beach Cottage</h3><p>A classic raised coastal home with twin front balconies, palm-lined curb appeal and covered parking underneath. Our buyers found their piece of the Carolina coast.</p></div>
</div></div></section>

{REVIEWS}

<section class="sec"><div class="wrap">
<div class="sec-head center"><p class="kicker">Where we work</p><h2>From the lake <em>to the coast</em></h2></div>
<div class="areas">
<div><span class="n">I.</span><h3>Lake Waccamaw</h3><p>Lakefront living, quiet streets and room to breathe. This is home.</p></div>
<div><span class="n">II.</span><h3>Columbus County</h3><p>Land, farmland and homes with space, at prices that still make sense.</p></div>
<div><span class="n">III.</span><h3>Brunswick County</h3><p>Beach towns, golf communities and growing neighborhoods near the coast.</p></div>
<div><span class="n">IV.</span><h3>Wilmington</h3><p>City energy, historic charm and the Cape Fear coast.</p></div>
</div></div></section>

{CTA_BAND}
"""
page("/", "Lake Waccamaw Real Estate & Property Management | Estate Legacy LLC",
     "Buy, sell or manage a rental in Lake Waccamaw, Wilmington and southeastern North Carolina. Your priorities. Our priorities.", home)

# ---------------------------------------------------------------- BUY
buy = phero("/images/sold/closing-2.jpg", "50% 45%", "Buy", "Buy a home", "Find a place <em>worth calling yours.</em>",
            "A lake house for summer weekends, a home closer to Wilmington, or land with room to grow. Tell us where you want to be and what the property needs to do for you.") + f"""
<section class="sec"><div class="wrap">
<div class="sec-head"><p class="kicker">How we work with buyers</p><h2>A local guide, <em>start to finish</em></h2></div>
<div class="feats">
<div class="feat"><span class="num">01</span><h3>Your search</h3><p>Share your preferred towns, budget, timing and must-haves. As members of the Hive MLS, we send you listings that actually fit, including ones that are easy to miss.</p></div>
<div class="feat"><span class="num">02</span><h3>Your financing</h3><p>Sage is a licensed loan officer as well as a broker, so the team understands the money side of your purchase, not just the house.</p></div>
<div class="feat"><span class="num">03</span><h3>Before you offer</h3><p>Walk the property with your priorities in mind. We help you ask about condition, access, ownership costs and the inspections that matter for that home.</p></div>
<div class="feat"><span class="num">04</span><h3>To the closing table</h3><p>Offers, due diligence, inspections, repairs and the attorney closing. We stay on it, and we explain every fee before you sign.</p></div>
</div></div></section>
<section class="sec cream"><div class="wrap split">
<div><p class="kicker">Start your home search</p><h2>Tell us what <em>home</em> looks like</h2><p class="lead">We’ll search the MLS for you and send matches by email or text. No pressure and no automated spam: a real person reads every request.</p>
<p>Not sure what you can afford yet? Ask about our free <a href="/fee-files/">Fee Files checklist</a> so you know every closing cost before you sign.</p></div>
{form("Home search request", "Home search", "The more you tell us, the better the matches.", BASIC + [
    ("area", "Where?", "select", False, ["Lake Waccamaw", "Columbus County", "Brunswick County", "Wilmington", "Not sure yet"]),
    ("budget", "Budget", "text", False, "e.g. $250K–$350K"),
    ("type", "Property type", "select", False, ["Single-family home", "Lakefront", "Beach / coastal", "Land or farmland", "Investment property"]),
    ("timing", "Timing", "select", False, ["As soon as possible", "1–3 months", "3–6 months", "Just looking"]),
    ("notes", "Must-haves", "textarea", True, "Bedrooms, waterfront, acreage, schools…")])}
</div></section>
{REVIEWS}
{CTA_BAND}"""
page("/buy/", "Buy a Home in Lake Waccamaw & Southeastern NC | Estate Legacy LLC",
     "Lake homes, land and family homes across Lake Waccamaw, Columbus County, Brunswick County and Wilmington, with a local guide from first showing to closing.",
     buy, "/buy/", FORM_JS)

# ---------------------------------------------------------------- SELL
sell = phero("/images/sold/closing-1.jpg", "50% 35%", "Sell", "Sell your property", "What’s your <em>home worth?</em>",
             "Thinking about selling in Lake Waccamaw or southeastern North Carolina? Start with a conversation about comparable sales, timing and how to present your property.") + f"""
<section class="sec"><div class="wrap">
<div class="sec-head"><p class="kicker">Our approach</p><h2>Priced right. Presented well. <em>Negotiated hard.</em></h2></div>
<div class="feats">
<div class="feat"><span class="num">01</span><h3>Pricing your home</h3><p>An updated kitchen, lake access, acreage and the condition of nearby sales all change how buyers compare homes. We price from real comparable sales, not guesswork.</p></div>
<div class="feat"><span class="num">02</span><h3>Planning the sale</h3><p>Preparation, photography, showings and marketing, planned around your timeline and how you want to evaluate offers.</p></div>
<div class="feat"><span class="num">03</span><h3>Your bottom line</h3><p>The price you accept isn’t what you walk away with. We give you a seller net sheet up front, so there are no surprises at closing.</p></div>
</div></div></section>
<section class="sec cream"><div class="wrap split">
<div class="frame"><img src="/images/sold/closing-3.jpg" alt="New homeowners holding a Sold sign in front of their home" loading="lazy" style="object-position:50% 55%"><div class="badge"><b>$8.6M</b><span>Closed by our team in under a year</span></div></div>
{form("Home value request", "Request your home value", "Free, no obligation. We’ll follow up personally.", BASIC + [
    ("town", "Town or area", "text", False, "e.g. Lake Waccamaw"),
    ("timing", "When might you sell?", "select", False, ["Within 3 months", "3–6 months", "6–12 months", "Just curious"]),
    ("notes", "Tell us about the property", "textarea", True, "Bedrooms, updates, waterfront, acreage…")])}
</div></section>
{CTA_BAND}"""
page("/sell/", "Sell Your Home | What’s My Home Worth? | Estate Legacy LLC",
     "Request a home value consultation for your Lake Waccamaw or southeastern North Carolina property.", sell, "/sell/", FORM_JS)

# ---------------------------------------------------------------- RENTALS
rent = phero("/images/lake/pier-sunshine.jpg", "50% 60%", "Rentals", "Short- and long-term rentals", "Find a rental that <em>fits your plans.</em>",
             "A few nights near the lake or a place to settle for the year. Ask about availability for your dates and preferred area.") + f"""
<section class="sec"><div class="wrap">
<div class="feats">
<div class="feat"><span class="num">01</span><h3>Short-term stays</h3><p>Share your arrival and departure dates, group size and preferred location, and we’ll tell you what’s available.</p></div>
<div class="feat"><span class="num">02</span><h3>Long-term homes</h3><p>Tell us your move-in date, target monthly rent, bedroom count and any accessibility or pet needs.</p></div>
<div class="feat"><span class="num">03</span><h3>Current tenants</h3><p>For routine requests, email us with your property and the issue. For a true emergency at a property we manage, call {PHONE}, any hour.</p></div>
</div></div></section>
<section class="sec cream"><div class="wrap split">
<div><p class="kicker">Rental request</p><h2>Tell us <em>what you need</em></h2><p class="lead">We’ll reply personally with what’s available. Rentals change quickly, so the sooner we hear from you, the better.</p></div>
{form("Rental availability request", "Ask about availability", "Short-term or long-term, start here.", BASIC + [
    ("kind", "Rental type", "select", False, ["Long-term (lease)", "Short-term stay"]),
    ("dates", "Dates or move-in", "text", False, ""),
    ("beds", "Bedrooms", "select", False, ["1", "2", "3", "4+"]),
    ("rent", "Monthly budget", "text", False, ""),
    ("notes", "Anything else?", "textarea", True, "Pets, area, accessibility…")])}
</div></section>
{CTA_BAND}"""
page("/rentals/", "Rentals in Lake Waccamaw & Southeastern NC | Estate Legacy LLC",
     "Short- and long-term rentals near Lake Waccamaw, Wilmington and the Brunswick County coast.", rent, "/rentals/", FORM_JS)

# ---------------------------------------------------------------- PROPERTY MANAGEMENT
pm = phero("/images/lake/pier-blue-sky.jpg", "30% 60%", "Property Management", "Property management",
           "Your rental, cared for <em>like our own.</em>",
           "From a single lake home to a rental portfolio: full-service management, or only the pieces you need.",
           f'<div class="btns"><a class="btn btn-gold" href="#consult">Request a consultation</a><a class="btn btn-white" href="tel:{PHONE_T}">Call {PHONE}</a></div>') + f"""
<section class="sec"><div class="wrap">
<div class="sec-head center"><p class="kicker">Two ways to work with us</p><h2>Full-service, <em>or à la carte</em></h2><p class="lead">Every owner is different. Pick the plan that fits how you use the property and what you want it to earn.</p></div>
<div class="tiers">
<div class="tier main"><p class="kicker">Most owners choose</p><h3>Full-Service Management</h3><div class="price">10% <small>of rent collected each month</small></div>
<ul><li>Marketing, showings and tenant screening</li><li>Lease preparation and signing</li><li>Monthly rent collection and owner statements</li><li>Maintenance coordination with local vendors</li><li>Routine property inspections</li><li>Renewals and move-out handled for you</li><li>24/7 emergency line, answered by a person</li></ul>
<a class="btn" href="#consult">Request a consultation</a></div>
<div class="tier"><p class="kicker">Only what you need</p><h3>Custom / À la Carte</h3><div class="price" style="font-size:2.1rem">Built around you</div>
<ul><li>Tenant placement only</li><li>Leasing and lease renewals</li><li>Maintenance coordination</li><li>Inspections and move-in / move-out reports</li><li>Short-term rental support</li><li>Ask about anything else you need</li></ul>
<a class="btn btn-line" href="#consult">Build my plan</a></div>
</div></div></section>
<section class="sec-sm cream"><div class="wrap">
<div class="split" style="align-items:start"><div><p class="kicker">Straightforward fees</p><h2>No surprises</h2><p class="lead">What we charge, in plain language.</p></div>
<table class="fee-table"><tbody>
<tr><td><b>Monthly management</b><span>Full-service plan, charged only on rent collected</span></td><td>10%</td></tr>
<tr><td><b>Leasing / tenant placement</b><span>Marketing, screening and lease signing for a new tenant</span></td><td>65% <span style="font:inherit;font-size:.9rem;color:var(--muted)">of one month’s rent</span></td></tr>
<tr><td><b>Lease renewal</b><span>Renewing an existing tenant</span></td><td>$200</td></tr>
</tbody></table></div></div></section>
<section class="sec"><div class="wrap">
<div class="callout"><div><h3>Already a client?</h3><p>Owners and tenants: for a true emergency at a property we manage, call any hour, day or night.</p></div><a class="phone" href="tel:{PHONE_T}">{PHONE}</a></div>
</div></section>
<section class="sec cream" id="consult"><div class="wrap split">
<div><p class="kicker">Free consultation</p><h2>Let’s talk about <em>your property</em></h2><p class="lead">Tell us about the property and what you want from it. We’ll walk you through the right plan and the numbers.</p><blockquote class="pull">Your priorities. Our priorities.</blockquote></div>
{form("Property management consultation", "Request a consultation", "We’ll follow up personally, usually the same day.", BASIC + [
    ("town", "Property location", "text", False, "Town or area"),
    ("kind", "Rental type", "select", False, ["Long-term rental", "Short-term / vacation rental", "Not sure yet"]),
    ("plan", "Interested in", "select", True, ["Full-service management", "À la carte services", "Help me decide"]),
    ("notes", "About the property", "textarea", True, "Bedrooms, current tenant, anything we should know…")])}
</div></section>"""
page("/property-management/", "Property Management in Lake Waccamaw & Southeastern NC | Estate Legacy LLC",
     "Full-service or à la carte property management for long-term and short-term rentals across Lake Waccamaw, Columbus County, Brunswick County and Wilmington.",
     pm, "/property-management/", FORM_JS)

# ---------------------------------------------------------------- INVEST
inv = phero("/images/sold/closing-3.jpg", "50% 30%", "Investors", "Building your legacy", "What comes next <em>for your property?</em>",
            "A family home can become a rental, a future sale or a place the next generation comes back to. We’ll help you think through the practical choices.") + f"""
<section class="sec"><div class="wrap">
<div class="feats">
<div class="feat"><span class="num">01</span><h3>Keep, rent or sell</h3><p>Compare your timetable, the work the property needs and the responsibilities you want to keep, then choose with real numbers in front of you.</p></div>
<div class="feat"><span class="num">02</span><h3>Buying an investment</h3><p>Tell us your preferred location, budget and goals. We start with purchase costs, expected expenses and management needs.</p></div>
<div class="feat"><span class="num">03</span><h3>Land &amp; development</h3><p>Farmland, acreage and lots across Columbus and Brunswick counties. Our team includes a project engineer who has worked on projects from New York to Alabama.</p></div>
</div></div></section>
<section class="sec cream"><div class="wrap split">
<div><p class="kicker">Start the conversation</p><h2>Plan your <em>next move</em></h2><p class="lead">Whether it’s one property or several, we’ll help you see the options clearly.</p><a class="link" href="/property-management/">See property management plans</a></div>
{form("Investment / property plans", "Discuss my property plans", "Tell us where you are and where you want to go.", BASIC + [
    ("goal", "I want to", "select", True, ["Buy an investment property", "Decide whether to keep, rent or sell", "Buy or sell land", "Something else"]),
    ("notes", "Details", "textarea", True, "")])}
</div></section>
{CTA_BAND}"""
page("/invest/", "Investors, Land & Legacy Planning | Estate Legacy LLC",
     "Keep, rent or sell? Investment property, land and development across southeastern North Carolina.", inv, "/invest/", FORM_JS)

# ---------------------------------------------------------------- CONTACT
con = phero("/images/lake/pier-sunshine.jpg", "50% 65%", "Contact", "Contact", "Let’s talk about <em>your next move.</em>",
            "Share the property location, what you have in mind and your timeline. A real person answers, usually the same day.") + f"""
<section class="sec"><div class="wrap split" style="align-items:start">
<div><p class="kicker">Reach us directly</p><h2>We answer <em>our own phones</em></h2>
<div class="cinfo" style="margin-top:40px">
<div><span>Call or text</span><a href="tel:{PHONE_T}">{PHONE}</a></div>
<div><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div><span>Office</span><p>Lake Waccamaw, North Carolina</p></div>
<div><span>Serving</span><p>Lake Waccamaw · Columbus County · Brunswick County · Wilmington</p></div>
</div></div>
{form("Website inquiry", "Send us a message", "Tell us a little, and we’ll take it from there.", BASIC + [
    ("topic", "I’m interested in", "select", True, ["Buying a home", "Selling my home", "Property management", "Renting a home", "Investment or land", "Joining the Estate Legacy team", "Something else"]),
    ("notes", "Message", "textarea", True, "")])}
</div></section>"""
page("/contact/", "Contact Estate Legacy LLC | Lake Waccamaw, NC", "Call 910-625-1704 or send a message to Estate Legacy LLC in Lake Waccamaw, North Carolina.",
     con, "/contact/", FORM_JS)

# ---------------------------------------------------------------- TEAM
PROF = [
    ("genia-long", "Eugenia “Genia” Long", "Owner &amp; Broker-in-Charge", "Broker-in-Charge, North Carolina &amp; South Carolina · 20+ years", "910-625-1704", "genia@estatelegacy.us",
     ["Genia is the founder of Estate Legacy and a Broker-in-Charge in both North Carolina and South Carolina, with more than 20 years leading real estate deals across two states. She built Estate Legacy as a boutique firm on purpose: a hand-picked team of brokers, a licensed loan officer and an engineer, so every client gets big-firm know-how with one-on-one attention.",
      "With two decades of relationships and experience behind her, Genia can bring any deal to the table, whether it’s a first home, a lakefront property, land, an investment portfolio or a rental that needs expert management. Her team has closed $8.6 million in sales in less than a year, and she’s just getting started.",
      "Ask anyone who has worked with her: Genia is sharp, she’s straight with you, and she gets it done. Your priorities are her priorities."]),
    ("sage-mclelland", "Sage McLelland", "Broker &amp; Licensed Loan Officer", "Licensed in North Carolina &amp; South Carolina", "910-770-2414", "sage@estatelegacy.us",
     ["Sage is one of Estate Legacy’s top producers. She is a real estate broker licensed in both North Carolina and South Carolina, and also a licensed loan officer, so she understands both the property and the financing side of every move. Sage walks her clients through the ins and outs of every deal, so they feel informed and comfortable from start to finish.",
      "When she isn’t working, Sage is taking care of her dog, out on the water, spending time with her family and friends, or off on an adventure with Carmin."]),
    ("savanna-donoghue", "Savanna Donoghue", "Realtor®", "Licensed in North Carolina", "910-625-4360", "savanna@estatelegacy.us",
     ["Savanna has been a Realtor for five years, and she has found her home at Estate Legacy. A strong leader with deep real estate knowledge, she has brokered more than $2.9 million in deals this year alone. She guides every client with confidence and care, from the first showing to the closing table.",
      "When she isn’t working, you’ll find Savanna out on the boat or walking with her dog. She’s a true dog mama. She also loves yoga and time with her husband, Jack."]),
    ("annaalease-gore", "AnnaAlease Gore", "Business Development", "Project engineer by background", "910-625-1732", "annaalease@estatelegacy.us",
     ["AnnaAlease leads business development at Estate Legacy. A project engineer by background, she has worked on major construction projects from New York to Alabama, including bridge construction. Her largest project was valued at $8.6 billion. She brings an engineer’s eye for detail, structure and planning to every opportunity Estate Legacy takes on.",
      "Outside of work, AnnaAlease loves spending time with her dog child, Chi, snow skiing, being out on the water and spending time at the beach."]),
]
profiles = "".join(f"""<article class="profile" id="{s}"><div class="pimg"><img src="/images/team/{s}.jpg" alt="{n}" loading="lazy"></div>
<div><p class="kicker">Estate Legacy team</p><h2>{n}</h2><p class="role">{r}</p><p class="lic">{lic}</p>{''.join(f'<p>{x}</p>' for x in bio)}
<div class="contact"><a href="tel:+1{ph.replace('-', '')}">{ph}</a><a href="mailto:{em}">{em}</a></div></div></article>"""
                   for s, n, r, lic, ph, em, bio in PROF)
team = phero("/images/lake/pier-blue-sky.jpg", "70% 55%", "Our Team", "The Estate Legacy team", "The people <em>behind the promise.</em>",
             "A hand-picked boutique team serving buyers, sellers, investors and rental owners across Columbus, Brunswick and New Hanover counties.") + f"""
<section class="sec-sm"><div class="wrap">{profiles}</div></section>
{band("/images/lake/pier-sunshine.jpg", "50% 70%", "Want to <em>join us?</em>", "Estate Legacy is growing. If you’re a licensed broker who wants a boutique firm that puts people first, let’s talk.", f'<a class="btn btn-gold" href="/contact/">Start a confidential conversation</a>')}"""
page("/team/", "Our Team | Estate Legacy LLC", "Meet Genia Long, Sage McLelland, Savanna Donoghue and AnnaAlease Gore of Estate Legacy LLC.", team, "/team/")

# ---------------------------------------------------------------- FEE FILES
fee = phero("/images/sold/closing-1.jpg", "50% 30%", "The Fee Files", "Free from GENIA", "The Fee Files <em>Checklist</em>",
            "Every fee on your closing paperwork should have a name, a reason and an amount. If you can’t get all three, ask before you sign. Read it before you sign it.",
            f'<div class="btns"><a class="btn btn-gold" href="mailto:{EMAIL}?subject=Please%20email%20me%20the%20Fee%20Files%20checklist">Email me the checklist</a><a class="btn btn-white" href="javascript:window.print()">Print or save as PDF</a></div>') + f"""
<section class="sec"><div class="wrap prose">
<h2>Buyer fees <em>to question</em></h2><p class="lead">Compare your Loan Estimate to your Closing Disclosure line by line. A fee that grew or showed up late gets a question.</p>
<ol class="check">
<li><b>Origination or underwriting fee:</b> what the lender charges to make the loan. Ask whether it can come down, and compare it with at least one other lender.</li>
<li><b>Discount points:</b> money paid up front to lower your rate. Ask how many months it takes to earn that money back, and whether you’ll keep the loan that long.</li>
<li><b>Application, processing or admin fees:</b> ask what work each one pays for. Two fees for the same work is a red flag.</li>
<li><b>Rate-lock or lock-extension fees:</b> ask who pays if the closing is delayed by the lender, not by you.</li>
<li><b>Due diligence fee (NC):</b> paid straight to the seller after your offer is accepted, and generally not refunded if you walk away. Know the amount and the deadline before you sign the offer.</li>
<li><b>Attorney and settlement fees:</b> North Carolina closings run through an attorney. Ask for the fee in writing and what it covers.</li>
<li><b>Title insurance:</b> ask for the lender’s policy and owner’s policy as separate amounts.</li>
<li><b>Courier, wire, notary and “document prep” fees:</b> small fees add up. Ask for each one by name.</li>
<li><b>Add-ons:</b> home warranty, extra inspections, “service packages.” Ask whether each is required or optional.</li>
</ol>
<h2>Seller fees <em>to question</em></h2><p class="lead">The price you accept isn’t what you walk away with. Ask for a seller net sheet before you sign a listing or an offer.</p>
<ol class="check">
<li><b>Excise tax (revenue stamps):</b> North Carolina charges $1 for every $500 of the sale price, usually paid by the seller. A $300,000 sale means $600. Seven northeastern NC counties add their own transfer tax on top.</li>
<li><b>Brokerage commission and “transaction” or “admin” fees:</b> commission is negotiable. Ask whether any flat fee is charged on top of it, and what it pays for.</li>
<li><b>Mortgage payoff:</b> ask your lender for a written payoff figure, plus any wire or recording fee to release the loan.</li>
<li><b>HOA fees:</b> transfer, status-letter or “rush” fees. Ask the HOA for the fee list early.</li>
<li><b>Seller concessions:</b> money you agree to give the buyer toward their costs. Make sure the exact amount is in writing.</li>
<li><b>Repairs after inspection:</b> get repair agreements in writing, with a dollar cap.</li>
</ol>
<h2>Five questions <em>to ask before you sign</em></h2>
<ol class="check">
<li>What is this fee for, and who gets the money?</li>
<li>Is it required, or can I say no?</li>
<li>Is it negotiable, and has anyone ever paid less?</li>
<li>Why is it different from my first estimate?</li>
<li>Can I have that answer in writing?</li>
</ol>
<div class="callout" style="margin-top:60px"><div><h3>Questions about a fee?</h3><p>Ask Estate Legacy before you sign.</p></div><a class="phone" href="tel:{PHONE_T}">{PHONE}</a></div>
<p class="disclaim">General information, not legal or tax advice. Your closing attorney and lender have the final numbers for your deal. Sources: N.C. Gen. Stat. § 105-228.30.</p>
</div></section>"""
page("/fee-files/", "The Fee Files Checklist | Free from GENIA | Estate Legacy LLC",
     "A free checklist of buyer and seller closing fees to question before you sign, from GENIA and Estate Legacy.", fee)

print("built")
