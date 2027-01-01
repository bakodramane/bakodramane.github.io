# Working on Dramane Bako’s portfolio

These instructions cover the entire `bakodramane/bakodramane.github.io` repository. Follow more specific instructions in the directories you edit. This is a bilingual professional and academic portfolio served by GitHub Pages using Jekyll, Minima, Liquid and SCSS.

## Start here

- Read `README.md`, `docs/content-guidelines.md`, `docs/portfolio-content-review.md`, `_config.yml` and the relevant workflow in `.github/workflows/`. Check `git status --short --branch` and inspect existing changes. Preserve unrelated work.
- Trace a page through its front matter, layout, includes and data before editing. Prefer small changes to shared components. Keep the existing deployment and GitHub Pages compatibility. Avoid new dependencies unless necessary.
- Keep operational instructions out of the published site. Maintain the existing Jekyll exclusions, including `docs` and `scripts`, and exclude `AGENTS.md` in `_config.yml`. Never store secrets or private drafts in Git, even under excluded paths.

## Sources of truth

| Area | Edit here |
| --- | --- |
| Home and professional pages | Start at `index.md`. Locate each counterpart by permalink and translation fields. |
| Layout and presentation | `_layouts/`, `_includes/`, `assets/main.scss` and its imports |
| Navigation and configuration | `_data/navigation.yml` and `_config.yml` |
| Tools | `_data/apps.yml` and shared app includes. Preserve stable IDs. |
| Research | `_data/publications.yml`, `_data/publication_topics_fr.yml`, `_includes/featured-publications.html`, `_includes/publication-citation.html` and `_includes/publications-catalog.html` |
| Metadata and blog previews | `_includes/head.html`, `_includes/custom-head.html` and `_includes/blog-latest.html` |

## Editorial rules

- Write clear British English and idiomatic French. Keep both versions equivalent in meaning, navigation, dates, status, links, metadata, accessible names and image descriptions. Define `lang`, `translation_en` and `translation_fr` on paired pages. Preserve public URLs, including `/` and `/fr/accueil/`.
- Use verified, public evidence or owner-approved wording. Separate personal contributions, team results and institutional publications. Distinguish completed qualifications, current study, prototypes and released software. Do not infer job titles, metrics, licences, endorsements or availability. Retain the personal-capacity and independent-project disclaimers.
- Use only approved public profiles, contact details, CVs and images. Never publish private correspondence, referee details, confidential data or sensitive screenshots. Omit unsupported claims and flag missing evidence privately in the handover.
- Blog content and scheduling belong to `bakodramane/ai-official-statistics`. Preserve the external blog URLs, `_legacy/` redirects, query strings and fragments, `feed.xml` migration notice and its permanent ID, and the 404 recovery path. Keep redirect pages out of the sitemap.

## Implementation standards

- Use semantic HTML, logical headings, a working skip link, visible focus, sufficient contrast, responsive layouts and keyboard-operable controls. Keep core content usable without JavaScript. Respect reduced motion.
- Use `relative_url` for local links and `absolute_url` for canonical and social URLs. Escape text and serialise JSON safely. Treat feed content as untrusted, validate destinations and preserve the static fallback.
- Reuse the existing SEO and sitemap plugins. Check generated output for duplicate metadata. Optimise images, reserve dimensions and lazy-load below-fold media. Avoid tracking or third-party forms unless requested.
- Keep both Windows and Linux lockfile platforms. Never commit `_site/`, caches, installed dependencies or local build logs.

## Build and verification

Run from the repository root with Ruby, Bundler and Python 3. Use the CI versions where available.

```sh
bundle check || bundle install
bundle exec jekyll build
python3 scripts/check_site_links.py _site
git diff --check
```

On Windows use `py -3` if needed. Preview with `bundle exec jekyll serve` at `http://127.0.0.1:4000/`. Restart after configuration changes.

For site changes inspect affected pages in both languages on mobile and desktop. Test keyboard navigation, language switching, local links, external destinations and any unavailable-data states. For layout, URL or metadata changes, inspect generated HTML, robots, sitemap and representative legacy redirects. Add focused regression checks when feasible. For documentation-only edits, check paths, commands, formatting and whether files are unexpectedly published.

## Handover

Keep the diff scoped. Summarise changed files, user-visible effects, checks run, unresolved evidence and any untested behaviour. Include before/after views for visual changes when possible. Respect the owner’s requested Git workflow. Leave merging, publishing and account or domain changes to the owner unless explicitly authorised.
