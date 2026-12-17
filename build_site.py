# Builds urgentpestservices.com: homepage, /pests/ pages, /guides/ pages, /about/,
# sitemap.xml. Content lives in content_home.py, content_pests.py, content_guides.py.
# Run from the repo folder:  python build_site.py
import html, json, os
from content_home import HOME
from content_pests import PESTS
from content_guides import GUIDES

SITE = "https://urgentpestservices.com"
BRAND = "Urgent Pest Services"
TEL = "+18555732513"
PHONE = "(855) 573-2513"
UPDATED = "2026-12-17"
UPDATED_TXT = "December 2026"
RINGBA = '<script src="//b-js.ringba.com/CA3985aa960ca444d491f7256fdf63c3d7" async></script>'
ROOT = os.path.dirname(os.path.abspath(__file__))

DISCLAIMER = (
    f"{BRAND} is a free referral service. When you call, we connect you with an independent, "
    "locally licensed pest control company that serves your area. We do not perform pest control "
    "work ourselves, and the company you are connected with sets its own prices and service terms. "
    "Costs on this site are typical national ranges for general information only; your quote may be "
    "higher or lower. In a medical emergency, such as a severe allergic reaction to a sting, call 911."
)

BEACON = """<script>
(function(){
  function send(e){var u='https://seniorhomewarranties.com/api/t?e='+e+'&p=pest-seo&c='+encodeURIComponent(location.pathname);
    try{if(!navigator.sendBeacon(u))throw 0}catch(x){fetch(u,{mode:'no-cors',keepalive:true})}}
  send('view');
  document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href^="tel:"]');if(a){send('tap')}});
})();
</script>"""

ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "@id": SITE + "/#org",
    "name": BRAND,
    "url": SITE + "/",
    "logo": SITE + "/imgs/logo-600.png",
    "telephone": "+1-855-573-2513",
    "areaServed": {"@type": "Country", "name": "United States"},
}


def cta(head="Talk to a local pest pro now",
        sub="Call for advice, a free quote, or to book service. Same-day service is available in many areas."):
    return f"""<aside class="cta">
  <p class="cta-h">{head}</p>
  <p>{sub}</p>
  <a class="cta-btn" href="tel:{TEL}">&#128222; Call {PHONE}</a>
  <p class="cta-small">Free to call &middot; No obligation</p>
</aside>"""


def crumbs(items):
    parts = ['<a href="/">Home</a>']
    for name, href in items:
        parts.append(f'<a href="{href}">{name}</a>' if href else f"<span>{name}</span>")
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " &rsaquo; ".join(parts) + "</nav>"


def crumb_schema(items):
    lst = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    for i, (name, href) in enumerate(items, start=2):
        lst.append({"@type": "ListItem", "position": i, "name": name, "item": SITE + href})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": lst}


def faq_block(faqs):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    return f'<h2>Frequently asked questions</h2><div class="faq">{items}</div>'


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def page(*, path, title, description, body, schema, og_type="article", main_class="g-main"):
    url = SITE + path
    tags = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}" />
<meta name="robots" content="index,follow,max-image-preview:large" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="{og_type}" />
<meta property="og:site_name" content="{BRAND}" />
<meta property="og:title" content="{html.escape(title)}" />
<meta property="og:description" content="{html.escape(description)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE}/imgs/og-home.jpg" />
<link rel="icon" href="/imgs/logo-600.png" />
<link rel="stylesheet" href="/css/site.css" />
{tags}
{RINGBA}
</head>
<body>
<header class="g-header">
  <a href="/" class="g-logo"><img src="/imgs/logo-600.png" alt="{BRAND}" width="300" height="44" /></a>
  <nav class="g-nav"><a href="/pests/">Pests</a><a href="/guides/">Costs &amp; Guides</a><a href="/about/">About</a></nav>
  <a class="g-call" href="tel:{TEL}">&#128222; {PHONE}</a>
</header>
<main class="{main_class}">
{body}
</main>
<footer class="g-footer">
  <p class="g-footlinks"><a href="/">Home</a> &middot; <a href="/pests/">Pests we handle</a> &middot; <a href="/guides/">Costs &amp; guides</a> &middot; <a href="/about/">About &amp; how it works</a> &middot; <a href="/privacy-policy.html">Privacy Policy</a></p>
  <p class="g-disc">{DISCLAIMER}</p>
  <p>&copy; 2026 {BRAND}</p>
