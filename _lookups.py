"""Lookup pages for the SnoutsWise rebrand: one structured page per entity.

Breed tables use only AKC PageMap <Attribute> fields that contain values
(height, weight, life_expectancy, akc_breed_popularity). The empty group
Attribute is not invented; group is shown only when our existing AKC-sourced
breeds hub already names that breed as a group example.

Food pages reuse the FOODS table (ASPCA / AKC / Merck / Cornell) with a vet
disclaimer. Dog-years pages use Wang et al. 2020 only.
"""
from __future__ import annotations

import json
import math
import os
import re

import _content

ROOT = os.path.dirname(os.path.abspath(__file__))
REVIEWED = "2026-12-31"

# Thin, time-bound study posts → evergreen lookups / hubs (Cloudflare Pages 301s).
# Ranking evergreen articles keep their URLs.
THIN_REDIRECTS = [
    # from_path (no leading slash), to_path, reason
    ("blog/big-dogs-age-faster-dna-study.html", "dog-age-calculator.html",
     "Thin news post; aging lookup lives on the dog-years / age calculator pages"),
    ("blog/dogs-bouba-kiki-effect-study.html", "behavior.html",
     "Thin news post; behavior hub covers communication research"),
    ("blog/dog-dementia-brain-study.html", "health.html",
     "Thin news post; health hub covers senior dog care"),
]

# Also redirect extensionless paths Cloudflare / crawlers may request.
def redirect_rules():
    rules = []
    for src, dest, _ in THIN_REDIRECTS:
        rules.append((src, dest))
        if src.endswith(".html"):
            rules.append((src[:-5], dest))
    return rules


