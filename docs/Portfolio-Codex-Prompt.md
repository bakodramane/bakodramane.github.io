# Codex implementation brief for Dramane Bako’s bilingual portfolio

Implement the following changes in **bakodramane/bakodramane.github.io**. Work as a front-end developer, bilingual editor and usability reviewer. Make the changes, run the checks, inspect the result and correct defects. A plan alone is insufficient. Work on a dedicated branch or the supplied task branch. Leave the changes ready for review without pushing, merging or deploying unless separately instructed.

## Outcome

Within a 15-second scan, a visitor should understand what Dramane does, who benefits and where to see an example. A recruiter should reach a concise career summary, a substantive project and a contact route in one click each from either homepage. A researcher should still find publications and methodological contributions easily. Present statistical expertise as the foundation for practical software and responsible AI work.

## 1. Establish the baseline

Read the root AGENTS.md and referenced documentation. Inspect the working tree and build the current site. Record baseline failures and capture desktop and mobile views of the English and French homepages. Check deployed pages against the checkout if available. Preserve existing routes and incoming links. Add AGENTS.md to the existing Jekyll exclusion list and keep this brief outside the published output, for example under docs/. Verify both are absent from a clean build.

Recheck these findings against the current branch before editing.

| Review finding | Implementation decision |
| --- | --- |
| The hero leads to About and Publications | Give direct access to selected work and a concise professional profile. Retain a visible research link. |
| The expert counted seven shipped tools | The reviewed apps YAML has nine records and four explicit live URLs. Inspect display filters, public access, licences and release status. Records, live demos and open-source projects are different counts. |
| The blog appears twice | Inspect both successful and failed feed states. A three-item Atom reader and static fallback already exist. Keep one visible invitation per section in either state. |
| Missing search features | The SEO and sitemap plugins, robots file, social image configuration, hreflang and Person JSON-LD already exist. Inspect generated pages before adding anything. Search indexing remains unverified. |
| Programmes and applications use different pages | Keep both destinations and their shared navigation. Separating institutional work from independent software is valuable. |

For every proposed number, title, degree, outcome and technical badge, identify a supporting public URL, file or owner-approved statement. Keep a concise evidence list in the handover. Never commit private evidence. Omit uncertain details and continue with the rest.

## 2. Make the first screen useful

Use the existing portrait, typography and colour palette as a starting point. Refine hierarchy, spacing and contrast. Keep the name as the single H1. Use a short role line, a plain-language introduction and two prominent actions. Do not let the portrait push both actions far down a phone screen. Avoid animated counters, decorative skill bars, carousels and dense badge walls.

Suggested copy, adjustable for accuracy and fit

**English**

> Statistician · Data scientist · Survey methodologist
>
> Dramane Bako
>
> I help statistical teams design surveys and make sense of agricultural data. I build tools that make analysis easier to reproduce and write about how to use AI responsibly in official statistics.

**Français**

> Statisticien · Data scientist · Spécialiste des méthodes d’enquête
>
> Dramane Bako
>
> J’aide les équipes statistiques à concevoir des enquêtes et à interpréter les données agricoles. Je développe des outils qui facilitent la reproduction des analyses et je publie des articles sur l’utilisation responsable de l’IA en statistique officielle.

- Primary action **Explore my work / Découvrir mes réalisations** goes directly to the featured work section with a stable anchor or the localised apps page. Keep direct links to each featured case study on the homepage.
- Secondary action **Download CV (PDF) / Télécharger le CV (PDF)** only when a public version is approved and present. Otherwise use **Career summary / Parcours professionnel** linking directly to the enhanced Experience page. Keep a separate, visible career link when the PDF is available.
- Include discreet links to Publications and Contact. Keep a clear language switch and a direct route to About. Avoid repeating the name or role in the browser title.
- Add up to four compact, linked facts below the introduction. Prefer a named programme, a tool with a concrete function, a selected research output and a completed qualification. Use numbers only where reproducible. Derive counts from eligible, deduplicated records. Never hard-code “15+ years”, “25+ publications”, “7 open-source tools” or “Senior Statistician” from the review alone.
- Follow with three featured examples, four short capability descriptions, selected research, recent writing and a contact invitation. Combine repeated sections. Keep the first screen readable and the rest easy to scan.

## 3. Show experience, training and technical depth

Turn Experience into a printable professional summary in both languages. Lead with relevant responsibilities and selected achievements. Add reverse-chronological roles with dates when confirmed. Otherwise retain the thematic structure. For each contribution explain the problem, Dramane’s specific action and the resulting output. Link to evidence. Never attribute all programme outcomes to one contributor.

Group expertise into survey design and estimation, agricultural and official statistics, reproducible software and visualisation, and responsible AI and evaluation. Give each a practical example and a link. Explain small area estimation through a familiar task such as estimating a local indicator with few survey observations. Name languages, libraries and methods only where demonstrated. Separate tools used to build an app from languages it generates. Distinguish AI coursework and writing from implemented machine learning systems.

Surface the completed Nexford MBA and UT Austin McCombs programme using the existing About wording. Confirm the Liverpool MSc status, statistics and mathematics qualifications and any dates before adding them. Label ongoing study explicitly in both languages. Keep a single source for shared facts.

Provide print styles for the summary, with selectable text, clear headings, sensible page breaks and visible professional links. Aim for one or two A4 pages without shrinking text excessively. If an approved short PDF exists, check text extraction, file size, language, metadata, links and privacy. Label an English-only file clearly on the French page. Offer a full academic CV only if separately approved. Never put a private CV, its history or an unapproved draft in Git. If no approved PDF exists, implement the working HTML alternative and document how to enable a future download.

