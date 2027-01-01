#!/usr/bin/env python3
"""Static site builder for SnoutsWise.

Run:  python3 _build.py
Outputs plain HTML at the repo root (GitHub Pages, deploy from branch main /).

SWITCHING TO A CUSTOM DOMAIN: change SITE_URL below (one line), add a CNAME file
containing the bare domain, rebuild, commit, push. All internal links are relative.
"""
import json, math, os, re, html, datetime
import _photos, _aiimg, _hold_check, _legal_holds

SITE_URL = "https://snoutswise.com/"   # <- the ONE line that sets the base URL (was https://joshuaofisrael.github.io/snoutswise/ before the domain)
SITE_NAME = "SnoutsWise"
LEGAL_NAME = "Joshua Israel Ventures LLC"
CONTACT_EMAIL = "joshuaofisrael@gmail.com"
GSC_TOKEN = "gtxJlcQd6hl6x20ZXICq7jrsH6cutKkniTG-J_7hrZM"          # Google Search Console HTML tag token (content="..."); empty = no tag
# IDs kept intact while LEGAL_HOLD_NONESSENTIAL_TRACKING gates them off (animal-site COPPA hold).
CF_BEACON_TOKEN_ID = "08276d2c8a2b42c9a5a0c936cc20ca7b"    # Cloudflare Web Analytics beacon token; empty = no beacon. NOTE: update privacy.html before enabling.
INDEXNOW_KEY = "f82447b1414b64e38975376b34f684d7"
GA4_ID_STORED = "G-GRC8LBNEX4"   # GA4 measurement ID; gtag.js loads only after Accept when tracking is enabled
CF_BEACON_TOKEN = "" if _legal_holds.LEGAL_HOLD_NONESSENTIAL_TRACKING else CF_BEACON_TOKEN_ID
GA4_ID = "" if _legal_holds.LEGAL_HOLD_NONESSENTIAL_TRACKING else GA4_ID_STORED
TODAY = "2026-10-08"
OG_IMAGE = "og-image.png"

ROOT = os.path.dirname(os.path.abspath(__file__))

NAV = [("index.html", "Home"), ("breeds.html", "Breeds"), ("care.html", "Care"), ("health.html", "Health"),
       ("training.html", "Training"), ("behavior.html", "Behavior"), ("can-dogs-eat.html", "Can My Dog Eat This?"),
       ("dog-age-calculator.html", "Age Calculator"), ("games/", "Games"), ("blog/", "Blog"), ("faq.html", "FAQ"), ("glossary.html", "Glossary")]

# Logo: electric blue paw on a laser lemon badge with a tangerine ring (neon theme, 9 Oct 2026)
PAW = ('<ellipse cx="32" cy="41" rx="12" ry="10" fill="#2A2BD1"/><ellipse cx="17" cy="29" rx="5" ry="6.5" fill="#2A2BD1"/>'
       '<ellipse cx="26.5" cy="19.5" rx="5" ry="6.5" fill="#2A2BD1"/><ellipse cx="37.5" cy="19.5" rx="5" ry="6.5" fill="#2A2BD1"/>'
       '<ellipse cx="47" cy="29" rx="5" ry="6.5" fill="#2A2BD1"/><ellipse cx="28" cy="38" rx="3" ry="2" fill="#FF8A1F"/>')
LOGO = ('<svg role="img" width="40" height="40" viewBox="0 0 64 64" aria-labelledby="logo-t"><title id="logo-t">SnoutsWise logo</title>'
        '<circle cx="32" cy="32" r="29" fill="#FFE600" stroke="#FF8A1F" stroke-width="5"/>' + PAW + '</svg>')
# Small decorative doodles (inline SVG, aria-hidden)
DOODLE_PAWS = ('<svg class="doodle" aria-hidden="true" focusable="false" viewBox="0 0 72 72">'
               '<g fill="#FF8A1F" transform="rotate(-18 20 50) translate(6 34) scale(.42)"><ellipse cx="32" cy="41" rx="12" ry="10"/><ellipse cx="17" cy="29" rx="5" ry="6.5"/><ellipse cx="26.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="37.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="47" cy="29" rx="5" ry="6.5"/></g>'
               '<g fill="#2F4BEB" transform="rotate(14 48 22) translate(34 2) scale(.48)"><ellipse cx="32" cy="41" rx="12" ry="10"/><ellipse cx="17" cy="29" rx="5" ry="6.5"/><ellipse cx="26.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="37.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="47" cy="29" rx="5" ry="6.5"/></g></svg>')