</footer>
<a class="g-bar" href="tel:{TEL}">&#128222; Call Now: {PHONE}</a>
{BEACON}
</body>
</html>
"""


def article_schema(headline, description, path):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline,
            "description": description, "datePublished": UPDATED, "dateModified": UPDATED,
            "mainEntityOfPage": SITE + path, "image": SITE + "/imgs/og-home.jpg",
            "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/about/"},
            "publisher": {"@id": SITE + "/#org", "@type": "Organization", "name": BRAND,
                          "logo": {"@type": "ImageObject", "url": SITE + "/imgs/logo-600.png"}}}


def link_list(items, base):
    return "".join(f'<li><a href="/{base}/{x["slug"]}/">{x["link"]}</a></li>' for x in items)


def pest_page(p):
    path = f"/pests/{p['slug']}/"
    by_slug = {x["slug"]: x for x in PESTS}
    gslug = {x["slug"]: x for x in GUIDES}
    rel = [by_slug[s] for s in p["related"] if s in by_slug]
    rel_guides = [gslug[s] for s in p.get("guides", []) if s in gslug]
    body_html = p["body"].replace("{CTA}", cta(f"Got {p['name'].lower()}? Get help today."))
    guide_li = link_list(rel_guides, "guides")
    body = f"""{crumbs([("Pests", "/pests/"), (p['name'], None)])}
<article>
<h1>{p['h1']}</h1>
<p class="byline">By the {BRAND} team &middot; Updated {UPDATED_TXT}</p>
<div class="summary"><p class="summary-h">Quick answer</p>{p['summary']}</div>
{body_html}
{faq_block(p['faqs'])}
{cta("Talk to a local " + p['pro'] + " today")}
<section class="related"><h2>Related</h2><ul>{guide_li}{link_list(rel, "pests")}</ul></section>
</article>"""
    schema = [
        article_schema(p["h1"], p["description"], path),
        {"@context": "https://schema.org", "@type": "Service", "serviceType": p["service"],
         "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Country", "name": "United States"},
         "url": SITE + path},
        faq_schema(p["faqs"]),
        crumb_schema([("Pests", "/pests/"), (p["name"], path)]),
    ]
    return path, page(path=path, title=p["title"], description=p["description"], body=body, schema=schema)


def guide_page(g):
    path = f"/guides/{g['slug']}/"
    by_slug = {x["slug"]: x for x in GUIDES}
    pslug = {x["slug"]: x for x in PESTS}
    rel = [by_slug[s] for s in g["related"] if s in by_slug]
    rel_p = [pslug[s] for s in g.get("pests", []) if s in pslug]
    body_html = g["body"].replace("{CTA}", cta(*g.get("cta", ())))
    body = f"""{crumbs([("Costs &amp; Guides", "/guides/"), (g['crumb'], None)])}
<article>
<h1>{g['h1']}</h1>
<p class="byline">By the {BRAND} team &middot; Updated {UPDATED_TXT}</p>
<div class="summary"><p class="summary-h">Quick answer</p>{g['summary']}</div>
{body_html}
{faq_block(g['faqs'])}
{cta("Get a free quote from a local pro")}
<section class="related"><h2>Related</h2><ul>{link_list(rel, "guides")}{link_list(rel_p, "pests")}</ul></section>
</article>"""
    schema = [article_schema(g["h1"], g["description"], path), faq_schema(g["faqs"]),
              crumb_schema([("Costs & Guides", "/guides/"), (g["crumb"], path)])]
    return path, page(path=path, title=g["title"], description=g["description"], body=body, schema=schema)


def pests_hub():
    path = "/pests/"
    cards = "".join(
        f'<li><a href="/pests/{p["slug"]}/"><strong>{p["name"]}</strong><span>{p["card"]}</span></a></li>' for p in PESTS)
    body = f"""{crumbs([("Pests", None)])}
