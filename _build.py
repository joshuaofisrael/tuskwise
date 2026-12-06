#!/usr/bin/env python3
"""TuskWise static site builder. Renders _src/ fragments into static HTML at the repo root.

To move to the custom domain (planned: tuskwise.com): change SITE_URL below to "https://tuskwise.com/" (one line).
The build then writes the CNAME file itself (and deletes it while SITE_URL is a github.io URL).
Run `python3 _build.py`, commit, push, set the domain in Settings > Pages, then ping IndexNow (./indexnow.sh).
"""
import json, os, re, html, glob, datetime
from urllib.parse import urlparse

SITE_URL = "https://tuskwise.com/"   # <- the ONLY place the base URL lives
SITE_NAME = "TuskWise"
LEGAL = "Joshua Israel Ventures LLC"
GSC_TOKEN = "GJNmCtO-ITTkZ7nIhzAec9qveqPvQ24hSrZxLGKwuvc"          # Google Search Console verification token (meta tag); Joshua generates it in GSC
GA_ID = "G-0NVFYH6S61"
# Consent Mode v2: everything denied by default; gtag.js is injected only after the visitor accepts.
GA_HEAD = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
           "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'});"
           "</script>")
CONSENT_JS = r"""<script>(function(){var K='mtm-analytics-consent',G='""" + GA_ID + r"""',loaded=false;
function load(){if(loaded)return;loaded=true;gtag('consent','update',{analytics_storage:'granted'});var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+G;document.head.appendChild(s);gtag('js',new Date());gtag('config',G,{anonymize_ip:true});}
function wipe(){document.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(n.indexOf('_ga')===0){var d=location.hostname.replace(/^www\./,'');['', ';domain=.'+d, ';domain='+d].forEach(function(x){document.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/'+x;});}});}
function close(){var b=document.getElementById('mtm-consent');if(b)b.remove();}
function set(v){try{localStorage.setItem(K,v);}catch(e){}close();if(v==='granted')load();else{gtag('consent','update',{analytics_storage:'denied'});wipe();window['ga-disable-'+G]=true;}}
function show(){if(document.getElementById('mtm-consent'))return;var d=document.createElement('div');d.id='mtm-consent';d.setAttribute('role','dialog');d.setAttribute('aria-label','Cookie consent');
d.innerHTML='<p>We use Google Analytics cookies to count visits, only if you agree. <a href="/privacy.html#ga4">Privacy policy</a></p><button type="button" class="acc">Accept</button> <button type="button" class="rej">Decline</button>';
d.querySelector('.acc').onclick=function(){set('granted');};d.querySelector('.rej').onclick=function(){set('denied');};document.body.appendChild(d);}
var v=null;try{v=localStorage.getItem(K);}catch(e){}
if(v==='granted')load();else if(v!=='denied')show();
document.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-consent-open]');if(t){e.preventDefault();show();}});})();</script>"""
CONSENT_CSS = ("<style>#mtm-consent{position:fixed;left:1rem;right:1rem;bottom:1rem;max-width:34rem;margin:auto;background:#1a1464;color:#fff;"
               "padding:1rem;border-radius:12px;box-shadow:0 4px 18px rgba(0,0,0,.3);z-index:999;font-size:.95rem}"
               "#mtm-consent p{margin:0 0 .6rem}#mtm-consent a{color:#ffe566}#mtm-consent button{font:inherit;padding:.45rem 1rem;border-radius:8px;border:2px solid #fff;cursor:pointer}"
               "#mtm-consent .acc{background:#ffe566;color:#1a1464;border-color:#ffe566}#mtm-consent .rej{background:transparent;color:#fff}"
               "#mtm-consent button:focus-visible{outline:3px solid #ff3b7a;outline-offset:2px}</style>")
CF_BEACON_TOKEN = "7d94343603ce4dd49e0a4807313dcc5b"    # Cloudflare Web Analytics beacon token; empty = no beacon emitted
INDEXNOW_KEY = "e431c862123afb33b22681739bf0f4c8"

# Population and Red List claims. figures_checked is the last date those sources were opened.
# The next check is due six calendar months later. Past that date the page keeps its numbers
# and shows a visible past review label. It stays indexable. Do not invent a new check date.
FIGURES_REVIEW_MONTHS = 6
REQUIRE_FIGURES = [
    "index.html",
    "conservation.html",
    "african-forest-elephant.html",
    "african-savanna-elephant.html",
    "african-vs-asian-elephant.html",
    "asian-elephant.html",
    "blog/how-many-elephants-are-left.html",
    "blog/is-it-ethical-to-ride-elephants.html",
    "teachers/elephant-species-fact-sheet.html",
]
# Retired URLs. Full previous files live under _archive/ (not published).
# Do not put a # fragment in the _redirects destination: that file treats # as a comment.
# link_href may include a fragment for the HTML fallback.
REDIRECTS = [
    {
        "src": "/blog/why-do-elephants-have-tusks.html",
        "dest": "/anatomy.html",
        "link": "/anatomy.html#tusks",
        "h1": "This page has moved",
        "blurb": "This short post repeated the tusk section of the anatomy guide and did not add a separate study. The guide is the page to use.",
    },
    {
        "src": "/editorial-policy.html",
        "dest": "/disclosure.html",
        "link": "/disclosure.html",
        "h1": "This page has moved",
        "blurb": "The editorial and sourcing policy is the full statement of how TuskWise writes and checks pages. This short page repeated it.",
    },
]
FORM_EMAIL = "joshuaofisrael@gmail.com"

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE_PATH = urlparse(SITE_URL).path or "/"   # "/tuskwise/" now, "/" on a custom domain
OG_IMAGE = SITE_URL + "og-image.png"