DOODLE_BONE = ('<svg class="doodle" aria-hidden="true" focusable="false" viewBox="0 0 120 28">'
               '<g fill="#FF8A1F"><circle cx="8" cy="9" r="6"/><circle cx="8" cy="19" r="6"/><circle cx="44" cy="9" r="6"/><circle cx="44" cy="19" r="6"/><rect x="8" y="9" width="36" height="10" rx="5"/></g>'
               '<g fill="#2F4BEB" transform="translate(66 3) scale(.36)"><ellipse cx="32" cy="41" rx="12" ry="10"/><ellipse cx="17" cy="29" rx="5" ry="6.5"/><ellipse cx="26.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="37.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="47" cy="29" rx="5" ry="6.5"/></g>'
               '<g fill="#FF8A1F" transform="translate(92 3) scale(.36)"><ellipse cx="32" cy="41" rx="12" ry="10"/><ellipse cx="17" cy="29" rx="5" ry="6.5"/><ellipse cx="26.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="37.5" cy="19.5" rx="5" ry="6.5"/><ellipse cx="47" cy="29" rx="5" ry="6.5"/></g></svg>')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Nunito:wght@400;700&display=swap">')

# SnoutsWise is the publisher in metadata; the LLC is named on legal pages only.
BRAND = {"@type": "Brand", "name": SITE_NAME, "url": SITE_URL, "logo": SITE_URL + "logo.png"}
ORG = {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL,
       "email": CONTACT_EMAIL, "logo": SITE_URL + "logo.png"}  # no sameAs: no verified SnoutsWise social profiles exist yet (26 Oct 2026); brand only in metadata (owner rule 23 Oct 2026); LLC named on legal pages only

# Byline author is the brand editorial team, never an invented person (NamedScan fix 26 Oct 2026)
EDITORIAL = {"@type": "Organization", "name": SITE_NAME + " Editorial Team", "url": SITE_URL + "about.html",
             "parentOrganization": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL}}

VET_PAGES = {"blog/dog-ate-chocolate.html", "blog/dog-vaccine-schedule.html", "blog/is-my-dog-overweight.html",
             "blog/why-do-dogs-eat-grass.html", "blog/dog-dementia-brain-study.html", "blog/puppy-socialization-window.html",
             "blog/why-do-dogs-circle-before-lying-down.html",
             "health.html", "care.html", "can-dogs-eat.html", "how-much-to-feed-a-dog.html"}
# Numbers checked on the official sites 24 Oct 2026 (aspca.org/pet-care/animal-poison-control, petpoisonhelpline.com)
VET_BLOCK = ('<aside class="card vetcall" id="vet-help"><h2>When to get veterinary help</h2>'
             '<p><b>Call your vet or an emergency vet right away</b> if your dog may have eaten something toxic, has trouble breathing, collapses, has a seizure, is bleeding heavily, has a swollen or hard belly, keeps vomiting, or seems in severe pain. Call your vet for any change that worries you.</p>'
             '<p><b>Poison help in the US, 24 hours:</b> ASPCA Animal Poison Control Center <a href="tel:+18884264435">(888) 426&#8209;4435</a>; Pet Poison Helpline <a href="tel:+18557647661">(855) 764&#8209;7661</a>. A consultation fee may apply.</p>'
             '<p><b>In the UK and elsewhere:</b> call your nearest vet or emergency vet.</p>'
             '<p class="gnote">SnoutsWise is educational and is not a substitute for professional veterinary advice.</p></aside>')

# Consent Mode v2 defaults (28 Oct 2026). EEA, UK and CH: all four signals denied until Google's consent message (ads)
# or our analytics banner updates them. Everyone: analytics_storage denied until the banner is accepted.
EEA_UK_CH = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL",
             "PL", "PT", "RO", "SK", "SI", "ES", "SE", "IS", "LI", "NO", "GB", "CH"]