<h1>Pests We Can Help With</h1>
<p class="lead">Pick your pest to see the warning signs, what treatment usually involves, what it costs, and what you can do right now. When you're ready, one call connects you with a licensed local pro.</p>
<ul class="cards">{cards}</ul>
{cta()}"""
    schema = [ORG, crumb_schema([("Pests", path)])]
    return path, page(path=path, title="Pest Control Services: Bed Bugs, Termites, Rodents & More",
                      description="Help with bed bugs, termites, mice, rats, roaches, ants, wasps, fleas, ticks, mosquitoes and more. Signs, treatment, costs, and a local pro in one call.",
                      body=body, schema=schema, og_type="website")


def guides_hub():
    path = "/guides/"
    sections = ""
    for key, label in [("cost", "What pest control costs"), ("problem", "What to do when you find pests")]:
        items = "".join(
            f'<li><a href="/guides/{g["slug"]}/"><strong>{g["h1"]}</strong><span>{g["description"]}</span></a></li>'
            for g in GUIDES if g["category"] == key)
        sections += f'<h2>{label}</h2><ul class="cards">{items}</ul>'
    body = f"""{crumbs([("Costs &amp; Guides", None)])}
<h1>Pest Control Costs &amp; Guides</h1>
<p class="lead">Straight answers on what exterminators charge and what to do the moment you spot a problem.</p>
{sections}
{cta()}"""
    schema = [ORG, crumb_schema([("Costs & Guides", path)])]
    return path, page(path=path, title="Pest Control Costs & How-To Guides | Urgent Pest Services",
                      description="What exterminators charge for termites, bed bugs, rodents, roaches and wasps, plus what to do when you find pests in your home.",
                      body=body, schema=schema, og_type="website")


def about_page():
    path = "/about/"
    body = f"""{crumbs([("About", None)])}
<article>
<h1>About {BRAND}</h1>
<p>{BRAND} makes it fast to get a pest problem handled. Instead of calling company after company, you make one free call to {PHONE} and we connect you with an independent pest control company that serves your area.</p>
<h2>How it works</h2>
<ol>
<li><strong>Call {PHONE}.</strong> Tell us what you're seeing and where you live.</li>
<li><strong>Get connected.</strong> We route your call to a licensed local pest control company in our network that handles your type of problem.</li>
<li><strong>Get advice, a quote, or an appointment.</strong> The company explains your options and pricing. You decide whether to book. There's no obligation.</li>
</ol>
<h2>How we're paid</h2>
<p>We are a referral service, not a pest control company. Pest control companies in our network pay us a marketing fee for calls. You never pay us anything, and the fee does not change the price you are quoted.</p>
<h2>About our guides</h2>
<p>Our guides explain common pests, warning signs, and typical national price ranges so you know what to expect before you call. Prices vary by region, the size of your home and the severity of the problem, so the company you speak with will give you an exact quote. Where health matters, such as ticks, rodents or stinging insects, we point to official public-health guidance.</p>
<h2>Licensing and safety</h2>
<p>Pest control companies must be licensed or certified to apply pesticides in their state. You can always ask the technician for their license number and the products they plan to use.</p>
</article>
{cta()}"""
    return path, page(path=path, title=f"About Us & How It Works | {BRAND}",
                      description=f"How {BRAND} connects you with licensed local pest control companies with one free call, and how we're paid.",
                      body=body, schema=[ORG, crumb_schema([("About", path)])], og_type="website")


def home_page():
    path = "/"
    pest_cards = "".join(
        f'<li><a href="/pests/{p["slug"]}/"><strong>{p["name"]}</strong><span>{p["card"]}</span></a></li>' for p in PESTS)
    cost_links = "".join(
        f'<li><a href="/guides/{g["slug"]}/">{g["link"]}</a></li>' for g in GUIDES if g["category"] == "cost")
    prob_links = "".join(
        f'<li><a href="/guides/{g["slug"]}/">{g["link"]}</a></li>' for g in GUIDES if g["category"] == "problem")
    body = HOME["body"].format(
        TEL=TEL, PHONE=PHONE, PEST_CARDS=pest_cards, COST_LINKS=cost_links, PROB_LINKS=prob_links,
        CTA=cta(), FAQ=faq_block(HOME["faqs"]))
    schema = [ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE + "/",
                    "publisher": {"@id": SITE + "/#org"}}, faq_schema(HOME["faqs"])]
    return path, page(path=path, title=HOME["title"], description=HOME["description"], body=body,
                      schema=schema, og_type="website", main_class="h-main")


def write(path, content):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main():
    pages = [home_page(), pests_hub(), guides_hub(), about_page()]
    pages += [pest_page(p) for p in PESTS]
    pages += [guide_page(g) for g in GUIDES]
    for p, c in pages:
        write(p, c)
    urls = "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p, _ in pages)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print(f"Built {len(pages)} pages")


if __name__ == "__main__":
    main()