NAV = [
    ("home", "Home", "index.html"),
    ("compare", "Species Compared", "african-vs-asian-elephant.html"),
    ("savanna", "Savanna Elephant", "african-savanna-elephant.html"),
    ("forest", "Forest Elephant", "african-forest-elephant.html"),
    ("asian", "Asian Elephant", "asian-elephant.html"),
    ("anatomy", "Anatomy", "anatomy.html"),
    ("behavior", "Behavior", "behavior.html"),
    ("intelligence", "Intelligence", "intelligence.html"),
    ("habitats", "Habitats & Diet", "habitats.html"),
    ("conservation", "Conservation", "conservation.html"),
    ("viewing", "Ethical Viewing", "ethical-viewing.html"),
    ("checklist", "Sanctuary Checklist", "elephant-sanctuary-checklist.html"),
    ("faq", "FAQ", "faq.html"),
    ("glossary", "Glossary", "glossary.html"),
    ("teachers", "For Teachers", "teachers/index.html"),
    ("games", "Games", "games/index.html"),
    ("blog", "Blog", "blog/index.html"),
]

LOGO = ('<svg role="img" width="36" height="36" viewBox="0 0 64 64" aria-hidden="true"><title>TuskWise logo</title>'
        '<rect width="64" height="64" rx="16" fill="#ffe566"/>'
        '<ellipse cx="17" cy="28" rx="12" ry="15" fill="#1f4bff"/><ellipse cx="47" cy="28" rx="12" ry="15" fill="#ff3b7a"/>'
        '<circle cx="32" cy="26" r="14" fill="#4d74ff"/>'
        '<path d="M26 34C25 40 22 44 18 43" fill="none" stroke="#ffe566" stroke-width="3.4" stroke-linecap="round"/><path d="M38 34C39 40 42 44 46 43" fill="none" stroke="#ffe566" stroke-width="3.4" stroke-linecap="round"/>'
        '<path d="M32 33c0 9-1 15 4 19 3 2 7 0 7-3" fill="none" stroke="#1a1464" stroke-width="6" stroke-linecap="round"/>'
        '<circle cx="26" cy="24" r="2" fill="#16182a"/><circle cx="38" cy="24" r="2" fill="#16182a"/>'
        '<circle cx="31" cy="32" r="2.2" fill="#ff3b7a"/>'
        '</svg>')


# AI-generated, photorealistic illustrative images (images/*.webp, 1280x720). Key = output page; value = (file, alt text).
AI_ALT = {
 "savanna-mother-calf-card": "An African elephant mother and her small calf walking together.",
 "elephant-quiet-walk-hero": "Photorealistic AI-generated image of an African elephant walking gently across a sandy savanna track at sunrise.",
 "elephant-foot-sand": "Photorealistic AI-generated close-up of an elephant foot pressing into soft sand, showing the textured sole.",
 "elephant-tusks-hero": "Photorealistic AI-generated image of an African elephant with long curved tusks standing in dry savanna grass.",
 "herd-waterhole": "Photorealistic AI-generated image of an African elephant family drinking at a waterhole at golden hour.",
 "portrait-eye": "Photorealistic AI-generated close-up of an African elephant's eye and wrinkled skin.",
 "herd-walking": "Photorealistic AI-generated image of an elephant family walking in a line across dry savanna with acacia trees behind.",
 "feeding": "Photorealistic AI-generated image of an African elephant pulling green grass into its mouth with its trunk.",
 "running": "Photorealistic AI-generated image of an African elephant running across open grassland with dust flying.",
 "tuskless": "Photorealistic AI-generated image of a tuskless female African elephant standing in savanna grass.",
 "dust-bath": "Photorealistic AI-generated image of an elephant throwing red dust over its back with its trunk.",
 "old-elephant": "Photorealistic AI-generated image of an old African elephant with wrinkled skin and worn tusks at dusk.",
 "asian-forest-wild": "Photorealistic AI-generated image of wild Asian elephants walking through misty green forest.",
 "resting": "Photorealistic AI-generated image of an elephant resting in the shade of a tree at midday.",
 "brain-portrait": "Photorealistic AI-generated close-up portrait of an African elephant's head, showing its large forehead and an alert eye.",
 "trunk-dexterity": "Photorealistic AI-generated image of an African elephant using the fingerlike tip of its trunk to pluck a single leaf from a branch.",
}
AI_PAGES = {
 "blog/why-do-male-elephants-leave-the-herd.html": "trunk-dexterity",
 "blog/how-do-elephant-families-raise-calves.html": "savanna-mother-calf-card",
 "blog/why-can-elephants-walk-so-quietly.html": "elephant-quiet-walk-hero",
 "blog/why-is-elephant-skin-so-wrinkly.html": "dust-bath",
 "blog/how-many-toes-and-toenails-do-elephants-have.html": "elephant-foot-sand",
 "blog/what-is-musth-in-elephants.html": "elephant-tusks-hero",
 "conservation.html": "herd-walking", "intelligence.html": "portrait-eye", "faq.html": "herd-waterhole",
 "elephant-sanctuary-checklist.html": "asian-forest-wild", "about.html": "herd-waterhole",
 "blog/index.html": "herd-waterhole",
 "blog/how-much-do-elephants-eat-and-drink.html": "feeding",
 "blog/how-many-muscles-are-in-an-elephant-trunk.html": "feeding",
 "blog/how-much-does-an-elephant-weigh.html": "herd-walking",
 "blog/how-many-teeth-do-elephants-have.html": "old-elephant",
 "blog/are-elephants-afraid-of-bees.html": "herd-walking",
 "blog/why-dont-elephants-get-cancer.html": "old-elephant",
 "blog/can-elephants-swim.html": "herd-waterhole",
 "blog/oregon-zoo-elephant-calf-tula-tu-treated-for-eehv.html": "asian-forest-wild",
 "blog/thailand-seizes-3-tonnes-of-ivory-from-zambia-at-laem-chabang.html": "old-elephant",
 "blog/sri-lanka-armed-forces-to-help-protect-wild-tuskers.html": "asian-forest-wild",
 "blog/how-fast-can-elephants-run.html": "running",
 "blog/why-are-some-elephants-born-without-tusks.html": "tuskless",
 "blog/why-do-elephants-throw-mud-and-dust-on-themselves.html": "dust-bath",
 "blog/how-long-do-elephants-live.html": "old-elephant",
 "blog/do-elephants-use-tools.html": "portrait-eye",
 "blog/can-elephants-recognize-themselves-in-a-mirror.html": "portrait-eye",
 "blog/do-elephants-really-never-forget.html": "portrait-eye",
 "blog/do-elephants-have-names-for-each-other.html": "herd-waterhole",
 "blog/do-elephants-mourn-their-dead.html": "herd-waterhole",
 "blog/how-do-elephants-communicate-over-long-distances.html": "herd-walking",
 "blog/how-many-elephants-are-left.html": "herd-walking",
 "blog/how-long-do-elephants-sleep.html": "resting",
 "blog/is-it-ethical-to-ride-elephants.html": "asian-forest-wild",
 "blog/how-smart-are-elephants.html": "brain-portrait",
 "blog/can-elephants-jump.html": "running",
 "blog/do-elephants-have-the-best-sense-of-smell.html": "portrait-eye",
}
AI_NOTE = "AI-generated illustrative image, not a photograph of a real event."