# When tracking is held off (animal site), omit gtag/Consent Mode head and do not fetch gtag.js / ads / beacon.
if GA4_ID:
    CONSENT_HEAD = ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
                    'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied",region:%s,wait_for_update:500});'
                    'gtag("consent","default",{analytics_storage:"denied"});window.swGA="%s";</script>' % (json.dumps(EEA_UK_CH, separators=(",", ":")), GA4_ID))
else:
    CONSENT_HEAD = ('<!-- LEGAL_HOLD_NONESSENTIAL_TRACKING: GA4 id %s and CF beacon id retained in _build.py; '
                    'no gtag/ads/beacon scripts are loaded sitewide. -->' % GA4_ID_STORED)

# Analytics banner (same behaviour as the SnakeWise banner; /workspace/ga-test.py checks it). gtag.js loads only after Accept.
CONSENT_JS = """(function(){var K='mtm-analytics-consent',G='GA4_ID',d=document,L=false;
function load(){if(L)return;L=true;gtag('consent','update',{analytics_storage:'granted'});var s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+G;d.head.appendChild(s);gtag('js',new Date());gtag('config',G,{send_page_view:true,page_location:location.origin+location.pathname});}
function get(){try{return localStorage.getItem(K)}catch(e){return null}}
function set(v){try{localStorage.setItem(K,v)}catch(e){}}
function close(){var b=d.getElementById('mtm-consent');if(b)b.remove();}
function show(){if(d.getElementById('mtm-consent'))return;var b=d.createElement('div');b.id='mtm-consent';b.setAttribute('role','dialog');b.setAttribute('aria-label','Analytics consent');
b.style.cssText='position:fixed;left:8px;right:8px;bottom:8px;z-index:9999;max-width:560px;margin:0 auto;background:#2A2BD1;color:#fff;padding:10px 12px;border-radius:10px;font:15px/1.4 Nunito,system-ui,sans-serif;box-shadow:0 2px 12px rgba(0,0,0,.3)';
b.innerHTML='May we use Google Analytics cookies to see how SnoutsWise is used? <a href="/privacy.html#analytics" style="color:#FFE600">Details</a> <span style="white-space:nowrap"><button class="acc" type="button" style="margin-left:6px;padding:4px 12px;border-radius:6px;border:0;background:#FFE600;color:#111;font-weight:700">Accept</button> <button class="rej" type="button" style="padding:4px 12px;border-radius:6px;border:1px solid #fff;background:transparent;color:#fff">Decline</button></span>';
b.querySelector('.acc').onclick=function(){set('granted');close();load();};
b.querySelector('.rej').onclick=function(){set('denied');close();gtag('consent','update',{analytics_storage:'denied'});var x=d.cookie.split(';');for(var i=0;i<x.length;i++){var n=x[i].split('=')[0].trim();if(n.indexOf('_ga')===0){d.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/;domain=.'+location.hostname.replace(/^www\\./,'');d.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/';}}};
d.body.appendChild(b);}
d.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-consent-open]');if(t){e.preventDefault();try{localStorage.removeItem(K)}catch(x){}show();}});
if(navigator.globalPrivacyControl){set('denied');return;}
var c=get();if(c==='granted')load();else if(c!=='denied')show();})();
"""

PAGES = []      # filled by _content.py: dicts
SITEMAP = []    # (url, lastmod)
HELD = []       # (path, draft, findings) pulled by the legal hold gate


def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def nice_date(d):
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")


def page(path, title, desc, body, *, h1=None, lead=None, kind="article", faq=None, sources=None,
         related=None, crumbs=None, published=TODAY, updated=TODAY, nav=None, index=True, extra_head="",
         headline=None, script="", abs_links=False):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, h1=h1, lead=lead, kind=kind, faq=faq or [],
                      sources=sources or [], related=related or [], crumbs=crumbs, published=published,
                      updated=updated, nav=nav or path, index=index, extra_head=extra_head,
                      headline=headline or h1 or title, script=script, abs_links=abs_links))


def url_of(path):
    if path == "index.html":
        return SITE_URL
    if path.endswith("index.html"):
        return SITE_URL + path[:-len("index.html")]
    return SITE_URL + path


