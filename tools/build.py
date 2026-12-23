"""Writes the course pages, course list and sitemap from courses.json.

Run from the repository root after changing courses.json:  python3 tools/build.py
Prices also appear on the front page (public/index.html); this script checks they match.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
SITE = "https://www.kennesaw-defense.com"  # tools/netlify.sh swaps in the real address on each deploy
NAME = "Kennesaw Defense Academy"
courses = json.loads((ROOT / "tools/courses.json").read_text())
by_slug = {c["slug"]: c for c in courses}
e = html.escape
home = (PUB / "index.html").read_text()

HEADER = re.search(r"<header>.*?</header>", home, re.S).group(0)
FOOTER = re.search(r"<footer>.*?</footer>", home, re.S).group(0)
ORG = {"@id": f"{SITE}/#academy"}


def url(c):
    return f"{SITE}/courses/{c['slug']}/"


def course_data(c):
    return {
        "@type": "Course", "@id": url(c) + "#course", "url": url(c),
        "name": f"{c['title']}", "description": c["intro"],
        "provider": {"@type": "Organization", "name": NAME, "url": SITE + "/"},
        "offers": {"@type": "Offer", "category": "Paid", "price": c["price"], "priceCurrency": "USD", "url": url(c)},
    }


def crumbs(*items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def page(path, title, desc, graph, body):
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="robots" content="max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a0a0a">
<link rel="icon" href="/img/icon.png">
<link rel="preload" href="/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{data}</script>
</head>
<body>
{HEADER}
<main>
{body}
</main>
{FOOTER}
</body>
</html>
"""
    f = PUB / path.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out)


for c in courses:
    card = re.search(rf'data-price="{c["slug"]}">\$(\d+)<', home)
    assert card and int(card.group(1)) == c["price"], f"Front page price differs for {c['name']}"
    n = by_slug[c["next"]]
    facts = [("Price", f"${c['price']}"), ("Level", c["level"])]
    if c.get("length"):
        facts.insert(1, ("Length", c["length"]))
    if c.get("place"):
        facts.append(("Where", c["place"]))
    body = f"""<section class="band lead"><div class="in">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/courses/">Courses</a> / <span aria-current="page">{e(c['name'])}</span></nav>
<h1>{e(c['title'])}</h1>
<p class="intro">{e(c['intro'])}</p>
<a class="btn" href="/?course={e(c['name']).replace(' ', '+')}#request">Request this course</a>
</div></section>
<section class="band white"><div class="in">
<dl class="facts">{''.join(f'<div><dt>{k}</dt><dd>{e(v)}</dd></div>' for k, v in facts)}</dl>
<div class="two">
<div><h2>What you will learn</h2><ul class="learn">{''.join(f'<li>{e(x)}</li>' for x in c['learn'])}</ul></div>
<div><h2>Who it is for</h2><p class="who-for">{e(c['for'])}</p>
<h3 class="next">Next step</h3><p><a href="/courses/{n['slug']}/">{e(n['title'])}</a>: {e(n['short'][0].lower() + n['short'][1:])}</p></div>
</div></div></section>
<section class="band"><div class="in">
<h2>Led by a retired Navy captain</h2>
<p class="intro">Frank Miller founded {NAME} in Kennesaw, Georgia, after 27 years in the Navy. He is certified as an instructor by the NRA and the USCCA. Questions about this course? Call <a href="tel:+16197968847">619-796-8847</a>.</p>
</div></section>"""
    where = "Kennesaw, GA" if c["slug"] != "long-range-shooting" else "1,000 yard range"
    page(f"/courses/{c['slug']}/", f"{c['title']} | {where} | KDA",
         f"{c['short']} ${c['price']}. Taught by {NAME} of Kennesaw, Georgia, founded by a retired Navy captain.",
         [course_data(c), crumbs(("Home", SITE + "/"), ("Courses", SITE + "/courses/"), (c["name"], url(c)))], body)

rows = "".join(f"""<li><a href="/courses/{c['slug']}/"><h2>{e(c['title'])}</h2><p>{e(c['short'])}</p></a><b>${c['price']}</b></li>""" for c in courses)
page("/courses/", "Firearms courses and prices | Kennesaw, GA | KDA",
     "All eleven courses at Kennesaw Defense Academy with prices: beginner handgun, pistol, AR-15, concealed carry, long range, first aid and private lessons.",
     [{"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": course_data(c)} for i, c in enumerate(courses)]},
      crumbs(("Home", SITE + "/"), ("Courses", SITE + "/courses/"))],
     f"""<section class="band lead"><div class="in">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">Courses</span></nav>
<h1>Firearms courses and prices</h1>
<p class="intro">Eleven courses for new and experienced shooters, from a first handgun class in Kennesaw, Georgia, to long range rifle.</p>
</div></section>
<section class="band white"><div class="in"><ul class="all">{rows}</ul></div></section>""")

paths = ["/", "/courses/"] + [f"/courses/{c['slug']}/" for c in courses]
(PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"<url><loc>{SITE}{p}</loc></url>\n" for p in paths) + "</urlset>\n")
(PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
fixed = [("/classes-and-events", "/courses/"), ("/firearms-training", "/courses/"), ("/about", "/#founder"),
         ("/book-online", "/#request"), ("/contact-us", "/#request")]
(PUB / "_redirects").write_text("# Old Wix addresses, sent to their new pages\n"
                                + "".join(f"{o} {n} 301\n" for o, n in fixed)
                                + "".join(f"{o} /courses/{c['slug']}/ 301\n" for c in courses for o in c["from"]))
print(len(paths), "pages in the sitemap")