# Real photo thumbs for related-read cards (pages that use /photos/ heroes, not AI_PAGES).
PHOTO_THUMBS = {
    "african-savanna-elephant.html": ("photos/savanna-mother-calf.webp", "African savanna elephant and calf after a mud bath."),
    "african-forest-elephant.html": ("photos/forest-calf.webp", "African forest elephant calf at a forest clearing."),
    "asian-elephant.html": ("photos/asian-kui-buri.webp", "Asian elephant mother and calf walking through tall grass."),
    "african-vs-asian-elephant.html": ("photos/asian-mudumalai.webp", "Asian elephant and calf standing among dry grass and trees."),
    "anatomy.html": ("photos/trunk-water.webp", "An elephant trunk rising out of water."),
    "behavior.html": ("photos/calf-mud-play.webp", "A young elephant calf playing in mud with its family."),
    "habitats.html": ("photos/forest-drinking.webp", "Forest elephant mother and calf drinking at a waterhole."),
    "ethical-viewing.html": ("photos/calf-splash.webp", "A young elephant spraying water at a waterhole."),
    "blog/why-do-elephants-have-big-ears.html": ("photos/spraying-water.webp", "An African elephant spraying water over its back."),
    "blog/how-long-are-elephants-pregnant.html": ("photos/kenya-family.webp", "A calf with adult African elephants at a waterhole."),
    "blog/how-do-elephant-families-raise-calves.html": ("photos/savanna-mother-calf.webp", "An African elephant mother and calf walking together."),
}

def ai_img(key, prefix, lazy=True, cls=""):
    lz = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<img{cls} src="{prefix}images/{key}.webp" alt="{esc(AI_ALT[key])}" width="1280" height="720"{lz}>')

def ai_figure(key, prefix):
    return (f'<figure class="photo ai">{ai_img(key, prefix, lazy=False)}'
            f'<figcaption>{AI_NOTE} <a href="{prefix}image-policy/">Source</a>.</figcaption></figure>')

def related_thumb(out, href, prefix):
    if out in AI_PAGES:
        return f'<a class="thumb" href="{href}" tabindex="-1" aria-hidden="true">{ai_img(AI_PAGES[out], prefix)}</a>'
    if out in PHOTO_THUMBS:
        src, alt = PHOTO_THUMBS[out]
        return (f'<a class="thumb" href="{href}" tabindex="-1" aria-hidden="true">'
                f'<img src="{prefix}{src}" alt="{esc(alt)}" width="960" height="640" loading="lazy" decoding="async"></a>')
    return ""

def related_block(related_ids, by_out, prefix, limit=4, heading="Keep reading"):
    items = []
    for r in related_ids:
        if len(items) >= limit:
            break
        t = by_out.get(r)
        if not t:
            continue
        href = prefix + r
        thumb = related_thumb(r, href, prefix)
        items.append(f'<li>{thumb}<div><a href="{href}">{esc(t.get("short", t["h1"]))}</a></div></li>')
    if not items:
        return ""
    return (f'<aside class="related related-thumbs" aria-label="Related reading">'
            f'<h2>{esc(heading)}</h2><ul>{"".join(items)}</ul></aside>')

HOME_STRIP = ["herd-waterhole", "portrait-eye", "herd-walking"]
HOME_CAPS = {"herd-waterhole": "Waterholes bring herds together", "portrait-eye": "Elephants are among the most intelligent animals", "herd-walking": "Family herds travel far for food and water"}

def esc(s):
    return html.escape(s, quote=True)

def load(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"<!--meta\s*(\{.*?\})\s*-->\s*", raw, re.S)
    if not m:
        raise SystemExit("missing meta: " + path)
    meta = json.loads(m.group(1))
    meta["body"] = raw[m.end():]
    return meta

