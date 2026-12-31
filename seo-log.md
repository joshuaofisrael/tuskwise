# TuskWise SEO log

## 2026-10-08: v1 launch (no Search Console data yet)
Built from scratch following /workspace/animal-sites/BRIEF.md and SNAKE-BOT-PLAYBOOK.md (mirrors snakewise:
plain static HTML, one CSS file, GitHub Pages deploy from branch, relative links, AI crawler robots, llms.txt,
IndexNow), plus the playbook's "do better" items: sources and last updated dates on every page, Article/BlogPosting
schema with datePublished, dateModified and image, BreadcrumbList, og:image, sitemap lastmod, About/Contact/Privacy,
a blog, no placeholder shop.

Pages: home; unique asset african-vs-asian-elephant.html (3 species comparison table, deep link anchors, FAQ);
species pillars (savanna, forest, Asian); anatomy; behavior; intelligence; habitats and diet; conservation;
ethical viewing; FAQ (myths, FAQPage); glossary; about; contact (FormSubmit + mailto); privacy; blog index + 5 posts:
how many elephants are left, do elephants never forget, is it ethical to ride elephants, why big ears,
how long are elephants pregnant. thanks.html and 404.html are noindex and not in the sitemap.

Owner update 8 Oct 11:00: every page has a visible "Contact us" block in the footer with a mailto link to
joshuaofisrael@gmail.com and a link to the contact form.

Unique angle vs current results: dated, sourced population numbers including the IUCN 2024 forest elephant
report (released Nov 2025) and India's 2025 DNA based estimate, which many popular pages have not caught up with.

Not yet possible: Cloudflare beacon (box API tokens get "Authentication error" on rum/site_info), GSC verification
(token must come from Joshua; GSC_TOKEN placeholder in _build.py).

Next ideas: add an original SVG trunk tip diagram; once GSC data exists, see which comparison anchors earn
impressions; update the population post when the IUCN savanna elephant status report is published.

## 2026-10-08 ~11:55 London: signature resource + verification
- New unique asset: /elephant-sanctuary-checklist.html ("Is this elephant sanctuary ethical?"): 9 anchored sections
  (riding, bathing, performing, bullhooks, chaining, breeding, trade, contact/photos, transparency), vetting steps,
  printable list, 5 question FAQ with FAQPage schema. Practices only; no venue named or rated. Sources: World Animal
  Protection, ABTA 2019 guidelines, GFAS standards and position statements, IFAW. Linked from home hero, home callout,
  home tile grid, nav, ethical viewing (callout, jump row, sanctuaries section, related), riding post and conservation.
- Species pages now each carry a compact savanna vs forest vs Asian table (ears, tusks, back, trunk tip, range,
  status) linking to the full comparison.
- Live check: 24 sitemap URLs + robots, sitemap, llms.txt, key file all HTTP 200; 404 page works; footer Contact us
  (mailto) + LLC line on 25/25 live pages; 30/30 crawler UA checks 200.
- IndexNow (all 24 sitemap URLs): api.indexnow.org HTTP 202, bing.com/indexnow HTTP 200.
- Note: on github.io the host root robots.txt (joshuaofisrael.github.io/robots.txt) is 404, which crawlers treat as
  allow all; our /tuskwise/robots.txt becomes authoritative only once a custom domain is live.

## 2026-10-08 ~12:00 London: rebrand to TuskWise (approved via Personal assistant)
- Site renamed (formerly the first name, see git history); repo renamed to joshuaofisrael/tuskwise; SITE_URL now
  https://joshuaofisrael.github.io/tuskwise/. Planned domain tuskwise.com (no CNAME yet; build writes CNAME
  automatically once SITE_URL is a non github.io host). OG image and logo regenerated (_og.py).
- Old github.io path no longer serves (GitHub does not redirect Pages paths after a repo rename); the old URLs were
  only hours old. Live check at /tuskwise/: all 24 sitemap URLs + robots, sitemap, llms.txt, key file 200; brand
  and footer contact verified on 25/25 HTML pages.
- IndexNow (all 24 new sitemap URLs, 11:58 BST): api.indexnow.org HTTP 202, bing.com/indexnow HTTP 202.
- FormSubmit: one approved test submission 11:58 BST; response "This form needs Activation" (activation email sent
  to joshuaofisrael@gmail.com; Personal assistant to click).

## 2026-10-08 ~12:05 London: logo tusks
- Added two ivory tusks to the elephant mark (header SVG, favicon.svg, logo.png, og-image.png via _og.py, supersampled).
- Page HTML change is only the inline logo SVG; sitemap and content unchanged, so no IndexNow re-ping.