def thumb_for(path, R):
    """Hero thumbnail for a related page, licensed photo or labelled AI image. Empty if neither exists."""
    if path.endswith("/"):
        cands = [path + "index.html", path]
    elif path.endswith(".html"):
        cands = [path]
    else:
        cands = [path + "/index.html", path + ".html", path]
    for c in cands:
        t = _photos.thumb(c, R, 160, 90) or _aiimg.thumb(c, R, 160, 90)
        if t:
            return t
    return ""


def split_reads(related, R, current):
    """Up to 4 image-backed next reads, then any remaining related links as plain text."""
    cur = current.split("#")[0]
    cards, used, seen = [], set(), set()
    for u, n in related:
        base = u.split("#")[0]
        if base == cur:
            used.add(u)
            continue
        img = thumb_for(base, R)
        if img and base not in seen and len(cards) < 4:
            cards.append((u, n, img))
            seen.add(base)
            used.add(u)
    more = [(u, n) for u, n in related if u not in used]
    return cards, more


def reads_html(cards, R, heading):
    items = "".join(
        '<li><a href="%s%s">%s<span>%s</span></a></li>' % (R, u, img, esc(n))
        for u, n, img in cards)
    return '<aside class="nextreads"><h2>%s</h2><ul>%s</ul></aside>' % (esc(heading), items)


def insert_mid(body, block):
    """Place a next-read block after the second section, or after the first block if the page has no headings."""
    if not block:
        return body
    positions, start = [], 0
    while True:
        h = body.find("</h2>", start)
        if h < 0:
            break
        positions.append(h)
        start = h + 5
    if positions:
        h = positions[1] if len(positions) > 1 else positions[0]
        rest = body[h + 5:]
        best = None
        for tag in ("</p>", "</ul>", "</ol>", "</div>", "</table>"):
            j = rest.find(tag)
            if j >= 0 and (best is None or j < best[0]):
                best = (j, len(tag))
        if best:
            cut = h + 5 + best[0] + best[1]
            return body[:cut] + "\n" + block + body[cut:]
        return body[:h + 5] + "\n" + block + body[h + 5:]
    for tag in ("</p>", "</ul>", "</ol>", "</div>", "</dl>", "</table>"):
        j = body.find(tag)
        if j >= 0:
            cut = j + len(tag)
            return body[:cut] + "\n" + block + body[cut:]
    return body + "\n" + block