def collect():
    pages = []
    for f in sorted(glob.glob(os.path.join(ROOT, "_src/pages/*.html"))):
        p = load(f); slug = os.path.basename(f)
        p["out"] = slug
        pages.append(p)
    for f in sorted(glob.glob(os.path.join(ROOT, "_src/blog/*.html"))):
        p = load(f); slug = os.path.basename(f)
        p["out"] = "blog/" + slug
        p.setdefault("nav", "blog")
        if slug != "index.html":
            p.setdefault("kind", "post")
        pages.append(p)
    for sub in ("teachers", "research", "credits", "image-policy"):
        for f in sorted(glob.glob(os.path.join(ROOT, "_src", sub, "*.html"))):
            p = load(f); slug = os.path.basename(f)
            p["out"] = sub + "/" + slug
            p.setdefault("nav", "teachers")
            pages.append(p)
    # Games hub + per-game folders (games/index.html and games/<slug>/index.html)
    games_src = os.path.join(ROOT, "_src", "games")
    for f in sorted(glob.glob(os.path.join(games_src, "*.html"))):
        p = load(f); slug = os.path.basename(f)
        p["out"] = "games/" + slug
        p.setdefault("nav", "games")
        p.setdefault("noads", True)
        pages.append(p)
    for f in sorted(glob.glob(os.path.join(games_src, "*", "index.html"))):
        p = load(f)
        rel = os.path.relpath(f, os.path.join(ROOT, "_src"))
        p["out"] = rel.replace("\\", "/")
        p.setdefault("nav", "games")
        p.setdefault("noads", True)
        pages.append(p)
    return pages

def url_for(out):
    if out == "index.html":
        return SITE_URL
    if out.endswith("/index.html"):
        return SITE_URL + out[:-len("index.html")]
    return SITE_URL + out

def org(include_logo=True):
    o = {"@type": "Organization", "@id": SITE_URL + "#organization", "name": SITE_NAME, "url": SITE_URL,
         "parentOrganization": {"@type": "Organization", "name": LEGAL},
         "email": FORM_EMAIL, "brand": {"@type": "Brand", "name": SITE_NAME}}
    if include_logo:
        o["logo"] = SITE_URL + "logo.png"
    return o

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def nice_date(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.day} {dt.strftime('%B %Y')}"

def add_months(d, months):
    month = d.month - 1 + months
    year = d.year + month // 12
    month = month % 12 + 1
    dim = [31, 29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
           31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1]
    return datetime.date(year, month, min(d.day, dim))

def figures_note(p, today=None):
    checked = p.get("figures_checked")
    if not checked:
        return ""
    dt = datetime.date.fromisoformat(checked)
    due = add_months(dt, FIGURES_REVIEW_MONTHS)
    today = today or datetime.date.today()
    checked_s = nice_date(checked)
    due_s = nice_date(due.isoformat())
    if today > due:
        return (f'<p class="callout figures-stale" id="figures-review"><b>Past review date.</b> '
                f'Population and status figures on this page were last checked on {checked_s}. '
                f'They were due for another check by {due_s}. These remain the last published estimates '
                f'the {SITE_NAME} editorial team verified. Each number still names the report year it comes from.</p>')
    return (f'<p class="callout" id="figures-review">Population and status figures on this page were checked on {checked_s}. '
            f'The next check is due by {due_s}. Each number names the report year it comes from.</p>')

# Small decorative doodle (original): elephant footprints and a leaf, hidden from assistive tech.
PRINTS = ('<svg class="prints" viewBox="0 0 132 24" aria-hidden="true" focusable="false">'
          '<defs><g id="fp"><ellipse cx="0" cy="2" rx="7" ry="6.5" fill="#1f4bff"/>'
          '<circle cx="-4.5" cy="-5.5" r="1.8" fill="#ff3b7a"/><circle cx="0" cy="-7" r="1.8" fill="#ffe566"/>'
          '<circle cx="4.5" cy="-5.5" r="1.8" fill="#1f4bff"/></g></defs>'
          '<use href="#fp" x="12" y="13"/><use href="#fp" x="38" y="11"/>'
          '<path d="M56 18c0-8 6-13 14-13 0 8-6 13-14 13z" fill="#ff3b7a"/><path d="M58 16l9-8" stroke="#1a1464" stroke-width="1.5" stroke-linecap="round"/>'
          '<path d="M76 18c0-8 6-13 14-13 0 8-6 13-14 13z" fill="#ffe566"/>'
          '<use href="#fp" x="104" y="11"/><use href="#fp" x="122" y="13"/></svg>')

def head(p, canonical, prefix, noindex=False, absolute=False):
    title = p["title"]; desc = p["description"]
    css = (BASE_PATH + "style.css") if absolute else (prefix + "style.css")
    fav = (BASE_PATH + "favicon.svg") if absolute else (prefix + "favicon.svg")
    h = ['<!doctype html><html lang="en"><head><meta charset="utf-8">']
    if p["out"] == "index.html" and GSC_TOKEN:
        h.append(f'<meta name="google-site-verification" content="{esc(GSC_TOKEN)}">')
    h.append('<meta name="viewport" content="width=device-width,initial-scale=1">')
    h.append(GA_HEAD + CONSENT_CSS)
    h.append(f"<title>{esc(title)}</title><meta name=\"description\" content=\"{esc(desc)}\">")
    if noindex:
        h.append('<meta name="robots" content="noindex">')
    if canonical:
        h.append(f'<link rel="canonical" href="{canonical}">')
    font = (BASE_PATH if absolute else prefix) + "fonts/fredoka-600-latin.woff2"
    h.append(f'<link rel="preload" href="{font}" as="font" type="font/woff2" crossorigin>'
             f'<link rel="stylesheet" href="{css}"><link rel="icon" href="{fav}" type="image/svg+xml">')
    ogt = "article" if p.get("kind") in ("post", "article") else "website"
    h.append(f'<meta property="og:type" content="{ogt}"><meta property="og:site_name" content="{SITE_NAME}">'
             f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">'
             + (f'<meta property="og:url" content="{canonical}">' if not noindex else "") +
             f'<meta property="og:image" content="{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
             f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}">'
             f'<meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{OG_IMAGE}">')
    return "".join(h)