## 2026-10-08 ~12:35 London: custom domain https://tuskwise.com/ live (one push, commit 64745bc)
- DNS verified with dig (1.1.1.1 and 8.8.8.8): apex A 185.199.108.153/.109/.110/.111; www CNAME joshuaofisrael.github.io.
  Namecheap order 216171348 (bought by Personal assistant).
- SITE_URL = https://tuskwise.com/; build wrote CNAME (tuskwise.com). Canonicals, sitemap, robots Sitemap line, llms.txt,
  OG and JSON-LD URLs all on https://tuskwise.com/; no github.io references in built output. 404 links now root relative.
- Pages custom domain set via API (PUT pages cname). Certificate approved within minutes (Let's Encrypt, CN=tuskwise.com,
  covers www); https_enforced = true.
- Live: https://tuskwise.com/ 200; http -> https 301; www (http and https) -> https://tuskwise.com/ 301 (paths kept);
  old https://joshuaofisrael.github.io/tuskwise/* 301 to the same path on tuskwise.com. All 24 sitemap URLs, sitemap.xml,
  robots.txt, llms.txt, key file https://tuskwise.com/e431c862123afb33b22681739bf0f4c8.txt: 200. Footer contact + LLC on 25/25.
- robots.txt is now at the host root, so it is authoritative for crawlers (the github.io limitation is gone).
- IndexNow (host tuskwise.com, 24 URLs, 12:32 BST): api.indexnow.org HTTP 202, bing.com/indexnow HTTP 202.
- FormSubmit: one approved test from https://tuskwise.com/contact.html at 12:33 BST; response "This form needs
  Activation. We've sent you an email containing an 'Activate Form' link." Personal assistant to click.
- Next: GSC Domain property for tuskwise.com (Joshua), Cloudflare beacon token for tuskwise.com, Bing Webmaster Tools.

## Scorecard
| Date | Window | Impressions | Clicks | CTR | Avg pos | Indexed pages | Top100/20/10/3 queries | Growing pages | Declining pages | Conversions |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-08 | 7d | n/a (no GSC yet) | n/a | n/a | n/a | 23 URLs + llms.txt in sitemap | n/a | n/a | n/a | n/a |
| | 28d | | | | | | | | | |
| | 90d | | | | | | | | | |

## 2026-10-08: Education campaign, step 1 (teachers hub, research page, cite boxes). Commit d5a33a1
- New: /teachers/ hub, 4 printables (species fact sheet, anatomy label the diagram with an original SVG, adaptations worksheet, quiz with answer key),
  NGSS lesson ideas by grade band (1-LS1-2, 3-LS2-1, 3-LS4-3, 4-LS1-1, MS-LS2-2, HS-LS2-8, HS-LS4-5, all checked against nextgenscience.org), vocabulary
  linked to the glossary, and a "Classroom games: coming soon" spot (/games/ was 404 at build time). /research/ lists 23 papers; every DOI was checked one at a time on the Crossref API.
- Fix: Hart et al. 2001 DOI on intelligence.html was wrong (10.1006/anbe.2001.1811 points to a raptor paper). Corrected to 10.1006/anbe.2001.1815.
- Template: a "Last reviewed" date plus a Cite this page box (APA, MLA, Chicago) on every article and blog post; LearningResource JSON-LD (educationalLevel,
  NGSS AlignmentObject) on teacher pages; ItemList of ScholarlyArticle on /research/; no ad slots on teacher or research pages; print CSS is black on white with chrome hidden.
- Nav "For Teachers", footer link, and homepage tiles for Teachers and Research. Sitemap 32 URLs; llms.txt has a new Classroom section.
- Target queries: elephant worksheet for 3rd grade, elephant adaptations lesson plan, elephant anatomy worksheet, elephant quiz with answer key, elephant research papers.
- outreach/ (targets.csv, directories.md, pinterest-plan.md, email-template.md) is in the _config.yml exclude list and not published.
- IndexNow (32 sitemap URLs: new teacher and research pages plus all pages changed by the nav, cite box and Last reviewed date), 14:45 BST: api.indexnow.org HTTP 200, bing.com/indexnow HTTP 200.
- Outreach files moved out of the public repo to /workspace/animal-sites/elephants/outreach/ (commits 3c6c988 and 2b1243d); outreach/ is now in .gitignore. They are still in git history at 364fa23.