def render(p):
    depth = p["path"].count("/")
    R = SITE_URL if p["abs_links"] else "../" * depth
    canon = url_of(p["path"])
    graphs = []
    if p["path"] == "index.html":
        graphs.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL,
                       "publisher": ORG})
        graphs.append(dict({"@context": "https://schema.org"}, **ORG))
    elif p["kind"] in ("article", "post"):
        graphs.append({"@context": "https://schema.org", "@type": "BlogPosting" if p["kind"] == "post" else "Article",
                       "headline": strip_tags(p["headline"])[:110], "description": p["desc"],
                       "author": EDITORIAL,
                       "publisher": ORG, "datePublished": p["published"], "dateModified": p["updated"],
                       "image": SITE_URL + ("img/" + _aiimg.src(p["path"]) if _aiimg.has(p["path"]) else OG_IMAGE), "mainEntityOfPage": canon, "inLanguage": "en"})
    elif p["kind"] == "webpage":
        graphs.append({"@context": "https://schema.org", "@type": "WebPage", "name": strip_tags(p["headline"]),
                       "url": canon, "description": p["desc"], "publisher": ORG})
    if p["crumbs"]:
        items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": url_of(u)} for i, (u, n) in enumerate(p["crumbs"])]
        graphs.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if p["faq"]:
        graphs.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a.replace("{R}", R))}}
            for q, a in p["faq"]]})
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False) for g in graphs)
    for g in graphs:
        json.loads(json.dumps(g))

    nav = "".join('<a href="%s%s"%s>%s</a>' % (R, u, ' aria-current="page"' if (p["nav"] == u or (u.endswith("/") and p["nav"].startswith(u))) else "", esc(n)) for u, n in NAV)
    head = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + CONSENT_HEAD]
    if GSC_TOKEN and p["path"] == "index.html":
        head.append('<meta name="google-site-verification" content="%s">' % GSC_TOKEN)
    head.append('')
    head.append('<title>%s</title><meta name="author" content="SnoutsWise"><meta name="description" content="%s">' % (esc(p["title"]), esc(p["desc"])))
    if p["index"]:
        head.append('<link rel="canonical" href="%s">' % canon)
    else:
        head.append('<meta name="robots" content="noindex">')
    head.append(FONTS + '<meta name="theme-color" content="#FFE600"><link rel="stylesheet" href="%sstyle.css"><link rel="icon" href="%sfavicon.svg" type="image/svg+xml">' % (R, R))
    head.append('<meta property="og:type" content="%s"><meta property="og:site_name" content="%s"><meta property="og:title" content="%s">'
                '<meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s%s">%s'
                '<meta name="twitter:card" content="summary_large_image">' % ("article" if p["kind"] in ("article", "post") else "website",
                SITE_NAME, esc(p["title"]), esc(p["desc"]), canon, SITE_URL,
                ("img/" + _aiimg.src(p["path"])) if _aiimg.has(p["path"]) else OG_IMAGE,
                ('<meta property="og:image:width" content="%d"><meta property="og:image:height" content="%d">' % (_aiimg.W, _aiimg.H)) if _aiimg.has(p["path"]) else ""))
    head.append(ld + p["extra_head"] + "</head><body>")
    out = ["".join(head)]
    out.append('<a class="skip" href="#main">Skip to content</a><header><a class="brand" href="%sindex.html">%s<span>%s</span></a>'
               '<button class="menu" aria-label="Menu" onclick="document.body.classList.toggle(\'open\')">&#9776;</button><nav aria-label="Main">%s</nav></header>' % (R, LOGO, SITE_NAME, nav))
    out.append('<main id="main">')
    if p["crumbs"]:
        out.append('<nav class="crumbs" aria-label="Breadcrumb">' + " &rsaquo; ".join(
            ('<a href="%s%s">%s</a>' % (R, u, esc(n)) if i < len(p["crumbs"]) - 1 else '<span>%s</span>' % esc(n))
            for i, (u, n) in enumerate(p["crumbs"])) + "</nav>")
    if p["h1"]:
        out.append("<h1>%s</h1>" % p["h1"])
    if p["kind"] in ("article", "post"):
        meta = "Last reviewed %s" % nice_date(p["updated"])
        if p["kind"] == "post":
            meta = "Published %s &middot; %s" % (nice_date(p["published"]), meta)
        out.append('<p class="meta byline">%s &middot; By <a href="%sabout.html" rel="author">%s Editorial Team</a> &middot; <a href="%seditorial/">Editorial policy</a></p>' % (meta, R, SITE_NAME, R))
    if p["lead"]:
        out.append('<p class="lead">%s</p>' % p["lead"])
    body = p["body"]
    if '<section class="hero">' in body:
        body = body.replace('<section class="hero">', '<section class="hero">' + DOODLE_PAWS + _photos.figure(p["path"], R, eager=True), 1)
    elif p["lead"] or p["h1"]:
        out.append(_photos.figure(p["path"], R) or _aiimg.figure(p["path"], R))
    reads, more = ([], [])
    if p["kind"] in ("article", "post") and p["related"]:
        reads, more = split_reads(p["related"], R, p["path"])
        if len(reads) >= 3:
            body = insert_mid(body, reads_html(reads[:3] if len(reads) > 3 else reads, R, "Read next"))
    out.append(body)
    if p["faq"]:
        out.append('<section class="card" id="faq"><h2>Frequently asked questions</h2>' + "".join(
            "<h3>%s</h3><p>%s</p>" % (q, a) for q, a in p["faq"]) + "</section>")
    if len(reads) >= 3:
        out.append(reads_html(reads, R, "Keep reading"))
    text_related = more if len(reads) >= 3 else (p["related"] or [])
    if text_related:
        out.append('<aside class="card related"><h2>%s</h2><ul>' % ("More on this site" if len(reads) >= 3 else "Keep exploring") + "".join(
            '<li><a href="{R}%s">%s</a></li>' % (u, esc(n)) for u, n in text_related) + "</ul></aside>")
    if p["path"] in VET_PAGES:
        out.append(VET_BLOCK)
    if p["sources"]:
        out.append('<section class="sources"><h2>Sources</h2><ol>' + "".join(
            '<li><a href="%s" rel="noopener">%s</a>, %s</li>' % (esc(u), esc(t), esc(pub)) for t, pub, u in p["sources"]) + "</ol></section>")
    if p["kind"] in ("article", "post"):
        d = datetime.date.fromisoformat(p["updated"])
        t = esc(p["headline"]) if p["kind"] == "post" else esc(p["h1"] or p["headline"])
        u = url_of(p["path"])
        out.append('<aside class="card cite" id="cite"><h2>Cite this page</h2>'
                   '<p><b>APA:</b> %s. (%d, %s %d). <i>%s</i>. %s. %s</p>'
                   '<p><b>MLA:</b> &ldquo;%s.&rdquo; <i>%s</i>, %s, %d %s %d, %s.</p>'
                   '<p><b>Chicago:</b> %s. &ldquo;%s.&rdquo; %s. Last modified %s %d, %d. %s.</p>'
                   '<p class="gnote">Add the date you accessed the page if your teacher or style guide asks for it.</p></aside>' % (
                       SITE_NAME, d.year, d.strftime("%B"), d.day, t, SITE_NAME, u,
                       t, SITE_NAME, SITE_NAME, d.day, (d.strftime("%b") + "." if d.month not in (5, 6, 7) else d.strftime("%B")) if d.month != 9 else "Sept.", d.year, u.replace("https://", ""),
                       SITE_NAME, t, SITE_NAME, d.strftime("%B"), d.day, d.year, u))
    if p["kind"] in ("article", "post") and p["path"] not in ("about.html",):
        out.append('<p class="note">General education only, not veterinary advice. If you are worried about your dog, contact your vet; in an emergency, contact an emergency vet straight away.</p>')
    out.append("</main>")
    out.append('<footer>' + DOODLE_BONE + '<section class="contact-us" aria-labelledby="cu"><h2 id="cu">Contact us</h2><p>Email <a href="mailto:%s">%s</a> or use our <a href="%scontact.html">contact form</a>.</p></section>'
               '<p class="flinks"><a href="%sterms.html">Terms</a> &middot; <a href="%sprivacy.html">Privacy</a> &middot; <a href="%sdisclaimer.html">Disclaimer</a> &middot; <a href="%scontact.html">Contact</a> &middot; <a href="%scredits/">Photo credits</a> &middot; <a href="%simage-policy/">Image policy</a> &middot; %s<a href="%seditorial/">Editorial policy</a> &middot; <a href="%sabout.html">About</a> &middot; <a href="%sblog/">Blog</a> &middot; <a href="%ssitemap.xml">Sitemap</a> &middot; %s</p>'
               '<p>%s: original educational content about dogs. All text and illustrations are original. Not a substitute for advice from your vet.</p>'
               '</footer>' % (CONTACT_EMAIL, CONTACT_EMAIL, R, R, R, R, R, R, R, ("" if os.environ.get("SW_NO_EDU") else '<a href="%steachers/">Teachers</a> &middot; <a href="%sresearch/">Research</a> &middot; ' % (R, R)), R, R, R, R,
                              ('<a href="%sprivacy.html#analytics">Cookie settings</a>' % R) if not GA4_ID else ('<a href="%sprivacy.html#analytics" data-consent-open>Cookie settings</a>' % R),
                              SITE_NAME))
    if p["script"]:
        out.append("<script>%s</script>" % p["script"])
    if CF_BEACON_TOKEN:
        out.append("<!-- Cloudflare Web Analytics --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"%s\"}'></script><!-- End Cloudflare Web Analytics -->" % CF_BEACON_TOKEN)
    if GA4_ID:
        out.append('<script defer src="%sconsent.js"></script>' % R)
    out.append("</body></html>\n")
    doc = "\n".join(out).replace("{R}", R).replace("SITE_URL_PLACEHOLDER", SITE_URL)
    if "\u2014" in doc or "\u2013" in doc:
        raise SystemExit("dash found in %s" % p["path"])
    dest = os.path.join(ROOT, p["path"])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(doc)
    # Legal hold gate (RULE.md 27 Oct 2026): a flagged page is pulled from the site and saved as a HOLD_REVIEW draft.
    bad, findings = _hold_check.blocked(dest)
    if bad:
        d, _ = _hold_check.hold(dest, strip_tags(p["title"]), findings)
        HELD.append((p["path"], d, findings))
        return
    if p["index"]:
        SITEMAP.append((canon, p["updated"]))


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(text)