def header(active, prefix, absolute=False):
    base = BASE_PATH if absolute else prefix
    links = []
    for key, label, href in NAV:
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{base}{href}"{cur}>{esc(label)}</a>')
    return (f'<header><a class="brand" href="{base}index.html">{LOGO}<span>{SITE_NAME}</span></a>'
            '<button class="menu" aria-label="Menu" onclick="document.body.classList.toggle(\'open\')">&#9776;</button>'
            f'<nav aria-label="Main">{"".join(links)}</nav></header>')

def footer(prefix, absolute=False):
    base = BASE_PATH if absolute else prefix
    beacon = ""
    if CF_BEACON_TOKEN:
        beacon = ("<script defer src='https://static.cloudflareinsights.com/beacon.min.js' "
                  "data-cf-beacon='{\"token\": \"" + CF_BEACON_TOKEN + "\"}'></script>")
    return (f'<footer>{PRINTS}<section class="contact-us" id="contact-us"><h2>Contact us</h2><p>Questions, corrections or ideas? Email '
            f'<a href="mailto:{FORM_EMAIL}">{FORM_EMAIL}</a> or use our <a href="{base}contact.html">contact form</a>.</p></section>'
            f'<p class="flinks"><a href="{base}terms.html">Terms</a> &middot; <a href="{base}privacy.html">Privacy</a> &middot; '
            f'<a href="{base}disclaimer.html">Disclaimer</a> &middot; <a href="{base}disclosure.html">Editorial &amp; sourcing policy</a> &middot; '
            f'<a href="{base}image-policy/">Image policy</a> &middot; '
            f'<a href="{base}contact.html">Contact</a> &middot; <a href="{base}about.html">About</a> &middot; '
            f'<a href="{base}teachers/index.html">For Teachers</a> &middot; <a href="{base}games/index.html">Games</a> &middot; <a href="{base}credits/index.html">Photo credits</a> &middot; <a href="{base}blog/index.html">Blog</a> &middot; <a href="#" data-consent-open>Cookie settings</a></p>'
            f'<p>Original educational content about elephants. All text is original. Photos are credited; other images are AI-generated illustrations (see our <a href="{base}image-policy/">image policy</a>).</p></footer>{beacon}{CONSENT_JS}</body></html>')

MLA_MON = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]

def cite_box(p, canonical, prefix):
    title = esc(p["h1"]); reviewed = p.get("modified", p["published"])
    dt = datetime.date.fromisoformat(reviewed)
    mon = dt.strftime("%B")
    end = "" if title[-1:] in "?!" else "."
    bare = canonical.replace("https://", "")
    apa = f"{SITE_NAME}. ({dt.year}, {mon} {dt.day}). <i>{title}</i>{end} {canonical}"
    mla = f"&ldquo;{title}{end}&rdquo; <i>{SITE_NAME}</i>, {dt.day} {MLA_MON[dt.month - 1]} {dt.year}, {bare}."
    chi = f"{SITE_NAME}. &ldquo;{title}{end}&rdquo; {SITE_NAME}. Last modified {mon} {dt.day}, {dt.year}. {canonical}."
    return (f'<section class="card cite" id="cite"><h2>Cite this page</h2>'
            f'<p class="meta">Last reviewed {nice_date(reviewed)}. Suggested citations for students and teachers:</p>'
            f'<p><b>APA</b><br>{apa}</p><p><b>MLA</b><br>{mla}</p><p><b>Chicago</b><br>{chi}</p>'
            f'<p class="meta">Using a fact from a study? Cite the original paper too. The <a href="{prefix}research/index.html">research page</a> lists the peer reviewed papers behind TuskWise with DOIs.</p></section>')

