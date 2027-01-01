# Legal gate report — tuskwise.com (TuskWise)

Branch: `legal-gate-2027-01`  
Operator: Joshua Israel Ventures LLC  
Date: 2027-01-01  
Scope: P0 privacy/COPPA for an animal site that promotes games and classroom materials; photo/AI/zoo logo rights check.  
This report does **not** claim zero risk or legal compliance.

## Overlapping open PRs (do not merge this gate PR)

| PR | Title | Overlap note |
|---|---|---|
| [#25](https://github.com/joshuaofisrael/tuskwise/pull/25) (pending) | Entity lookup rebrand: subspecies fact tables and AZA where-to-see pages | Adds AZA facility pages; may introduce zoo/facility branding. Leaves analytics/ads alone. Coordinate before merge. |
| [#24](https://github.com/joshuaofisrael/tuskwise/pull/24) | Raise TuskWise quality | Content quality; may touch same pages |
| [#23](https://github.com/joshuaofisrael/tuskwise/pull/23) | Load GA4 with Consent Mode v2 advanced | **Conflicts with this hold** (re-enables GA4). Live site already matches this PR’s more aggressive GA load. |
| [#22](https://github.com/joshuaofisrael/tuskwise/pull/22) | AdSense content pass | AdSense-oriented content; conflicts with ads hold |
| [#21](https://github.com/joshuaofisrael/tuskwise/pull/21) | Index the contact page and the elephant games | Contact/games indexing |
| [#20](https://github.com/joshuaofisrael/tuskwise/pull/20) | Date elephant status figures | Content dating |

## Live vs repo

Live `https://tuskwise.com/` (fetched 2027-01-01) loads `gtag/js?id=G-0NVFYH6S61` immediately with Consent Mode defaults that grant `analytics_storage` outside listed EEA/UK/CH regions, plus Cloudflare beacon. Repo `main` before this branch gated GA behind Accept. **Live is ahead of repo** for GA behavior (“live-only content, fix must be ported” after deploy approval). This branch disables GA4, AdSense and the beacon in the repo build.

## Child-directed / mixed-audience portions

| Portion | URLs | Why |
|---|---|---|
| Games | `/games/`, `/games/matriarchs-footsteps/`, `/games/waterhole-catch/`, `/games/savanna-or-forest/` | Free educational browser games; no sign-up; promoted sitewide |
| Classroom | `/teachers/` and worksheets under `/teachers/*.html` | K–12 worksheets, quizzes, lesson ideas |

Conservative treatment: nonessential tracking and personalized ads disabled **sitewide**, not only on those paths.

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved requirement / owner |
|---|---|---|---|---|---|---|---|
| tuskwise.com | https://tuskwise.com/ (live) | GA4 script loaded before consent outside EEA; CF beacon always on | P0 | Live head includes `gtag/js?id=G-0NVFYH6S61` and `beacon.min.js` | Branch disables GA4 + beacon via `LEGAL_HOLD_NONESSENTIAL_TRACKING` | Local consent test: zero nonessential third-party requests before/after Accept/Reject and with GPC | Deploy not done (owner Joshua); live remains unchanged until approval |
| tuskwise.com | sitewide (repo) | Animal site with games/teachers still had optional GA + ads policy | P0 | `_build.py` GA_ID + CONSENT_JS; privacy claimed AdSense/GA4 | Disabled GA4/AdSense/beacon; privacy/about/disclaimer/disclosure updated | Build OK; static HTML has no googletagmanager/beacon/adsbygoogle | COPPA classification + compliant re-enable plan: counsel |
| tuskwise.com | /games/ /teachers/ | Child-directed portions not documented in privacy | P0 | Teachers kind=`learning`; games promote play | Documented in privacy `#audience` and this report | Privacy link-check OK | Formal COPPA determination: counsel |
| tuskwise.com | /contact.html | FormSubmit collected name+email without child controls | P0 | `_src/pages/contact.html` FormSubmit fields | `LEGAL_HOLD_CHILD_CONTACT`; form held; adult/teacher copy only; prior markup preserved in HTML comment | No active form controls in DOM (comment only) | Adult mailto still available: counsel whether further hold needed |
| tuskwise.com | ads / AdSense | Policy said ads may show; script already detached; slots present | P0 | ads.txt empty; about/disclaimer AdSense wording | `LEGAL_HOLD_ADS`; slots omitted; policies say ads disabled; publisher ID retained | No adsbygoogle in build; ads.txt still empty (intact) | Certified CMP if ads ever return in EEA/UK/CH: Joshua |
| tuskwise.com | /credits/ + /photos/* | Elephant photo licence evidence | P0 | Credits table lists CC0/CC BY/CC BY-SA + Commons URLs | license-manifest.csv; spot-checked 3 Commons pages 2027-01-01 | Spot checks found CC markers; full re-audit of all 12 not HTTP-deep-verified beyond credits | Optional counsel review of BY-SA share-alike packaging: counsel |
| tuskwise.com | zoo logos | Risk of unlicensed zoo logos | P0 | Prompt requirement | Search: no zoo logo assets or img logos for zoos | **no finding** (no zoo logos used on this branch) | PR #25 AZA pages may change this: Joshua before merging #25 |
| tuskwise.com | AI illustrations `/images/*` | Must label AI in context | P0 | AI_NOTE captions; image-policy | Restored image-policy link on AI related thumbs; captions retained | Spot-check home + intelligence figures labelled | none for this branch |
| tuskwise.com | /privacy.html /terms.html /disclaimer.html /disclosure.html /contact.html | Legal pages vs actual behavior | P1 | Prior privacy claimed GA4/AdSense | Policies aligned to hold; legal-pages check run | See test section | Hosting wording (GitHub vs Cloudflare Pages): Joshua confirm production host |
| tuskwise.com | accessibility home + key pages | WCAG 2.2 AA target (automated only) | P1 | Brief requires axe/pa11y | axe-core on home, games hub, teachers hub | See a11y results; automation ≠ conformance | Manual keyboard/SR pass: qualified engineer |
| tuskwise.com | Cloudflare Pages rewrite URLs | Live uses extensionless paths | monitor | Live `/privacy` vs repo `/privacy.html` | Repo keeps `.html` builder paths | n/a | Port hold to live pipeline: Joshua |

## Holds (reversible)

See `_legal_hold/README.md`. Flags in `_build.py`: `LEGAL_HOLD_NONESSENTIAL_TRACKING`, `LEGAL_HOLD_ADS`, `LEGAL_HOLD_CHILD_CONTACT`.

## Tests run (2027-01-01)

| Test | Result |
|---|---|
| `python3 _build.py` | Pass (73 pages + 404) |
| Consent test local (`_legal_hold/consent_test.mjs`) | **Pass**: 12 cases (home/games/teachers/privacy × US/EEA-like/GPC); **zero** googletagmanager / google-analytics / adsbygoogle / doubleclick / fundingchoices / cloudflareinsights requests before interaction, after Reject, after withdraw, and after Accept |
| Consent test live `https://tuskwise.com/` | **Fail (expected until deploy)**: GA4 + Cloudflare beacon + collect hits on first load |
| Accessibility axe-core WCAG 2.A/2.AA/2.1/2.2 tags on `/`, `/games/`, `/teachers/` | **0 violations** (automated only; not a conformance claim) |
| Legal-pages check | 9/9 present; no active GA/AdSense/beacon/FormSubmit claims vs build; broken internal links on changed pages: **none** |
| License spot-check (3 Commons file pages) | CC markers present; full manifest in `license-manifest.csv` |
| Zoo logos | **no finding** |

Artifacts: `_legal_hold/consent_test_results.json`, `_legal_hold/a11y_results.json`, `_legal_pages_check.json` path `_legal_hold/legal_pages_check.json`.

## What remains unverified

- Whether TuskWise is “child-directed” as a whole under COPPA (vs mixed audience): **counsel**.
- Whether adult-only mailto is acceptable while games/teachers are promoted: **counsel**.
- Production host logging / Cloudflare edge behavior after deploy: **Joshua**.
- PR #25 facility pages and any logos/marks: **Joshua / counsel** before that PR merges.
- Full legal review of every Wikimedia file page beyond sample + credits list: **optional counsel**.
- Manual keyboard / screen reader pass: **qualified engineer**.