def _load_breeds():
    path = os.path.join(ROOT, "_breeds_data.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _food_slug(food):
    return _content.slug(food)


def _esc_attr_val(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def breed_pages(page):
    breeds = _load_breeds()
    # Hub index rows
    index_rows = []
    for b in breeds:
        index_rows.append(
            "<tr><td><a href=\"{R}breeds/%s.html\">%s</a></td><td>%s</td><td>%s</td><td>%s</td></tr>"
            % (b["slug"], b["name"], b["height"], b["weight"], b["life_expectancy"])
        )

    for b in breeds:
        rows = [
            ("Height (AKC Attribute)", b["height"]),
            ("Weight (AKC Attribute)", b["weight"]),
            ("Life expectancy (AKC Attribute)", b["life_expectancy"]),
            ("AKC breed popularity (AKC Attribute)", b["popularity"]),
        ]
        if b.get("group"):
            rows.append(("AKC group (from our breeds hub examples)", b["group"]))
        table = "".join("<tr><th scope=\"row\">%s</th><td>%s</td></tr>" % (k, v) for k, v in rows)
        body = """
<p class="note" style="font-style:normal">Figures below are transcribed from the AKC breed page PageMap
<code>&lt;Attribute&gt;</code> fields retrieved on %s. Empty Attribute fields (including group on the AKC page)
are not filled in. This is a lookup table, not a purchase recommendation.</p>
<div class="tablewrap"><table class="lookup">
<thead><tr><th>Fact</th><th>%s</th></tr></thead>
<tbody>%s</tbody></table></div>
<section id="source"><h2>Source</h2>
<p>American Kennel Club breed page for the %s:
<a href="%s" rel="noopener">%s</a>. Attribute values: height, weight, life expectancy and popularity.</p>
%s</section>
<section id="related-lookups"><h2>Related lookups</h2>
<ul>
<li><a href="{R}breeds.html">All breed groups and the breed lookup index</a></li>
<li><a href="{R}dog-age-calculator.html">Dog age calculator</a> and
<a href="{R}dog-years/">dog years by age</a> (Wang et al. 2020 epigenetic clock)</li>
<li><a href="{R}can-dogs-eat.html">Can dogs eat this?</a> food safety table</li>
<li><a href="{R}how-much-to-feed-a-dog.html">How much to feed a dog</a></li>
</ul></section>
""" % (
            REVIEWED,
            b["name"],
            table,
            b["name"],
            b["akc_url"],
            b["akc_url"],
            ("<p>Group listed because this breed is named as an example under that AKC group on our "
             "<a href=\"{R}breeds.html\">breeds hub</a> (citing AKC group explanations).</p>"
             if b.get("group") else
             "<p>AKC PageMap <code>group</code> Attribute was empty on retrieval; no group is invented here.</p>"),
        )
        faq = [
            ("How tall is a %s?" % b["name"],
             "AKC lists height as %s on the %s breed page Attribute field." % (b["height"], b["name"])),
            ("How much does a %s weigh?" % b["name"],
             "AKC lists weight as %s on the %s breed page Attribute field." % (b["weight"], b["name"])),
            ("How long do %ss live?" % b["name"],
             "AKC lists life expectancy as %s on the %s breed page Attribute field."
             % (b["life_expectancy"], b["name"])),
        ]
        page(
            "breeds/%s.html" % b["slug"],
            "%s Breed Facts: Height, Weight, Lifespan | SnoutsWise" % b["name"],
            "%s AKC facts: height %s, weight %s, life expectancy %s. Sourced from the AKC breed page Attributes."
            % (b["name"], b["height"], b["weight"], b["life_expectancy"]),
            body,
            h1="%s: height, weight and lifespan" % b["name"],
            lead="A structured lookup for the %s using AKC PageMap Attribute fields that publish numbers "
                 "(height, weight, life expectancy and popularity). Retrieved %s."
                 % (b["name"], REVIEWED),
            faq=faq,
            sources=[("Dog breed: %s" % b["name"], "American Kennel Club", b["akc_url"]),
                     _content.S["akc_groups"]],
            related=[("breeds.html", "Breed groups hub"),
                     ("dog-age-calculator.html", "Dog age calculator"),
                     ("can-dogs-eat.html", "Can dogs eat this?"),
                     ("care.html", "Everyday care")],
            crumbs=[("index.html", "Home"), ("breeds.html", "Breeds"),
                    ("breeds/%s.html" % b["slug"], b["name"])],
            published=REVIEWED, updated=REVIEWED,
        )

    # Breed lookup index (directory style, keeps breeds.html as the ranking groups guide)
    body = """
<p>Each breed page uses the same table: height, weight, life expectancy and AKC popularity, transcribed from
AKC PageMap <code>&lt;Attribute&gt;</code> fields that contain values. No empty Attribute is filled in.</p>
<div class="tablewrap"><table class="lookup">
<thead><tr><th>Breed</th><th>Height</th><th>Weight</th><th>Life expectancy</th></tr></thead>
<tbody>%s</tbody></table></div>
<p class="note">Also read the <a href="{R}breeds.html">AKC and Royal Kennel Club group guide</a> for how groups work.</p>
""" % "".join(index_rows)
    page(
        "breeds/index.html",
        "Dog Breed Fact Lookups | SnoutsWise",
        "One page per dog breed with a consistent AKC Attribute table: height, weight, life expectancy and popularity.",
        body,
        h1="Dog breed fact lookups",
        lead="Narrow, evergreen breed pages. Figures come from AKC Attributes retrieved %s." % REVIEWED,
        kind="webpage",
        sources=[_content.S["akc_groups"]],
        crumbs=[("index.html", "Home"), ("breeds.html", "Breeds"), ("breeds/index.html", "Breed lookups")],
        nav="breeds.html", published=REVIEWED, updated=REVIEWED,
    )


def food_pages(page):
    for cat, food, verdict, why, keys in _content.FOODS:
        s = _food_slug(food)
        label = _content.SHORT[verdict]
        refs = "; ".join(
            '<a href="%s" rel="noopener">%s</a>' % (_content.S[k][2], _content.S[k][1])
            for k in keys.split()
        )
        call = ""
        if verdict != "yes":
            call = (
                '<p class="call"><b>Call your vet or ASPCA Animal Poison Control now: '
                '<a href="tel:+18884264435">(888) 426-4435</a></b>. Outside the US, call your vet or emergency vet.</p>'
            )
        if_eaten = _content.IF_EATEN_OVERRIDE.get(food, _content.IF_EATEN[verdict])
        body = """
<aside class="card vetcall" id="vet-disclaimer"><h2>Veterinary disclaimer</h2>
<p><b>SnoutsWise is educational and is not a substitute for professional veterinary advice.</b>
If your dog may have eaten something toxic, is unwell, or you are unsure, contact your vet or an emergency vet.
In the US, ASPCA Animal Poison Control Center <a href="tel:+18884264435">(888) 426-4435</a>;
Pet Poison Helpline <a href="tel:+18557647661">(855) 764-7661</a>. A consultation fee may apply.</p></aside>
%s
<div class="tablewrap"><table class="lookup">
<thead><tr><th>Question</th><th>Answer</th></tr></thead>
<tbody>
<tr><th scope="row">Food</th><td>%s</td></tr>
<tr><th scope="row">Category</th><td>%s</td></tr>
<tr><th scope="row">Verdict</th><td><span class="%s">%s</span> (%s)</td></tr>
<tr><th scope="row">Why</th><td>%s</td></tr>
<tr><th scope="row">If eaten</th><td>%s</td></tr>
<tr><th scope="row">Sources</th><td>%s</td></tr>
<tr><th scope="row">Last reviewed</th><td>%s</td></tr>
</tbody></table></div>
<section id="more"><h2>More food lookups</h2>
<p>See every food in the searchable table:
<a href="{R}can-dogs-eat.html">Can my dog eat this?</a>
&middot; category <a href="{R}can-dogs-eat.html#%s">%s</a>
&middot; this food on the hub <a href="{R}can-dogs-eat.html#%s">#%s</a>.</p></section>
""" % (
            call,
            food,
            cat,
            verdict,
            label,
            _content.LABEL[verdict],
            why,
            if_eaten,
            refs,
            REVIEWED,
            _content.slug(cat),
            cat,
            s,
            s,
        )
        why_plain = re.sub("<[^>]+>", "", why).strip().rstrip(".")
        title_food = food.split("(")[0].strip()
        food_q = title_food.lower()
        src_names = ", ".join(_content.S[k][1] for k in keys.split())
        faq = [
            ("Can dogs eat %s?" % food_q, "%s: %s. Sources: %s." % (label, why_plain[:180], src_names)),
            ("What should I do if my dog ate %s?" % food_q, re.sub("<[^>]+>", "", if_eaten)),
        ]
        page(
            "can-dogs-eat/%s.html" % s,
            "Can Dogs Eat %s? %s | SnoutsWise" % (title_food, label),
            "Can dogs eat %s? Verdict: %s. Cited to ASPCA and veterinary sources, with what to do if eaten."
            % (title_food.lower(), label),
            body,
            h1="Can dogs eat %s?" % title_food.lower(),
            lead="Lookup answer for %s, taken from our sourced food table (ASPCA, AKC, Merck and Cornell where linked)."
                 % title_food.lower(),
            faq=faq,
            sources=_content.src(*keys.split()),
            related=[("can-dogs-eat.html", "Full food lookup table"),
                     ("blog/dog-ate-chocolate.html", "Chocolate dose estimator"),
                     ("health.html#poisoning", "Poisoning first steps"),
                     ("how-much-to-feed-a-dog.html", "How much to feed a dog")],
            crumbs=[("index.html", "Home"), ("can-dogs-eat.html", "Can dogs eat this?"),
                    ("can-dogs-eat/%s.html" % s, title_food)],
            published="2026-10-08", updated=REVIEWED,
        )


def dog_year_pages(page):
    def human_age(d):
        return 16 * math.log(d) + 31

    index_rows = []
    for y in range(1, 17):
        h = round(human_age(y))
        old = 7 * y
        index_rows.append(
            "<tr><td><a href=\"{R}dog-years/%d.html\">%d year%s</a></td><td>%d</td><td>%d</td></tr>"
            % (y, y, "" if y == 1 else "s", h, old)
        )
        body = """
<p class="note" style="font-style:normal">Formula from Wang et al., 2020 (Cell Systems):
human age = 16 &times; ln(dog age in years) + 31. Built from DNA methylation in Labrador retrievers.
It is an analogy for life stage, not a medical measure.</p>
<div class="tablewrap"><table class="lookup">
<thead><tr><th>Measure</th><th>Value</th></tr></thead>
<tbody>
<tr><th scope="row">Dog age</th><td>%d year%s</td></tr>
<tr><th scope="row">Epigenetic clock (human years)</th><td>about %d</td></tr>
<tr><th scope="row">Old &ldquo;times 7&rdquo; rule</th><td>%d</td></tr>
<tr><th scope="row">Formula</th><td>16 &times; ln(%d) + 31</td></tr>
</tbody></table></div>
<section id="limits"><h2>Limits</h2>
<ul>
<li>The study used Labrador retrievers only.</li>
<li>Small breeds often live longer and giant breeds shorter than Labs (Merck lifespan range about 8 to 16 years by breed).</li>
<li>Use the <a href="{R}dog-age-calculator.html">interactive calculator</a> for ages that include months (3 months and over).</li>
</ul></section>
<section id="nav"><h2>Other ages</h2>
<p><a href="{R}dog-years/">All dog-years pages</a>
%s
%s</p></section>
""" % (
            y, "" if y == 1 else "s", h, old, y,
            ('&middot; <a href="{R}dog-years/%d.html">%d year%s</a>' % (y - 1, y - 1, "" if y - 1 == 1 else "s")) if y > 1 else "",
            ('&middot; <a href="{R}dog-years/%d.html">%d years</a>' % (y + 1, y + 1)) if y < 16 else "",
        )
        faq = [
            ("How old is a %d year old dog in human years?" % y,
             "About %d using human age = 16 ln(%d) + 31 (Wang et al., 2020). The times 7 rule would say %d."
             % (h, y, old)),
            ("Is the times 7 rule accurate?",
             "No. The 2020 epigenetic study found dogs age very fast early on, then more slowly."),
        ]
        page(
            "dog-years/%d.html" % y,
            "%d Year Old Dog in Human Years: About %d | SnoutsWise" % (y, h),
            "A %d year old dog is about %d in human years by the Wang et al. 2020 epigenetic clock (16 ln(age) + 31)."
            % (y, h),
            body,
            h1="How old is a %d year old dog in human years?" % y,
            lead="By the Wang et al. 2020 epigenetic clock, a %d year old dog compares to about %d human years "
                 "(the old times 7 rule would say %d)." % (y, h, old),
            faq=faq,
            sources=_content.src("wang2020", "merck_vitals"),
            related=[("dog-age-calculator.html", "Dog age calculator"),
                     ("dog-years/index.html", "All dog-years ages"),
                     ("breeds/index.html", "Breed fact lookups"),
                     ("health.html", "Health basics")],
            crumbs=[("index.html", "Home"), ("dog-age-calculator.html", "Dog age calculator"),
                    ("dog-years/%d.html" % y, "%d years" % y)],
            published=REVIEWED, updated=REVIEWED,
        )

    body = """
<p>Each age has its own page using human age = 16 &times; ln(dog age) + 31 from Wang et al., 2020.
The interactive tool with months is the <a href="{R}dog-age-calculator.html">dog age calculator</a>.</p>
<div class="tablewrap"><table class="lookup">
<thead><tr><th>Dog age</th><th>Epigenetic clock</th><th>Times 7 rule</th></tr></thead>
<tbody>%s</tbody></table></div>
""" % "".join(index_rows)
    page(
        "dog-years/index.html",
        "Dog Years to Human Years by Age | SnoutsWise",
        "Dog years to human years for ages 1 to 16 using the Wang et al. 2020 epigenetic clock, one page per age.",
        body,
        h1="Dog years to human years by age",
        lead="One lookup page per age, evergreen, sourced to the 2020 Cell Systems study.",
        kind="webpage",
        sources=_content.src("wang2020", "merck_vitals"),
        crumbs=[("index.html", "Home"), ("dog-age-calculator.html", "Dog age calculator"),
                ("dog-years/index.html", "Dog years by age")],
        nav="dog-age-calculator.html", published=REVIEWED, updated=REVIEWED,
    )


def apply_thin_redirects(page, pages_list, posts_list):
    """Replace thin study posts with noindex stubs; real 301s go in _redirects for Cloudflare Pages."""
    dest_by_src = {src: dest for src, dest, _ in THIN_REDIRECTS}
    # Drop full posts from the in-memory page list and from POSTS (blog index).
    keep_pages = []
    for p in pages_list:
        if p["path"] in dest_by_src:
            continue
        keep_pages.append(p)
    pages_list[:] = keep_pages
    posts_list[:] = [t for t in posts_list if ("blog/%s.html" % t[0]) not in dest_by_src]

    for src, dest, reason in THIN_REDIRECTS:
        body = (
            '<p>This thin news post moved to an evergreen lookup.</p>'
            '<p><a href="{R}%s">Continue to the replacement page</a>.</p>'
            '<p class="note">%s</p>'
            '<p>Background reading on aging clocks: '
            '<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7484147/" rel="noopener">Wang et al., 2020 (PMC)</a>.</p>'
        ) % (dest, reason)
        page(
            src,
            "Moved permanently | SnoutsWise",
            "This page has moved.",
            body,
            h1="This page has moved",
            kind="webpage",
            index=False,
            sources=_content.src("wang2020"),
            crumbs=[("index.html", "Home"), (src, "Moved")],
            published="2026-10-15",
            updated=REVIEWED,
            extra_head='<meta http-equiv="refresh" content="0;url=/%s">'
                       '<link rel="canonical" href="https://snoutswise.com/%s">' % (dest, dest),
        )


def write_redirects_file():
    lines = ["# SnoutsWise thin-post redirects (Cloudflare Pages). Listed in REDIRECTS.md.\n"]
    for src, dest in redirect_rules():
        lines.append("/%s /%s 301\n" % (src, dest))
    with open(os.path.join(ROOT, "_redirects"), "w", encoding="utf-8") as f:
        f.writelines(lines)


def write_redirects_doc():
    rows = [
        "| From | To | Status | Reason |",
        "| --- | --- | --- | --- |",
    ]
    for src, dest, reason in THIN_REDIRECTS:
        rows.append("| `/%s` | `/%s` | 301 | %s |" % (src, dest, reason))
        if src.endswith(".html"):
            rows.append("| `/%s` | `/%s` | 301 | Extensionless twin |" % (src[:-5], dest))
    text = (
        "# Redirects (lookup rebrand)\n\n"
        "Cloudflare Pages serves `_redirects` as HTTP 301 when this branch is deployed.\n"
        "Ranking evergreen blog URLs are **not** redirected.\n\n"
        + "\n".join(rows)
        + "\n\n"
        "## Ranking URLs kept in place\n\n"
        "Examples with Search Console clicks or strong impressions that stay at their paths:\n\n"
        "- `/breeds.html`\n"
        "- `/can-dogs-eat.html`\n"
        "- `/dog-age-calculator.html`\n"
        "- `/blog/why-do-dogs-eyes-glow-in-the-dark.html`\n"
        "- `/blog/do-dogs-understand-pointing.html`\n"
        "- `/blog/do-dogs-recognize-themselves-in-mirror.html`\n"
        "- `/blog/why-do-dogs-make-puppy-dog-eyes.html`\n"
        "- Other evergreen why/do posts and tools\n"
    )
    with open(os.path.join(ROOT, "REDIRECTS.md"), "w", encoding="utf-8") as f:
        f.write(text)


def register(page, pages_list, posts_list):
    breed_pages(page)
    food_pages(page)
    dog_year_pages(page)
    apply_thin_redirects(page, pages_list, posts_list)
    write_redirects_file()
    write_redirects_doc()
