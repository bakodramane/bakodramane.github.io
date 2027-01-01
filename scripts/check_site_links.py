#!/usr/bin/env python3
"""Check internal links in a built Jekyll site using only the Python standard library.

Supports custom domain/root hosting and index.html directory permalinks.
Checks local links and assets, unique HTML IDs, and anchor targets.
External links are deliberately excluded (they require separate live monitoring).
"""
from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

SITE_HOSTS = {"bakodramane.github.io"}
# Path prefixes on SITE_HOSTS served by other repositories' GitHub Pages
# deployments (project sites), so they are absent from this build.
INDEPENDENT_PREFIXES = {"/ai-official-statistics/"}
APPS_DATA = Path(__file__).resolve().parent.parent / "_data" / "apps.yml"


def independent_prefixes() -> set[str]:
    """Add the project-site paths of applications listed in _data/apps.yml."""
    prefixes = set(INDEPENDENT_PREFIXES)
    if APPS_DATA.exists():
        for url in re.findall(r"^\s*live_url:\s*[\"']?([^\"'\s]+)", APPS_DATA.read_text(encoding="utf-8"), re.M):
            parts = urlsplit(url)
            if parts.netloc in SITE_HOSTS and parts.path.strip("/"):
                prefixes.add("/" + parts.path.strip("/").split("/")[0] + "/")
    return prefixes

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[tuple[str, int]] = []
        self.assets: list[tuple[str, int]] = []
        self.duplicate_ids: list[tuple[str, int]] = []
        self.element_ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        line = self.getpos()[0]
        if a.get("id"):
            identifier = a["id"]
            if identifier in self.element_ids:
                self.duplicate_ids.append((identifier, line))
            self.element_ids.add(identifier)
            self.ids.add(identifier)
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "a" and a.get("href"):
            self.links.append((a["href"], line))
        if tag in {"img", "script", "source"} and a.get("src"):
            self.assets.append((a["src"], line))
        if tag == "link" and a.get("href") and a.get("rel", "") in {"stylesheet", "icon"}:
            self.assets.append((a["href"], line))
        if tag == "meta" and a.get("property") == "og:image" and a.get("content"):
            self.assets.append((a["content"], line))

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("site_dir", type=Path, nargs="?", default=Path("_site"))
    args = parser.parse_args()
    site = args.site_dir.resolve()
    html = sorted(site.rglob("*.html"))
    if not html:
        print(f"No generated HTML found in {site}", file=sys.stderr)
        return 2

    pages: dict[Path, LinkParser] = {}
    for file in html:
        page = LinkParser()
        page.feed(file.read_text(encoding="utf-8"))
        pages[file] = page

    external_prefixes = independent_prefixes()
    failures: list[str] = []
    checked = 0
    for file, page in pages.items():
        failures.extend(
            f"{file.relative_to(site)}:{line}: duplicate id: {identifier}"
            for identifier, line in page.duplicate_ids
        )
        for href, line in page.links + page.assets:
            parts = urlsplit(href.strip())
            if parts.scheme and parts.scheme not in ("http", "https"):
                continue
            if parts.netloc and (
                parts.netloc not in SITE_HOSTS
                or any((parts.path.rstrip("/") + "/").startswith(p) for p in external_prefixes)
            ):
                # External host, or an independent project site on the same host.
                continue
            if parts.scheme and not parts.netloc:
                continue
            target_path = unquote(parts.path)
            if not target_path:
                target = file
            elif target_path.startswith("/"):
                target = site / target_path.lstrip("/")
            else:
                target = file.parent / target_path

            target = target.resolve()
            try:
                target.relative_to(site)
            except ValueError:
                failures.append(f"{file.relative_to(site)}:{line}: link outside site: {href}")
                continue

            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                failures.append(f"{file.relative_to(site)}:{line}: missing target: {href}")
                continue
            checked += 1
            if parts.fragment and target.suffix.lower() == ".html":
                anchor = unquote(parts.fragment)
                if target not in pages or anchor not in pages[target].ids:
                    failures.append(f"{file.relative_to(site)}:{line}: missing fragment: {href}")

    print(f"Checked {checked} internal links and asset references on {len(pages)} HTML pages.")
    if failures:
        for issue in failures[:100]:
            print(issue, file=sys.stderr)
        print(f"{len(failures)} internal link, asset or ID issue(s) detected.", file=sys.stderr)
        return 1
    print("All tested targets and anchors resolve. HTML IDs are unique.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
