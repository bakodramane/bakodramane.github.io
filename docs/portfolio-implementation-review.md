# Bilingual portfolio review

The homepage links directly to the career summary, contact and three case studies. Programme and application catalogues retain separate routes. Both summaries can be printed from the browser. The independent blog, legacy redirects and feed notice remain part of the existing navigation and migration.

| English | Français |
| --- | --- |
| `/` | `/fr/accueil/` |
| `/experience/` | `/experience-fr/` |
| `/expertise/` | `/expertise-fr/` |
| `/work/sae-syntax-generator/` | `/fr/realisations/sae-syntax-generator/` |
| `/work/wca-2030-explorer/` | `/fr/realisations/wca-2030-explorer/` |
| `/work/agriworld/` | `/fr/realisations/agriworld/` |
| `/publications/` | `/publications-fr/` |
| `/contact/` | `/contact-fr/` |

## Evidence

- Programme contributions use the existing About and Projects pages and the author-listed [50x2030 SDG 2 paper](https://content.iospress.com/articles/statistical-journal-of-the-iaos/sji210913) and [FAO area-frame working paper](https://doi.org/10.4060/cc4444en). The featured takeaways describe the subjects of the existing citations rather than attributing outcomes to a single author.
- Training uses the prior English and French About wording for the completed Nexford MBA and McCombs programme. A Liverpool MSc status, further qualifications and role dates were not confirmed. The follow-up supplied a CV for the site and approved the ResearchGate and Google Scholar links. The public English PDF omits direct email addresses and job-application framing.
- The SAE walkthrough is grounded in the [SAE repository’s recommender and code-generation documentation](https://github.com/bakodramane/SAE_Syntax_Generator) and [GPL-3.0 licence](https://github.com/bakodramane/SAE_Syntax_Generator/blob/HEAD/LICENSE). The source repository’s 473 tests passed during review, including area-level Fay–Herriot code generation. In local Chromium, the example codebook produced the mapped R preview and a downloadable script. The generated model was not fitted to a dataset.
- The WCA handover uses the [WCA 2030 Explorer repository](https://github.com/bakodramane/WCA_2030_Explorer) and its [MIT licence](https://github.com/bakodramane/WCA_2030_Explorer/blob/HEAD/LICENSE). The public Q&A record for the example was checked against printed page 39 in the bundled source PDF. Offline installation and the deployed search UI were not exercised.
- AgriWorld’s contribution, comparison design and validation references come from the [AgriWorld repository](https://github.com/bakodramane/AgriWorld), [user guide](https://github.com/bakodramane/AgriWorld/blob/HEAD/docs/USER_GUIDE.md), [validation report](https://github.com/bakodramane/AgriWorld/blob/HEAD/docs/DATA_VALIDATION_REPORT.md) and [MIT licence](https://github.com/bakodramane/AgriWorld/blob/HEAD/LICENSE). The walkthrough states what to verify and does not report a live data comparison.
- The app catalogue renders every YAML record. Four records currently have an explicit live URL in the portfolio data. A catalogue listing, a public source repository and a verified live demo are separate facts. The three case studies use text cards pending approved captures. The existing 1200×630 social image is wired into the SEO plugin and still uses the earlier English blog branding.
- Contact uses the professional profiles already linked by the portfolio. GitHub responded. Cloud egress blocked LinkedIn, ResearchGate, the deployed portfolio and project-site demos, and the live Atom feed. The independent blog’s public feed template was checked, and the live response was simulated in browser tests. Search indexing and post-deployment social cards require account-level or live checks.

## Validation and rollback

Use the repository commands in the README. The production checker verifies translations, canonical URLs, alternates, the sitemap, structured data, the existing social image and featured selections. The link checker covers same-page and cross-page anchors, local assets and duplicate IDs. The migration checker validates the preserved notices and redirects.

The development and production builds passed. The checks covered 639 internal links and asset references across 162 HTML pages, 24 bilingual portfolio pages and 136 legacy redirects. Chromium checks exercised both homepages at 320, 360, 768 and 1440 CSS pixels, 200% layout zoom, keyboard skip and menu controls, one-click case, contact and career links, language round trips, print rendering, blocked and malformed feeds, a delayed feed and navigation with scripts disabled. Axe reported no violations on 18 representative pages against its WCAG 2.2 AA ruleset. Feed fixtures checked recency, filtering, deduplication and handling of untrusted titles and URLs. Browser redirects retained query strings and fragments.

Before merge, reject or close the review branch to keep the current site. If you need to undo an approved release later, prepare a revert of the implementation commits on a separate branch, rerun these checks, and review it before merging. See the [owner checklist](portfolio-owner-checklist.md) for deployment and account checks.
