# Legal gate report — snoutswise.com (2027-01)

Operator: Joshua Israel Ventures LLC. Branch: `legal-gate-2027-01`. **Draft PR only — do not merge or deploy from this sprint.**

## Overlapping open PRs (do not assume merge order)

| PR | Title | Overlap note |
| --- | --- | --- |
| [#20](https://github.com/joshuaofisrael/snoutswise/pull/20) | Pivot SnoutsWise to evergreen breed, food, and dog-years lookups | **Pending** (named in prompt). Touches food lookup URLs/`can-dogs-eat`; leaves analytics/AdSense/consent untouched — conflicts with this gate’s tracking disable if both land without rebase. |
| [#19](https://github.com/joshuaofisrael/snoutswise/pull/19) | Raise SnoutsWise content quality | Content quality; may touch food/health copy. |
| [#18](https://github.com/joshuaofisrael/snoutswise/pull/18) | Expand thin pages / AdSense content depth | AdSense-oriented content depth — conflicts with ads disabled hold. |
| [#17](https://github.com/joshuaofisrael/snoutswise/pull/17) | Fix GA4 undercounting with Consent Mode v2 | **Direct conflict** with `LEGAL_HOLD_NONESSENTIAL_TRACKING` (GA4 disabled sitewide). |

## Live vs repo

Fetched live `https://snoutswise.com/can-dogs-eat`, `/blog/dog-ate-chocolate.html`, `/privacy.html` (light bot UA). Live still serves **Safe** food verdicts, the **Chocolate dose estimator**, GA4 `G-GRC8LBNEX4`, and Cloudflare insights beacon. Repo on this branch withholds those. **Live-only / ahead of branch: tracking still fires on live; fix must be ported via approved deploy of this branch (or equivalent).** Consent test against live observed gtag + beacon + `google-analytics.com/g/collect` on first load before interaction (see `_legal_hold/consent_test_results.json`).

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved requirement / owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| snoutswise.com | https://snoutswise.com/can-dogs-eat.html | `yes` / “Safe in moderation” verdicts reassure from table inputs without clinical review | P0 | Live & prior repo: `SHORT["yes"]="Safe in moderation"`; filter “Safe (N)”; IF_EATEN yes said “No action needed…” (`_content.py` FOODS / `can_dogs_eat`) | `LEGAL_HOLD_CAN_DOGS_EAT_SAFE`: map yes→`unknown`; poison-line callouts (ASPCA APCC 888-426-4435; Pet Poison Helpline 855-764-7661; fees may apply); fail closed; reversible via `_legal_holds.py` | Build OK; page shows Unknown count; link check ASPCA/Merck 200 | Qualified veterinarian review before restoring Safe labels — **qualified engineer/vet review** / Joshua |
| snoutswise.com | https://snoutswise.com/blog/dog-ate-chocolate.html | Interactive toxicity / dose estimator can under-reassure (e.g. “below … mild signs”) | P0 | Live: “Chocolate dose estimator” + `CHOC_JS` thresholds | `LEGAL_HOLD_CHOCOLATE_ESTIMATOR`: estimator UI replaced with immediate vet/poison-line hold; JS preserved in `_legal_hold/chocolate_estimator.js`; FAQ fail-closed | Build OK; no estimator script served; Merck/ASPCA links 200 | Vet review before re-enabling estimator — **qualified engineer/vet review** / Joshua |
| snoutswise.com | https://snoutswise.com/games/snack-or-nope/ | Game taught Safe answers mirroring held food table | P0 (related) | `_games.py` Safe/Caution/Toxic quiz | While safe hold on: quiz Toxic/Caution only; hold banner with poison lines | Build OK | Same as food-table hold — Joshua |
| snoutswise.com | sitewide (games/, teachers/) | Child-directed games & classroom materials while GA4/CF analytics load; privacy understated children | P0 | Games ages “4 to adult” / “6 to adult”; teachers worksheets; live consent test: gtag+beacon before accept; privacy said “general audience” | Documented child-directed portions in privacy; `LEGAL_HOLD_NONESSENTIAL_TRACKING` disables GA4, CF beacon, AdSense/personalized ads sitewide; IDs retained in `_build.py`; `consent.js` stub; privacy/disclaimer/about/editorial updated | **Local consent test: 0 nonessential tracking requests** before/after reject/withdraw/accept and with Sec-GPC in US & EEA-like locales. Live still loads trackers (not yet deployed) | Specialist COPPA classification & compliant re-enable plan; Google-certified CMP if personalized ads return in EEA/UK/CH — **counsel** / Joshua |
| snoutswise.com | https://snoutswise.com/privacy.html | Policy claimed opt-in GA4 + AdSense; Children section inadequate for games/classroom | P0 | Prior privacy Analytics/Advertising/Children sections | Rewrote for disabled tracking, child-directed inventory, no child identifiers via games/teachers | Legal-pages check OK | Counsel review of COPPA/actual audience wording — **counsel** |
| snoutswise.com | photos / AI images | Outside photos need asset-level licence record | P0 (rights) | `_photos.json`, `_aiimg.py`, credits/ | `license-manifest.csv` (50 rows); attribution ≠ permission noted | Manifest generated; sample Commons/ASPCA/Merck HEAD/GET 200 | Wikimedia/tool ToS commercial re-check; bulldog PD empty licence_url — **Joshua** / counsel if monetized reuse disputed |
| snoutswise.com | https://snoutswise.com/ (home) | a11y target WCAG 2.2 AA | P1 | Automated only | axe-core Playwright on `/`, `/can-dogs-eat.html`, `/blog/dog-ate-chocolate.html`, `/privacy.html` | **no finding** (0 violations / 0 serious-critical in automated run) | Manual keyboard/SR flows not completed — not conformance claim |
| snoutswise.com | /terms.html /disclaimer.html /contact.html /credits/ /image-policy/ /editorial/ | Legal page inventory | P1 | Present; LLC named | Checked presence + key claims after updates | **no finding** for missing pages; contradiction scan vs old “may show AdSense” / “we also use GA4” on updated pages: **no finding** | Nonwaivable rights / trademark clearance still counsel — **counsel** |
| snoutswise.com | ads.txt | AdSense file | monitor | Empty file kept | Left intact (empty); ads not loaded | Present size 0 | Re-enable only after privacy/CMP review — Joshua |
| snoutswise.com | paid checkout / affiliate | N/A for this repo focus | monitor | No checkout found in scope | Left alone | **no finding** for paid checkout in this repo pass | — |
| snoutswise.com | CoasterMap/RCDB etc. third-party datasets | N/A to this dog site | monitor | — | — | **no finding** (not applicable) | — |

## Holds (reversible)

| Flag (`_legal_holds.py`) | Default | Restore |
| --- | --- | --- |
| `LEGAL_HOLD_CAN_DOGS_EAT_SAFE` | `True` | Set `False`, `python3 _build.py` |
| `LEGAL_HOLD_CHOCOLATE_ESTIMATOR` | `True` | Set `False`, rebuild; JS in `_legal_hold/chocolate_estimator.js` |
| `LEGAL_HOLD_NONESSENTIAL_TRACKING` | `True` | Set `False`, rebuild; GA4 `G-GRC8LBNEX4` / CF beacon token remain in `_build.py` |

## Tests actually run

1. **Build:** `python3 _build.py` → 66 pages, 65 sitemap URLs, exit 0.
2. **Consent test:** `node _legal_hold/consent_test.mjs` → local branch **zero** matching nonessential requests in all phases (US en-US/America/New_York, EEA-like de-DE/Europe/Berlin, Sec-GPC:1). Live still emits gtag/beacon/collect (pre-deploy). Real geo-IP not simulated.
3. **a11y:** `node _legal_hold/a11y_scan.mjs` (axe-core + Playwright) on home, can-dogs-eat, dog-ate-chocolate, privacy → **no finding** in automation.
4. **Legal pages check:** privacy, terms, disclaimer, contact, credits, image-policy, editorial present with expected LLC/contact/hold language → **no finding** for gaps listed in script; ads.txt retained.
5. **Link checks:** ASPCA foods, Merck chocolate/xylitol/food hazards, Wikimedia Clyde bulldog → HTTP 200.

## Unverified / not claimed

- No claim of “zero risk,” COPPA compliance, or WCAG conformance.
- Live production not updated (per brief: no deploy).
- Photo commercial rights beyond recorded Wikimedia licences and AI captions not independently re-proven against current Commons file pages in this sprint (dates from `_photos.json`).
- Google Fonts still loads (rendering); treated as necessary font delivery, not ad/analytics — counsel may disagree.
- FormSubmit contact form still accepts adult name/email; policy instructs not to submit child data — technical age gate not added.