def render(p, by_out):
    out = p["out"]; depth = out.count("/"); prefix = "../" * depth
    canonical = url_for(out)
    noindex = p.get("noindex", False)
    body = p["body"].replace("@/", prefix).replace("{{SITE_URL}}", SITE_URL)
    kind = p.get("kind", "article")
    parts = [head(p, canonical, prefix, noindex=noindex)]
    # JSON-LD
    if out == "index.html":
        parts.append(ld({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL,
                         "@id": SITE_URL + "#website",
                         "description": p["description"], "publisher": {"@id": SITE_URL + "#organization"}}))
        parts.append(ld({"@context": "https://schema.org", **org()}))
    elif not noindex:
        if kind in ("article", "post"):
            parts.append(ld({"@context": "https://schema.org", "@type": "NewsArticle" if p.get("news") else ("Article" if kind == "article" else "BlogPosting"),
                             "headline": p["h1"], "description": p["description"], "image": (SITE_URL + "images/" + AI_PAGES[out] + ".webp") if out in AI_PAGES else OG_IMAGE,
                             "datePublished": p["published"], "dateModified": p.get("modified", p["published"]),
                             "author": org(False), "publisher": org(),
                             "mainEntityOfPage": {"@type": "WebPage", "@id": canonical}, "inLanguage": "en"}))
        elif kind == "learning":
            lr = {"@context": "https://schema.org", "@type": "LearningResource", "name": p["h1"],
                  "description": p["description"], "url": canonical, "inLanguage": "en", "isAccessibleForFree": True,
                  "learningResourceType": p.get("lr_type", "lesson plan"),
                  "educationalLevel": p.get("edu_level", "K-12"),
                  "audience": {"@type": "EducationalAudience", "educationalRole": "teacher"},
                  "publisher": org(), "dateModified": p.get("modified", p["published"])}
            if p.get("lr_align"):
                lr["educationalAlignment"] = [{"@type": "AlignmentObject", "alignmentType": "teaches",
                    "educationalFramework": "NGSS", "targetName": c} for c in p["lr_align"]]
            parts.append(ld(lr))
        elif kind == "game":
            pub = org()
            parts.append(ld({"@context": "https://schema.org", "@graph": [
                {"@type": "WebPage", "@id": canonical + "#page", "url": canonical, "name": p["h1"] + " | " + SITE_NAME,
                 "description": p["description"], "inLanguage": "en",
                 "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE_URL},
                 "publisher": pub, "mainEntity": {"@id": canonical + "#game"}},
                {"@type": "VideoGame", "@id": canonical + "#game", "name": p.get("game_name", p["h1"]),
                 "url": canonical, "description": p["description"],
                 "genre": p.get("game_genre", "Educational game"), "gamePlatform": "Web browser",
                 "applicationCategory": "Game", "operatingSystem": "Any", "playMode": "SinglePlayer",
                 "isAccessibleForFree": True, "inLanguage": "en",
                 "teaches": p.get("teaches", p["description"]),
                 "author": org(False), "publisher": pub, "copyrightHolder": org(False), "copyrightYear": 2026}]}))
        elif kind == "games-hub":
            items = [{"@type": "ListItem", "position": i + 1, "url": it["url"], "name": it["name"]}
                     for i, it in enumerate(p.get("game_list", []))]
            parts.append(ld({"@context": "https://schema.org", "@type": "CollectionPage",
                             "@id": canonical + "#page", "url": canonical, "name": p["h1"],
                             "description": p["description"], "inLanguage": "en",
                             "publisher": org(),
                             "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE_URL},
                             "mainEntity": {"@type": "ItemList", "itemListElement": items}}))
        else:
            parts.append(ld({"@context": "https://schema.org", "@type": p.get("schema", "WebPage"), "name": p["h1"],
                             "description": p["description"], "url": canonical, "isPartOf": {"@type": "WebSite", "@id": SITE_URL + "#website", "name": SITE_NAME, "url": SITE_URL},
                             "publisher": org()}))
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL}]
        par = out.split("/")[0] + "/index.html"
        if "/" in out and out != par and par in by_out:
            crumbs.append({"@type": "ListItem", "position": 2, "name": by_out[par].get("crumb", by_out[par]["h1"]), "item": url_for(par)})
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": p.get("crumb", p["h1"]), "item": canonical})
        parts.append(ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}))
    if p.get("ld_items"):
        parts.append(ld({"@context": "https://schema.org", "@type": "ItemList", "name": p["h1"], "numberOfItems": len(p["ld_items"]),
                         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": it} for i, it in enumerate(p["ld_items"])]}))
    if p.get("faq"):
        parts.append(ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in p["faq"]]}))
    parts.append("</head><body>")
    parts.append(header(p.get("nav", ""), prefix))
    noads = kind == "learning" or p.get("noads")
    parts.append('<main>' if noads else '<!-- AD SLOT: top banner (reserved, no ad code) --><div class="ad-slot" data-slot="top" hidden></div><main>')
    # breadcrumb trail (visible)
    if out != "index.html" and not noindex:
        trail = f'<a href="{prefix}index.html">Home</a>'
        par = out.split("/")[0] + "/index.html"
        if "/" in out and out != par and par in by_out:
            trail += f' &rsaquo; <a href="{prefix}{par}">{esc(by_out[par].get("crumb", by_out[par]["h1"]))}</a>'
        trail += f' &rsaquo; <span>{esc(p.get("crumb", p["h1"]))}</span>'
        parts.append(f'<nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>')
    if out != "index.html":
        parts.append(f'<h1>{esc(p["h1"])}</h1>')
        if kind in ("article", "post") and not noindex:
            reviewed = p.get("modified", p["published"])
            if kind == "post":
                parts.append(f'<p class="meta">Published {nice_date(p["published"])}'
                             + (f' &middot; Updated {nice_date(p["modified"])}' if p.get("modified") and p["modified"] != p["published"] else "")
                             + f' &middot; Last reviewed {nice_date(reviewed)} &middot; By the {SITE_NAME} editorial team</p>')
            else:
                parts.append(f'<p class="meta">Last reviewed {nice_date(reviewed)} &middot; By the {SITE_NAME} editorial team</p>')
        if kind == "learning" and not noindex:
            parts.append(f'<p class="meta">Last reviewed {nice_date(p.get("modified", p["published"]))} &middot; Free, no sign up</p>')
        if p.get("lead"):
            parts.append(f'<p class="lead">{p["lead"]}</p>')
        note = figures_note(p)
        if note and "{{FIGURES_NOTE}}" not in body:
            parts.append(note)
        akey = AI_PAGES.get(out)
        if akey and not noindex and 'class="photo"' not in body and "{{POSTS}}" not in body:
            parts.append(ai_figure(akey, prefix))
    if "{{FIGURES_NOTE}}" in body:
        body = body.replace("{{FIGURES_NOTE}}", figures_note(p))
    if "{{POSTS}}" in body:
        posts = sorted([q for q in by_out.values() if q.get("kind") == "post"], key=lambda q: q["published"], reverse=True)
        li = "".join(f'<li class="card">' + (f'<a class="thumb" href="{q["out"][5:]}" tabindex="-1" aria-hidden="true">{ai_img(AI_PAGES[q["out"]], prefix)}</a>' if q["out"] in AI_PAGES else "") + f'<div><h2><a href="{q["out"][5:]}">{esc(q["h1"])}</a></h2><p class="meta">{nice_date(q["published"])}</p><p>{esc(q["description"])}</p></div></li>' for q in posts)
        body = body.replace("{{POSTS}}", f'<ul class="postlist">{li}</ul>')
    if "{{RELATED_MID}}" in body:
        body = body.replace("{{RELATED_MID}}", related_block(p.get("related", []), by_out, prefix, limit=4, heading="Related reading"))
    if out == "index.html":
        strip = "".join(
            f'<figure>{ai_img(k, prefix)}<figcaption>{esc(HOME_CAPS[k])}. {AI_NOTE} '
            f'<a href="{prefix}image-policy/">Image policy</a>.</figcaption></figure>'
            for k in HOME_STRIP)
        body = body + (f'<section class="gallery" aria-label="Elephants in the wild"><h2>Elephants up close</h2><div class="strip">{strip}</div></section>')
    parts.append(body)
    if p.get("faq"):
        qa = "".join(f'<details class="qa"><summary>{esc(q)}</summary><p>{a.replace("@/", prefix)}</p></details>' for q, a in p["faq"])
        parts.append(f'<section class="card" id="faq"><h2>{esc(p.get("faq_title", "Frequently asked questions"))}</h2>{qa}</section>')
    if p.get("related"):
        parts.append(related_block(p["related"], by_out, prefix, limit=4, heading="Keep exploring"))
    if p.get("sources"):
        src = "".join(f'<li><a href="{esc(u)}" rel="noopener">{esc(t)}</a></li>' for t, u in p["sources"])
        parts.append(f'<section class="sources"><h2>Sources</h2><ol>{src}</ol></section>')
    if kind in ("article", "post") and not noindex:
        parts.append(cite_box(p, canonical, prefix))
    if kind == "learning":
        parts.append(f'<p class="meta">Free for classroom use. Printed from {SITE_URL}{"" if out == "index.html" else out.replace("index.html", "")} &middot; {SITE_NAME}.</p>')
    parts.append('</main>' if noads else '<!-- AD SLOT: in-content (reserved, no ad code) --><div class="ad-slot" data-slot="content-bottom" hidden></div></main>')
    parts.append(footer(prefix))
    return "".join(parts)