## 4. Turn applications into evidence

Extend the existing shared data and includes. Reuse stable IDs and existing challenge, solution, value, repository and live URL fields. Add optional localised fields for role, status, technology, screenshot description, case-study link and featured order only as needed. Hide absent controls. Preserve the rest of the catalogue and its existing visibility rules.

Start with these three candidates. Choose a better documented alternative if a candidate lacks evidence and explain why.

| Candidate | Question the case study should answer |
| --- | --- |
| SAE Syntax Generator | How does an analyst move from a small-area estimation problem to inspectable syntax, and what must they validate? |
| WCA 2030 Explorer | How can a census specialist find a concept and check it against the underlying guidance? |
| AgriWorld | How can a visitor compare an indicator across countries while checking the source, period and quality flags? |

For each, build a bilingual, directly linkable case study using shared templates or existing detail pages. Open with one concrete user task. Cover the problem, personal role, design decisions and trade-offs, validation, limitations and verified results or next steps. Include one reproducible walkthrough using public or synthetic inputs, expected output and a meaningful check. Separate tests actually performed from suggested checks. If adoption is unknown, describe what the user can accomplish.

Use genuine 16:9 interface captures where available and permitted. Crop to a useful task, remove sensitive information, compress to WebP or equivalent and provide localised alt text. A text-only card is acceptable when no safe capture exists. Aim for under 200 KB per thumbnail. Never fabricate a screen. Use consistent **Live app / Source code / Case study** actions with French equivalents and project-specific accessible names. Confirm each destination and licence. Avoid implying that a public repository grants an open-source licence. Keep the independent-project disclaimer prominent and readable.

## 5. Improve research, writing and contact

- In the shared featured-publications include, resolve each marker exactly once. Order the current selection by descending year, expected 2026, 2023, 2022, 2022 if unchanged. Preserve stable tie order. Apply this to both homepages and catalogues without disturbing the full topic organisation. Add a short, sourced practical takeaway and translated topic labels. Preserve citations, DOI links, original titles and author roles.
- Reuse the existing blog component. Show up to three distinct recent articles in the visitor’s language, newest first. Handle missing translations, malformed feeds, blocked requests, slow connections and disabled JavaScript. Keep the static invitation available until valid results render. Use safe text rendering and approved HTTPS blog links. Avoid a second fetcher or scheduled workflow unless a demonstrated issue warrants replacing the existing approach.
- Align header, footer and local navigation. Retain the paired programmes and apps routes and active states. Remove duplicate blog links within the footer. Make Contact useful for professional enquiries, research collaboration, speaking and methodological advice. Give each a clear next step through a verified profile. Preserve the personal-capacity notice. Do not infer job availability, response times or paid services. Add Scholar, ORCID or email only with confirmed ownership and permission. Avoid an unconnected form.

## 6. Verify discoverability, accessibility and performance

Inspect production HTML for unique localised titles, descriptions, one self-canonical URL per portfolio page, reciprocal English and French alternates, x-default, correct document language, social previews and parseable JSON-LD. Reuse plugin output. Check that the configured social image actually resolves and looks good at 1200 × 630. Align Person data with visible facts and verified profiles. Avoid conflicting entities or implying completed study. Confirm robots and sitemap use the production host, include public case studies and exclude legacy redirects and internal instructions.

Keep the site lightweight. Reserve image space, avoid lazy-loading the main portrait, defer nonessential scripts and preserve core content without network calls to the blog. Target WCAG 2.2 AA. Inspect focus, skip links, labels, keyboard menus, contrast, zoom, touch targets, reduced motion and long French text. Fix horizontal scrolling and clipped labels. Use an automated accessibility check if available and verify key flows manually.

## 7. Acceptance and handover

Run the repository checks in AGENTS.md. Also build with JEKYLL_ENV set to production and repeat the link checker. Extend the existing checks or add a small deterministic test for paired routes, featured order, missing local assets, duplicate IDs and invalid internal anchors. Keep live external checks separate from deterministic CI.

| Test | Pass condition |
| --- | --- |
| First visit | At 360, 768 and 1440 px, both languages show a clear role, useful actions and readable cards. Check reflow at 320 px and zoom at 200%. |
| Recruiter | One activation from each homepage reaches a specific case study, career summary or contact page. Every visible CV action works. Print preview is legible. |
| Researcher | Featured records appear once per featured list in the right order. Full citations and topic navigation still work. |
| Language and resilience | Switching languages twice returns to the equivalent page. With scripts disabled or the feed unavailable, core navigation works and one blog invitation remains. |
| Migration | A representative legacy post retains query and fragment on redirect. The feed notice, 404 recovery and external blog remain intact. |
| Release | No new broken links, unresolved placeholders, exposed instructions, unexpected generated files, contradictory claims or console errors. |

Return a concise change summary, routes, before/after screenshots where possible, test commands and results, evidence for new claims, missing inputs and rollback instructions. Distinguish actual checks from untested items. Update maintenance guidance for featured work, approved CVs, translations and publication order.

Leave account-level work in a separate owner checklist. Include Google Search Console URL inspection and sitemap submission, optional domain migration with checks for existing project URLs, and recommendations for linked repository READMEs and GitHub pins. Do not change DNS, account settings, other repositories or blog automation. Defer a separate AI engineering section until demonstrated projects justify it.
