# Dramane Bako — professional and academic portfolio

Bilingual (English/French) professional portfolio, built with Jekyll on GitHub Pages.

- **Website:** https://bakodramane.github.io/
- **English professional homepage:** `/`
- **French professional homepage:** `/fr/accueil/`
- **AI blog:** separate repository, see [AI blog](#ai-blog) below
- **Publications:** source data in `_data/publications.yml`, rendered using the shared catalogue include
- **Apps:** source data in `_data/apps.yml`, rendered using the shared app include
- **Publication topic translations:** `_data/publication_topics_fr.yml`
- **Bilingual navigation:** `_data/navigation.yml`
- **Site styling:** `assets/main.scss`

## Local development

Requires Ruby and Bundler compatible with the `github-pages` gem.

```sh
bundle check || bundle install
bundle exec jekyll serve
```

Open `http://127.0.0.1:4000/`. Before opening or merging a PR, run:

```sh
JEKYLL_ENV=production bundle exec jekyll build
python3 scripts/check_site_links.py _site
python3 scripts/check_migration.py _site
bundle exec ruby scripts/check_portfolio.rb _site
git diff --check
```

CI builds with the production origin and runs the site, migration and bilingual checks on pull requests and updates to `main`.

`Gemfile.lock` lists both the Windows (`x64-mingw-ucrt`) and Linux (`x86_64-linux`) platforms so the same lockfile installs locally and in CI. On another platform (for example macOS), run `bundle lock --add-platform <platform>` once and commit the result.

## Shared includes

- `_includes/featured-publications.html` — featured research on both home pages and the publications pages; edit the ordered list in `_data/featured_publications.yml` to change the selection.
- `_includes/publication-citation.html` — renders a citation and highlights the author's name.
- `_includes/blog-latest.html` — up to three distinct articles in the current language, rendered from `_data/blog_feed.json` when available. `scripts/update_blog_feed.py` refreshes this cache from Atom, and the scheduled workflow commits changes only on the default branch. The browser tries the feed when there is no cache for its language. The blog invitation is always available. After a changed cache is pushed, the workflow requests a build through the branch-based GitHub Pages API. If the repository blocks the request, the next normal Pages build picks up the cache.

## Content maintenance

- Pair portfolio pages using `lang`, `locale`, `translation_en` and `translation_fr`. Keep permalinks and established anchors stable. Check both versions after editing a shared template.
- In `_data/apps.yml`, use a unique `featured_order` for each of the three homepage examples. Add both case routes and both localised detail blocks. The paired files in `work/` use the shared case-study layout. Add live or licence links only after confirming them.
- Edit citations in `_data/publications.yml`. In `_data/featured_publications.yml`, use each exact citation URL once, supply the matching topic ID and translate the practical takeaway. Order newest first and preserve the existing order within a year.
- Edit confirmed training in `_data/qualifications.yml`. The two career summaries offer printable HTML and link to the public English CV at `assets/cv/dramane-bako-cv.pdf`. Before replacing the PDF, obtain owner approval for the public copy and verify its language, selectable text, size, metadata, links and privacy. Put only the approved file under `assets/`, label the language if only one version is available and keep the direct HTML career links on both homepages.
- The local Inter and Source Serif 4 Latin variable fonts are from Fontsource 6.0.3. Their SIL Open Font Licences are under `assets/fonts/`.
- Keep professional claims and academic credentials accurate and distinguish author roles from institutional publications.
- Do not insert fabricated photos, unavailable demos, performance metrics or unverified scholarly IDs.
- See `docs/content-guidelines.md` and `docs/portfolio-content-review.md`.

## Personal disclaimer

All views expressed are personal and do not represent FAO or another organisation.

## AI blog

The AI for Official Statistics blog is a separate site: [bakodramane/ai-official-statistics](https://github.com/bakodramane/ai-official-statistics), published at https://aiforstats.org/ (formerly https://bakodramane.github.io/ai-official-statistics/, which GitHub Pages now redirects with HTTP 301). Its posts, weekly automation and post guidelines live there.

This repository keeps only small forwarding stubs for the former blog URLs, in `_legacy/`. GitHub Pages cannot send server-side 301 redirects, so each stub is an HTML page with a meta refresh, a script redirect that keeps any query string and `#anchor`, and a canonical link to the new address on aiforstats.org (`site.blog_base`). `/feed.xml` is a notice pointing subscribers to the new feed (its original entry keeps its permanent ID), and `404.html` offers the same path on the blog. Keep the stubs for at least 12 months after the domain move, preferably indefinitely.