def extras():
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (u, d) for u, d in SITEMAP + [(SITE_URL + "llms.txt", max([d for _, d in SITEMAP] or [TODAY]))]) + "</urlset>\n")
    bots = ["CCBot", "anthropic-ai", "Bytespider", "Meta-ExternalAgent", "cohere-ai", "Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "ClaudeBot",
            "Claude-SearchBot", "Claude-User", "Google-Extended", "Applebot", "Applebot-Extended", "DuckAssistBot", "Amazonbot"]
    # robots.txt is served at the custom domain root (https://snoutswise.com/robots.txt).
    write("robots.txt", "User-agent: *\nAllow: /\n\n" + "".join("User-agent: %s\nAllow: /\n\n" % b for b in bots) + "Sitemap: %ssitemap.xml\n" % SITE_URL)
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    write("indexnow.sh", """#!/usr/bin/env bash
# Ping IndexNow for https://snoutswise.com (host + keyLocation derived from SITE_URL). Usage: ./indexnow.sh URL [URL...]   (no args = every URL in the live sitemap)\n# Rule: after every publish/update, add URLs to the sitemap (rebuild), push, wait for Pages, then ping the changed https://snoutswise.com/ URLs.
# Reads SITE_URL and INDEXNOW_KEY from _build.py so a domain switch needs no edit here.
cd "$(dirname "$0")"
SITE=$(python3 -c 'import re;print(re.search(r"^SITE_URL = \\"([^\\"]+)",open("_build.py").read(),re.M).group(1))')
KEY=$(python3 -c 'import re;print(re.search(r"^INDEXNOW_KEY = \\"([^\\"]+)",open("_build.py").read(),re.M).group(1))')
HOST=$(python3 -c "from urllib.parse import urlparse;print(urlparse('$SITE').netloc)")
if [ $# -eq 0 ]; then set -- $(curl -s "${SITE}sitemap.xml" | grep -o '<loc>[^<]*' | sed 's/<loc>//'); fi
LIST=$(printf '%s\\n' "$@" | python3 -c 'import sys,json;print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')
curl -s -o /tmp/indexnow.out -w "IndexNow HTTP %{http_code} ($# URLs)\\n" -X POST https://api.indexnow.org/indexnow \\
  -H 'Content-Type: application/json; charset=utf-8' \\
  -d "{\\"host\\":\\"$HOST\\",\\"key\\":\\"$KEY\\",\\"keyLocation\\":\\"${SITE}${KEY}.txt\\",\\"urlList\\":$LIST}"
cat /tmp/indexnow.out; echo
""")
    os.chmod(os.path.join(ROOT, "indexnow.sh"), 0o755)
    if GA4_ID:
        write("consent.js", CONSENT_JS.replace("GA4_ID", GA4_ID))
    else:
        # Keep URL alive but inert while LEGAL_HOLD_NONESSENTIAL_TRACKING is on (do not 404; do not load gtag).
        write("consent.js",
              "/* LEGAL_HOLD_NONESSENTIAL_TRACKING: GA4 id %s retained in _build.py; "
              "this stub loads no analytics, ads, or third-party trackers. */\n" % GA4_ID_STORED)


if __name__ == "__main__":
    import _content
    _content.register(page)
    import _games
    _games.register(page, ORG, SITE_URL, _content.FOODS, _content.S)
    if not os.environ.get("SW_NO_EDU"):
        import _edu
        _edu.register(page, ORG, SITE_URL, _content.S)
    _photos.register(page, [p["path"] for p in PAGES])
    for p in PAGES:
        render(p)
    extras()
    import _llms
    write("llms.txt", _llms.text(SITE_URL, SITE_NAME, LEGAL_NAME))
    print("built %d pages, %d sitemap urls" % (len(PAGES), len(SITEMAP) + 1))
    if HELD:
        for path, d, f in HELD:
            print("HOLD_REVIEW %s -> %s : %s" % (path, d, "; ".join("rule %d %r" % (n, x) for n, x, _ in f)))
        raise SystemExit(3)  # stop: do not commit or push until held pages are fixed, cleared or approved