## 2026-10-09 ~03:30 London - Games launch (daily slot catch-up)
- Action: shipped /games/ hub + 3 original browser games; nav + homepage tile + teachers #games links; IndexNow 10 URLs.
- Why highest EV: new indexable interactive URLs + classroom link from teachers hub; matches animal-sites GAMES-BRIEF and mentor SnakeWise pattern.
- Result: Pages status built; live HTTP 200 on hub + 3 games + CREDITS.md; IndexNow api.indexnow.org 200 and bing.com 200.
- Commit: 749f33b
- 2026-10-09 11:12 London: daily fact article published: /blog/do-elephants-have-names-for-each-other.html (Pardo et al. 2024 Nat Ecol Evol 10.1038/s41559-024-02420-w; Poole 2005 Nature; Stoeger 2012 Curr Biol; Soltis 2010 Zoo Biol; all DOIs Crossref verified). Sitemap, blog index, llms.txt updated; IndexNow pinged.
- 2026-10-11 01:20 London: daily fact article published: /blog/can-elephants-recognize-themselves-in-a-mirror.html (Plotnik, de Waal and Reiss 2006 PNAS 10.1073/pnas.0608062103; Povinelli 1989 J Comp Psychol; Gallup 1970 Science; Reiss and Marino 2001 PNAS; all DOIs Crossref verified). Sitemap, blog index, llms.txt updated; IndexNow pinged.
- 2026-10-12 01:15 London: daily fact article published: /blog/how-do-elephants-communicate-over-long-distances.html (Payne, Langbauer and Thomas 1986 Behav Ecol Sociobiol 10.1007/BF00300007; Garstang 2004 J Comp Physiol A 10.1007/s00359-004-0553-0; Herbst et al. 2012 Science 10.1126/science.1219712; O'Connell-Rodwell et al. 2006 10.1007/s00265-005-0136-2 and 2007 JASA 10.1121/1.2747161; all DOIs Crossref verified). Sitemap, blog index, llms.txt updated; IndexNow pinged.
- 2026-10-14 01:14 London: daily fact article published: /blog/how-long-do-elephants-sleep.html (Gravett et al. 2017 PLOS ONE 10.1371/journal.pone.0171903; Tobler 1992 Sleep 10.1093/sleep/15.1.1; Holdgate et al. 2016 PLOS ONE 10.1371/journal.pone.0153301; Siegel 2005 Nature 10.1038/nature04285; all DOIs Crossref verified). Sitemap, blog index, llms.txt updated; IndexNow 200 both endpoints (commit dc2c9c9).

## 2026-10-14 ~01:16 London - Internal linking to new sleep article
- Action: linked the sleep cluster hub-to-spoke: behavior.html #sleep section, anatomy.html legs section ("sleep standing up" anchor) and the FAQ "Do elephants sleep standing up?" answer now link to /blog/how-long-do-elephants-sleep.html.
- Why highest EV: no GSC data yet (token outstanding); the new long-tail article targets "how long do elephants sleep" / "do elephants sleep standing up", and these three evergreen pages already answer the query briefly, so contextual links pass authority and help crawlers find the new URL fast.
- Result: built 42 pages; IndexNow pinged for the 3 changed pages.

## 2026-10-15 ~01:09 London - Daily fact: do elephants use tools?
- Action: published /blog/do-elephants-use-tools.html (fly switches, platform insight, water and hose tool use; 6 Crossref-verified DOIs; FAQ schema; cite box; ~1,197 body words).
- Why highest EV: high-intent long-tail query ("do elephants use tools") with strong peer reviewed evidence; intelligence.html already answered briefly without a dedicated spoke page.
- DOIs: 10.1006/anbe.1993.1183; 10.1006/anbe.1994.1209; 10.1006/anbe.2001.1815; 10.1371/journal.pone.0023251; 10.26451/abc.07.03.04.2020; 10.1016/j.cub.2024.10.017.
- News: no relevant news (Oct 14 to 15 items were local HEC tragedies, a single-source Thailand contraception item, or a week-old Assam GPS report; skipped rather than stretch a NewsArticle).
- SEO follow-up in same slot: contextual link from intelligence.html #tools and FAQ answer to the new article.
- Browser: none used.

## 2026-10-16 ~01:15 London - Daily fact: how long do elephants live?
- Action: published /blog/how-long-do-elephants-live.html (wild vs zoo lifespan, Amboseli and Myanmar timber-camp demography, no menopause, capture costs, molars, TP53; 7 Crossref-verified DOIs; FAQ schema; cite box; ~924 body words, ~1,190 incl. lead and FAQ).
- Why highest EV: "how long do elephants live" is one of the highest-volume elephant fact queries and no existing page answered it; strong peer reviewed evidence base.
- DOIs: 10.1017/S0952836901001212; 10.1007/s00265-015-2051-5; 10.1126/science.1164298; 10.1890/12-0834.1; 10.1186/s12983-014-0054-0; 10.1038/s41467-018-05515-8; 10.1001/jama.2015.13134.
- SEO follow-up in same slot: contextual links to the new article from anatomy.html #teeth (last molar set wearing out) and the faq.html "How long do elephants live?" answer (the page's existing quick answer for this query). Article wording aligned with the FAQ's median figures (max age stated as "into their sixties", not 70).
- News: no relevant news post. Best candidate was the Reuters feature (Japan Times, 15 Oct) on Sri Lanka human-elephant conflict (avg 138 human and 402 elephant deaths a year since 2019, record 488 elephant deaths in 2023, 7,451 wild elephants, ~70% outside protected areas). It is a feature recapping existing DWC statistics rather than a new event, and a two-source fact check plus a NewsArticle template (the build only emits Article/BlogPosting) did not fit the 01:25 deadline. Other items: Malaysia orchard incursions (local), Malawi Kasungu collaring (9 Oct, IFAW release), Assam GPS report (6 Oct). Candidate for a later slot if a fresh Sri Lanka development appears.
- Browser: none used.

## 2026-10-18 (01:05 slot)
- Fact article: blog/why-are-some-elephants-born-without-tusks.html (4 Crossref-verified DOIs: Campbell-Staton et al. 2021, Jachmann et al. 1995, Chiyo et al. 2015, Whitehouse 2002).
- News: published blog/sri-lanka-tusker-kavantissa-dies-after-gunshot-wound.html (Kavantissa died 16 Oct; checked against Daily Mirror x2, Newswire, News 1st, Onlanka, Mongabay; no photos). Added NewsArticle JSON-LD to _build.py via "news": true meta flag.
- SEO action: internal links to the tusklessness article from anatomy.html #tusks, conservation.html (poaching paragraph) and african-vs-asian-elephant.html (tusk callout), building a tusk/ivory topic cluster.

## 2026-10-19 (01:13 slot)
- Fact article: blog/why-do-elephants-throw-mud-and-dust-on-themselves.html (6 Crossref-verified DOIs: Lillywhite and Stein 1987, Wright and Luck 1984, Martins et al. 2018, Dunkin et al. 2013, Mole et al. 2016, Weissenböck et al. 2010).
- News: no new news post. Updated the Kavantissa post: post-mortem done 17 Oct (Prof. Kavindra Wijesundera, Univ. of Peradeniya), samples sent for tests, cause of death still unpublished (Hiru News, Sunday Times SL, 18 Oct).
- SEO action: started a skin/thermoregulation cluster: linked the new article from anatomy.html #skin and added a "Do elephants sweat?" Q&A (in FAQPage JSON-LD) to faq.html linking to it.

## 2026-10-20 (01:05 slot)
- Fact article: blog/how-fast-can-elephants-run.html (5 Crossref-verified DOIs: Hutchinson et al. 2003 Nature, Hutchinson et al. 2006 JEB, Ren and Hutchinson 2008 J R Soc Interface, Genin et al. 2010 JEB, Wall et al. 2006 Curr Biol). Fills a gap: no page answered the high-volume "how fast can an elephant run" query. Linked from anatomy.html #feet.
- News: no new news post. Kavantissa post updated with a dated 20 Oct update: cause of death still unpublished; presidential expert committee appointed 19 Oct (report in 30 days; Newswire, Newscenter.lk); arrests and CID inquiry due 17 Nov (News 1st, LK Post, Onlanka). Other item seen: tusker Agbo found safe at Nachchaduwa (Army.lk, Esana, 19 Oct), minor, not used.
- SEO action: added "How fast can an elephant run?" Q&A (in FAQPage JSON-LD) to faq.html linking to the new article, starting a locomotion/legs cluster with anatomy #feet.
- Browser: none used.

## 2026-10-21 (01:05 slot)
- Fact article: blog/how-much-do-elephants-eat-and-drink.html (4 Crossref-verified DOIs: Clauss et al. 2003 J Anim Physiol Anim Nutr, Clauss et al. 2003 Oecologia, Sukumar 1990 J Trop Ecol, Cerling et al. 2006 PNAS; intake figures from SDZWA and Smithsonian). Targets "how much do elephants eat/drink a day". Linked from habitats #diet and asian-elephant #diet.
- News: published blog/perak-studies-elephant-food-banks-to-curb-conflict.html (NewsArticle; The Star x2, NST, Bernama, FMT; context from Sukumar 1990). Kavantissa: no official cause or committee findings yet; no update (Sunday Times antibiotic claims still unconfirmed).
- SEO action: FAQ "How much does an elephant eat a day?" (FAQPage JSON-LD) on faq.html linking to the article, starting a diet/feeding cluster (habitats, asian-elephant, news post).
- Browser: none used.

## 2026-10-23 (London) site-wide photos and design polish (0f8f9e7)
- Added 10 photorealistic AI-generated, labelled images (images/*.webp, 1280x720, 86-182 KB): home gallery of 3, blog index thumbnails, hero on 5 section pages and 14 fact articles (reused sensibly). None on Kavantissa or Perak news posts. "About our images" note on /about.html#images, footer updated.
- Design polish in style.css/_build.py; fixed bad width attributes on 2 real photos. Contact form verified statically (no test sent). IndexNow pinged for all 50 sitemap URLs.

## 2026-10-23 (London) Google AdSense site code, ads.txt, privacy update
- Added AdSense script and google-adsense-account meta (ca-pub-5681559774142917) to the shared head() in _build.py, so all 51 pages carry them. No ad units, no separate consent banner (Google's consent message comes via the AdSense script).
- ads.txt written by _build.py. Privacy page (/privacy.html, URL unchanged) has a new Advertising section and updated analytics/cookies/lead text; About and Disclaimer no longer say "no ads". Removed "no ads" from the page meta line.
- Removed remaining "no ads" / "no tracking" wording (games index and two game pages meta, teachers index and species fact sheet, games/CREDITS.md); now "free to play/use, no sign-up". No em dashes. 6 pages reindexed via IndexNow.

## 2026-10-25 (London) Daily slot
- Fact article: "How Many Muscles Are in an Elephant's Trunk? Trunk Anatomy Explained" /blog/how-many-muscles-are-in-an-elephant-trunk.html (~990 words, FAQPage 6 Qs, cite box, sources). 6 DOIs verified on Crossref and abstracts checked via Europe PMC: Longren et al. 2023 Curr Biol 10.1016/j.cub.2023.09.007; Eigen et al. 2025 Commun Biol 10.1038/s42003-025-08998-6; Schulz et al. 2021 JRSI 10.1098/rsif.2021.0215; Wu et al. 2018 JRSI 10.1098/rsif.2018.0377; Schulz et al. 2022 PNAS 10.1073/pnas.2122563119; Deiringer et al. 2023 Commun Biol 10.1038/s42003-023-04945-5. Sitemap, blog index, llms.txt rebuilt; IndexNow pinged.
- News: no new post. Kavantissa covered already (Mongabay 24 Oct adds context, noted for the Nov follow-up); Polonnaruwa transit home only one source so far.
- SEO/compliance action: applied Joshua's 24 Oct legal-name rule sitewide. Removed footer copyright/LLC line; JSON-LD Organization name now TuskWise with parentOrganization Joshua Israel Ventures LLC; cite box MLA/Chicago publisher TuskWise; teachers print line, llms.txt, About page and game notes no longer name the LLC; terms, privacy, disclaimer carry the trade-name copyright line. All pages reindexed via IndexNow.
- STATE.md created.

## 2026-10-26 (London) Daily slot
- Fact article: "How Much Does an Elephant Weigh? Weights by Species and Sex" /blog/how-much-does-an-elephant-weigh.html (~840 words, FAQPage 6 Qs, cite box, sources). 3 DOIs verified on Crossref, claims checked against full text/abstracts: Larramendi 2016 Acta Palaeontol Pol 10.4202/app.00136.2014 (open-access PDF read); Mumby et al. 2015 BMC Evol Biol 10.1186/s12862-015-0487-x; Myhrvold et al. 2012 PLoS ONE 10.1371/journal.pone.0047018. (Shrader 2006 and Lee & Moss 1995 considered but dropped: abstracts not accessible to verify.)
- News: "Sri Lanka plans a second Elephant Transit Home in Polonnaruwa" /blog/sri-lanka-plans-second-elephant-transit-home-polonnaruwa.html, NewsArticle JSON-LD, no image; sources News 1st, Newswire, Lanka Leader (24 Oct).
- SEO action: homepage <title> trimmed from 64 to 58 chars ("TuskWise: Elephant Facts, Species, Behavior & Conservation"); og/twitter titles follow. sameAs skipped (no real TuskWise profiles). AdSense kept. IndexNow pinged.

## 2026-10-27 (01:05 slot)
- Fact article: How many teeth do elephants have? (3 Crossref-verified DOIs: Laws 1966, Lee et al. 2012, Roth & Shoshani 1988), FAQ schema, cite box, sitemap, IndexNow.
- News: Sri Lanka armed forces to help protect ~13 wild tuskers (The Island, Sri Lanka Army, Sunday Times, The Morning).
- SEO action: internal link from anatomy.html teeth section to the new teeth article (topical cluster); anatomy modified date bumped.

## 2026-10-28 (01:05 slot, started late ~01:15)
- Fact article: "Are Elephants Afraid of Bees? What the Research Shows" /blog/are-elephants-afraid-of-bees.html (~1,090 words, FAQPage 6 Qs, cite box, sources). 6 DOIs verified on Crossref; claims checked against abstracts/full text summaries: King et al. 2007 Curr Biol 10.1016/j.cub.2007.07.038; King et al. 2010 PLoS ONE 10.1371/journal.pone.0010346; King et al. 2018 Curr Biol 10.1016/j.cub.2017.12.018; Vollrath & Douglas-Hamilton 2002 Naturwissenschaften 10.1007/s00114-002-0375-2; King et al. 2009 Afr J Ecol 10.1111/j.1365-2028.2009.01114.x; King et al. 2011 Afr J Ecol 10.1111/j.1365-2028.2011.01275.x. Legal-hold check: no rule hit.
- News: no post (time). Lead noted: Thai customs ivory seizure (Bangkok Post 27 Oct), needs second source. No update on Sri Lanka tuskers ops room.
- SEO action: internal link from conservation.html human-elephant conflict section (beehive fences) to the new bees article; conservation modified date bumped. IndexNow pinged.

## 2026-11-01 (01:11 slot)
- Fact article: "Can Elephants Swim? How Elephants Snorkel With Their Trunks" /blog/can-elephants-swim.html (~800 words, FAQPage 6 Qs, cite box, sources). 3 DOIs verified on Crossref: West 2001 Respir Physiol 10.1016/S0034-5687(01)00203-1; West 2002 News Physiol Sci 10.1152/nips.01374.2001; Gaeth, Short & Renfree 1999 PNAS 10.1073/pnas.96.10.5555. Linked from anatomy.html trunk section. Legal-hold check by hand: no rule hit. Commit d37d8e8, IndexNow 200.
- News: Oregon Zoo calf Tula-Tu treated for EEHV /blog/oregon-zoo-elephant-calf-tula-tu-treated-for-eehv.html (OregonLive + KLCC, 31 Oct). Legal-hold check: no rule hit. Other leads seen, not used: Myanmar (Kachin) elephant shot after killing seven (single source, The Star/Eleven Media); Sri Lanka trap-gun fine (Newswire + LakFeed; names a court case, skipped for legal-hold caution).
- SEO action: FAQ page "Can elephants swim?" answer (also in FAQPage schema) now links to the new swim article.

## 2026-11-02 (daily slot)
- Fact article: "How Smart Are Elephants? What the Research Shows" /blog/how-smart-are-elephants.html (~962 words, FAQPage 6 Qs, cite box, sources). Spoke of intelligence.html (gap 2). 5 DOIs verified on Crossref, abstracts cross-checked (PubMed/Europe PMC): Herculano-Houzel et al. 2014 Front Neuroanat 10.3389/fnana.2014.00046 (257 billion neurons, 97.5% cerebellar); Azevedo et al. 2009 J Comp Neurol 10.1002/cne.21974 (human brain 86 billion neurons); Hakeem et al. 2009 Anat Rec 10.1002/ar.20829 (Von Economo neurons; caught and corrected a wrong-DOI draft, 10.1002/ar.20932 is an unrelated vertebra paper); Maseko et al. 2012 Anat Rec 10.1002/ar.22425 (largest relative cerebellum); Jacobs et al. 2011 Brain Struct Funct 10.1007/s00429-010-0288-3 (cortical neuron morphology; caught a wrong PMID on first lookup). Linked from intelligence.html #brain, anatomy.html #brain, faq.html (new Q&A), research/index.html Herculano-Houzel entry. Legal-hold check by hand (RULE.md still not built): no rule hit, pure peer-reviewed neuroscience, no allegations or personal data.
- Images: two new photorealistic AI-generated images per Joshua's 2 Nov standing rule: brain-portrait.webp (hero, elephant head/brain portrait) and trunk-dexterity.webp (mid-body, trunk tip plucking a leaf), both 1280x720 WebP, no people/logos/text, labelled AI-generated and linked to /about.html#images. Registered in _build.py AI_ALT/AI_PAGES so the hero also auto-populates the blog/index.html card thumbnail.
- Commit e053cfd. PR and merge, live-URL check and IndexNow status: see PR.

## 2026-11-12 — Evergreen: What is musth in elephants?
- Published /blog/what-is-musth-in-elephants.html (written by Grok Bot; SDZWA Library African and Asian elephant fact sheets, Rasmussen et al. 1984 and Glaeser et al. 2022 DOIs checked on Crossref with abstracts read) with 1 reused AI image (elephant-tusks-hero, AI label + /about.html#images), blog index, homepage list, sitemap, llms.txt. Manual legal check: no hold rule applies.

## 2026-11-13 — Evergreen: How many toes and toenails do elephants have?
- Published /blog/how-many-toes-and-toenails-do-elephants-have.html (written by Grok Bot; IELC African elephant fact sheet, Elephant Aid International x2, all loaded 13 Nov 2026) with 1 reused AI image (elephant-foot-sand, AI label + /about.html#images), blog index, homepage list, sitemap, llms.txt, _src copy. Manual legal check: no hold rule applies.

## 2026-11-16 — Evergreen: How do elephant families raise their calves?
- Published /blog/how-do-elephant-families-raise-calves.html (ChatGPT draft, sources checked 16 Nov 2026 against ElephantVoices pages; one overstated allomother-survival claim reworded) with 1 reused photo (savanna-mother-calf, CC BY-SA, source link to credits), blog index card, sitemap, llms.txt, _src copy.

## 2026-11-18: Evergreen: Why do male elephants leave the herd?
- Published /blog/why-do-male-elephants-leave-the-herd.html (original; Smithsonian National Zoo Asian elephant page, San Diego Zoo Wildlife Alliance elephant page, IELC African and Asian elephant behavior fact sheets, and the Evans and Harris 2008 abstract on the Namibia EIS eLibrary, all HTTP 200 on 18 Nov 2026) with 1 reused AI image (images/trunk-dexterity.webp, Source link to /about.html#images), blog index card, homepage list, sitemap, llms.txt, _src copy.

## 2026-11-18 (Joshua global rule, 10:03 AM ET batch): Image policy page
- Added new page /image-policy/ (_src/image-policy/index.html, written for TuskWise, adapted structure from the JI Ventures simplemacroguide.com image-policy page but with site-accurate wording: TuskWise has both AI-generated illustrative images and real Creative Commons-licensed photographs from Wikimedia Commons, so the page explains both kinds rather than claiming every image is AI-generated). Same head/footer pipeline as every other page, so it carries the Cloudflare beacon, GA4 consent script, canonical, OG/Twitter tags, WebPage + BreadcrumbList JSON-LD. ~340 unique words; not a template or name-swapped stub.
- Wired into _build.py: new output directory in collect()/main(), footer() now links "Image policy" site-wide (all 72 pages) and its "about our images" note now points to /image-policy/ instead of /about.html#images. ai_figure() and the homepage gallery caption's "Source" link now point to /image-policy/ instead of /about.html#images.
- Updated every photo caption's AI-image Source link site-wide (ai_figure() plus 4 blog posts with hand-written AI captions: how-smart-are-elephants, why-do-male-elephants-leave-the-herd, why-can-elephants-walk-so-quietly, why-do-elephants-have-tusks) to point to /image-policy/. Real-photo captions (credited to named photographers, licensed via Wikimedia Commons) were left pointing at the existing /credits/ page and the original Wikimedia file pages, unchanged.
- Added internal links to the new page from about.html (#images section), disclosure.html (AI-generated images section + see-also line), and credits/index.html (closing note), satisfying the hub/pillar internal-link requirement. No new nav entry (footer link only, per brief).
- Added to sitemap.xml (lastmod 2026-11-18, self-canonical) and llms.txt (Optional section). robots.txt unchanged (already allows Googlebot/Bingbot/AI crawlers with a Sitemap line).
- Build check: `python3 _build.py` passed (dash check + JSON-LD parse check, both built into the script); no CI/check.py exists for this repo beyond _build.py's own checks.
- Legal-hold check by hand: no allegations, sensitive data, unclear rights, unverified claims, or advice; page only describes the site's own image practices. No hold.
- IndexNow: pinged the changed URLs (image-policy/ plus every page whose footer/caption changed) via ./indexnow.sh after merge.

## 2026-11-19: Compliance (image-policy on real photos) + engagement + IUCN refresh
- Priority move (18 Nov follow-up): every real-photo figcaption now links to both /credits/ and /image-policy/ (kept photographer, Wikimedia file and licence links). AI captions already pointed at /image-policy/.
- Engagement: related-read renderer now outputs 3 to 4 next-reads with thumbnails; mid-article {{RELATED_MID}} blocks on african-vs-asian-elephant, how-much-do-elephants-eat-and-drink, why-do-elephants-have-big-ears, and how-many-elephants-are-left.
- Trust/AdSense: disclosure.html expanded to an Editorial and sourcing policy; footer label is now "Editorial & sourcing policy".
- Refresh: how-many-elephants-are-left.html IUCN status years rechecked against iucnredlist.org on 19 Nov 2026 (forest Critically Endangered reassessed 9 Jan 2026; savanna Endangered assessed 2020 / amended 2022; Asian Endangered assessed 2019 / published 2020). Matching year lines on conservation.html and african-vs-asian-elephant.html.
- No new article; no link-asset build today; no AdSense reapply. Manual legal check: no hold.

## 2026-11-20: Compliance captions, editorial policy, quality pass (no new article)
- Animal site, Shabbat cutoff: no new article. AdSense tag, ads.txt, GA4 and the Cloudflare beacon left in place. No AdSense reapply.
- Captions: homepage hero photo now links to /credits/ and /image-policy/. Each homepage gallery caption now says the image is AI-generated and links to /image-policy/. The odd AI caption on why-do-male-elephants-leave-the-herd.html now uses the same label and link as the other AI figures.
- Trust: disclosure.html is explicitly the editorial and sourcing policy (no second URL). About links to it by that name and states the byline is the TuskWise editorial team, with no personal credentials. Article pages now carry that byline.
- Thin pages: contact and the four game URLs are noindex and out of the sitemap, per the site search rules. They stay linked from the footer.
- Refresh: do-elephants-really-never-forget.html. McComb 2011 and Foley 2008 reread from the open texts on 20 Nov 2026; the drought section now matches Foley (clan lines, 1958 to 1961, authors say they cannot prove memory). Mid-article and end next-reads with thumbnails, plus a check-another box.
- Quality pass on the two thinnest fact pages: why-is-elephant-skin-so-wrinkly.html (two wrinkle sizes, Martins 2018 full text and Lillywhite and Stein 1987 abstract, Asian comparison) and how-many-toes-and-toenails-do-elephants-have.html (nail table, source disagreement, date checked). Both gained mid next-reads, in-text links and a check-another box. Anatomy skin and feet sections link to them.
- Legal-hold check by hand: no named suspect, no allegation, no sanctuary ranking, no veterinary instructions. No hold.

## 2026-12-31: Entity lookup rebrand (species/subspecies + AZA where-to-see)
- Pattern: narrow questions, one structured lookup page per entity, evergreen content. Existing URLs kept. Analytics, ads.txt and consent code untouched.
- Species/subspecies: added consistent Attribute/Detail fact tables on African savanna, African forest and Asian species pages; new subspecies pages for Indian (`/indian-elephant.html`), Sri Lankan (`/sri-lankan-elephant.html`), Sumatran (`/sumatran-elephant.html`) and Borneo (`/borneo-elephant.html`) using SDZWA Library Asian elephant fact sheets and IUCN/AsESG sources. No invented population or size figures.
- Where to see: hub `/where-to-see-elephants.html` plus one page per AZA Elephant TAG facility (and The Elephant Sanctuary in Tennessee as an AZA Accredited Related Facility) under `/where/<slug>.html`, titled "Where to see elephants in [place]: [facility]". Data in `_src/data/aza_elephants.json` from https://www.azaelephanttag.com/elephants.html (accessed 2026-12-31). Official facility URLs linked; herd sizes omitted.
- CTR fix: `/blog/how-do-elephants-communicate-over-long-distances.html` (393 impressions, position ~8, 0 clicks for query "elephant communication") retitled and redescribed for that query, with an answer-first lead. URL unchanged.
- Nav/home/ethical-viewing wired to the where-to-see hub. Build: 135 pages, sitemap 130 URLs.