def write_redirects():
    lines = [
        "# Generated by _build.py. Do not edit by hand.",
        "# A hash starts a comment in this file, so destinations have no fragment.",
    ]
    outs = []
    for r in REDIRECTS:
        if "#" in r["dest"]:
            raise SystemExit("redirect dest must not contain a hash: " + r["dest"])
        lines.append(f"{r['src']} {r['dest']} 301")
        out = r["src"].lstrip("/")
        outs.append(out)
        canonical = SITE_URL + r["dest"].lstrip("/")
        p = {"out": out, "title": r["h1"] + " | " + SITE_NAME, "description": r["blurb"], "h1": r["h1"]}
        depth = out.count("/")
        prefix = "../" * depth
        rel = prefix + r["link"].lstrip("/")
        htmltext = (head(p, canonical, prefix, noindex=True)
                    + f'<meta http-equiv="refresh" content="0; url={esc(rel)}">'
                    + "</head><body>" + header("", prefix) + "<main>"
                    + f"<h1>{esc(r['h1'])}</h1>"
                    + f'<p class="meta">By the {SITE_NAME} editorial team</p>'
                    + f"<p>{esc(r['blurb'])}</p>"
                    + f'<p><a href="{esc(rel)}">Continue to the updated page</a></p>'
                    + "</main>" + footer(prefix))
        dest_path = os.path.join(ROOT, out)
        parent = os.path.dirname(dest_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        open(dest_path, "w", encoding="utf-8").write(htmltext)
    open(os.path.join(ROOT, "_redirects"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return outs

def notfound():
    p = {"out": "404.html", "title": "Page Not Found | TuskWise", "description": "This page wandered off with the herd."}
    b = BASE_PATH
    return (head(p, "", "", noindex=True, absolute=True) + "</head><body>" + header("", "", absolute=True) +
            '<main><h1>This page wandered off with the herd</h1><p>We could not find that page. Try the '
            f'<a href="{b}">home page</a>, the <a href="{b}african-vs-asian-elephant.html">African vs Asian elephant comparison</a>, '
            f'the <a href="{b}faq.html">elephant FAQ</a> or the <a href="{b}blog/index.html">blog</a>.</p></main>' + footer("", absolute=True))

def main():
    pages = collect()
    by_out = {p["out"]: p for p in pages}
    os.makedirs(os.path.join(ROOT, "blog"), exist_ok=True)
    for sub in ("teachers", "research", "credits", "games", "image-policy"):
        os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    for p in pages:
        d = os.path.dirname(os.path.join(ROOT, p["out"]))
        if d:
            os.makedirs(d, exist_ok=True)
    for p in pages:
        htmltext = render(p, by_out)
        open(os.path.join(ROOT, p["out"]), "w", encoding="utf-8").write(htmltext)
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(notfound())
    # sitemap
    urls = []
    for p in pages:
        if p.get("noindex") or p.get("sitemap") is False:
            continue
        urls.append((url_for(p["out"]), p.get("modified", p.get("published", "2026-10-08"))))
    urls.append((SITE_URL + "llms.txt", max(u[1] for u in urls)))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    # robots
    bots = ["Mediapartners-Google", "Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "ClaudeBot",
            "Claude-SearchBot", "Claude-User", "Google-Extended", "Applebot", "Applebot-Extended", "DuckAssistBot", "Amazonbot", "anthropic-ai", "CCBot", "Bytespider", "Meta-ExternalAgent", "cohere-ai"]
    rb = "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE_URL}sitemap.xml\n"
    open(os.path.join(ROOT, "robots.txt"), "w").write(rb)
    # ads.txt only. Do not inject the AdSense script; the publisher line is the prep step.
    open(os.path.join(ROOT, "ads.txt"), "w").write("")  # AdSense detached 21 Nov 2026 until the account is approved (see seo-central/site-seo-rules.md). Do not re-add.
    # llms.txt
    groups = {"guides": [], "tools": [], "classroom": [], "blog": [], "optional": []}
    for p in pages:
        g = p.get("llms")
        if g:
            groups[g].append(p)
    def line(p):
        s = f"- [{p.get('short', p['h1'])}]({url_for(p['out'])}): {p.get('llms_desc', p['description'])}"
        if p.get("anchors"):
            s += "\n  - Sections: " + ", ".join(f"[{t}]({url_for(p['out'])}#{a})" for t, a in p["anchors"])
        return s
    lt = [f"# {SITE_NAME}", "",
          f"> {SITE_NAME} is a free, original educational website about elephants: the African savanna elephant, the African forest elephant and the Asian elephant. It covers how to tell the species apart, anatomy, family life and behavior, intelligence and memory research, habitats and diet, conservation status and population estimates, and how to see elephants ethically in the wild. Every page cites reputable sources such as the IUCN, WWF, accredited zoos and peer reviewed studies.",
          "", "The content is general education. Population figures are the latest published estimates. Each figure names its report year, and pages that state a population or a Red List category also show the date those figures were checked.", ""]
    for g, title in (("tools", "Tools"), ("guides", "Guides"), ("classroom", "Classroom"), ("blog", "Blog"), ("optional", "Optional")):
        if groups[g]:
            lt.append(f"## {title}")
            lt += [line(p) for p in groups[g]]
            lt.append("")
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(lt))
    open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    host = urlparse(SITE_URL).hostname or ""
    cname = os.path.join(ROOT, "CNAME")
    if host.endswith("github.io"):
        if os.path.exists(cname): os.remove(cname)
    else:
        open(cname, "w").write(host + "\n")
    redirect_outs = write_redirects()
    # dash check on generated user facing text
    bad = []
    for f in [p["out"] for p in pages] + redirect_outs + ["404.html", "llms.txt"]:
        t = open(os.path.join(ROOT, f), encoding="utf-8").read()
        if "\u2014" in t or "\u2013" in t:
            bad.append(f)
    css_path = os.path.join(ROOT, "style.css")
    css = open(css_path, encoding="utf-8").read()
    marker = "/* PRINT */"
    # .onlyprint hidden on screen via the print block below
    base = css.split(marker)[0].rstrip() + "\n"
    printcss = """/* PRINT */
@media print{
body{background:#fff;color:#000}
header,.menu,nav,.crumbs,.jump,.ad-slot,.related,.prints,footer .contact-us,.flinks,form.contact,.noprint{display:none!important}
main{max-width:none;padding:0}
h1,h2,h3{color:#000}
a{color:#000;text-decoration:none}
.card,.tile,.postlist li,.tablewrap,.callout{background:#fff;box-shadow:none;border:1px solid #000;border-radius:0}
.hero{background:#fff;box-shadow:none}
figure.photo img,.hero-photo{box-shadow:none;border-radius:0}
.answer-key{display:block!important;break-before:page}
.onlyprint{display:inline}
table,th,td{border:1px solid #000}
footer{background:#fff;color:#000;border-radius:0}
.answer-key{border:2px solid #000}
.sheet h2::before{display:none}
}
"""
    open(css_path, "w", encoding="utf-8").write(base + printcss)
    missing = [out for out in REQUIRE_FIGURES if not by_out.get(out, {}).get("figures_checked")]
    if missing:
        raise SystemExit("figures_checked missing on: " + ", ".join(missing))
    # Lock the review clock: a check dated 19 Nov 2026 is due 19 May 2027, and a 2020 check is already stale.
    sample = figures_note({"figures_checked": "2026-11-19"}, today=datetime.date(2026, 12, 6))
    if "19 November 2026" not in sample or "19 May 2027" not in sample or "Past review date" in sample:
        raise SystemExit("figures note schedule failed: " + sample)
    stale = figures_note({"figures_checked": "2020-01-01"}, today=datetime.date(2026, 12, 6))
    if "Past review date" not in stale:
        raise SystemExit("stale figures label failed")
    review_lines = ["Population and status review", "Interval: six calendar months.",
                    "A new live Red List lookup was not done for this build. figures_checked stays at the last recorded check.",
                    "Update figures_checked only after the cited Red List entries and status reports are opened again.", ""]
    for out in REQUIRE_FIGURES:
        checked = by_out[out]["figures_checked"]
        due = add_months(datetime.date.fromisoformat(checked), FIGURES_REVIEW_MONTHS)
        state = "past review date" if datetime.date.today() > due else "current"
        review_lines.append(f"{out}: checked {checked}, due {due.isoformat()}, {state}")
    archive = os.path.join(ROOT, "_archive")
    os.makedirs(archive, exist_ok=True)
    open(os.path.join(archive, "status-review.txt"), "w", encoding="utf-8").write("\n".join(review_lines) + "\n")
    if bad:
        raise SystemExit("em/en dash found in: " + ", ".join(bad))
    # JSON-LD parse check
    for f in [p["out"] for p in pages]:
        t = open(os.path.join(ROOT, f), encoding="utf-8").read()
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            json.loads(m.group(1))
    print(f"built {len(pages)} pages + 404, sitemap {len(urls)} urls, base {SITE_URL}")

if __name__ == "__main__":
    main()
