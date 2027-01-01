"""Refresh the bilingual homepage cache from the independent blog's Atom feed."""
from datetime import datetime, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import urlopen
import xml.etree.ElementTree as ET

FEED = "https://aiforstats.org/feed.xml"
CACHE = Path(__file__).resolve().parents[1] / "_data" / "blog_feed.json"
ATOM = "{http://www.w3.org/2005/Atom}"
LANG = "{http://www.w3.org/XML/1998/namespace}lang"
MAX_BYTES = 8 * 1024 * 1024


class PlainText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def excerpt(markup):
    parser = PlainText()
    parser.feed(markup)
    text = " ".join(" ".join(parser.parts).split())
    return text if len(text) <= 165 else text[:163].rsplit(" ", 1)[0] + "…"


def entries(xml):
    if len(xml) > MAX_BYTES or b"<!DOCTYPE" in xml.upper():
        raise ValueError("Unsupported Atom document")
    root = ET.fromstring(xml)
    if root.tag != ATOM + "feed":
        raise ValueError("Expected an Atom feed")
    records = []
    for entry in root.findall(ATOM + "entry"):
        lang = entry.get(LANG, root.get(LANG, "en")).lower().split("-")[0]
        if lang not in {"en", "fr"}:
            continue
        link = next((node for node in entry.findall(ATOM + "link")
                     if node.get("rel", "alternate") == "alternate"), None)
        url = link.get("href", "") if link is not None else ""
        parts = urlsplit(url)
        title = entry.findtext(ATOM + "title", "").strip()
        if (parts.scheme, parts.netloc) != ("https", "aiforstats.org") or not parts.path.strip("/") or not title:
            continue
        try:
            date = datetime.fromisoformat(entry.findtext(ATOM + "published") or entry.findtext(ATOM + "updated", ""))
        except ValueError:
            continue
        if date.tzinfo is None:
            continue
        summary = entry.findtext(ATOM + "summary", "")
        records.append(dict(lang=lang, url=parts._replace(fragment="").geturl(),
                            title=title, date=date.astimezone(timezone.utc).isoformat(),
                            excerpt=excerpt(summary)))

    result = {"en": [], "fr": []}
    seen = set()
    for record in sorted(records, key=lambda record: record["date"], reverse=True):
        group = result[record["lang"]]
        key = (record["lang"], urlsplit(record["url"]).path.rstrip("/"))
        if key not in seen and len(group) < 3:
            group.append(record)
            seen.add(key)
    return result


def main():
    try:
        with urlopen(FEED, timeout=20) as response:
            if response.geturl() != FEED:
                raise ValueError("Unexpected Atom feed redirect")
            parsed = entries(response.read(MAX_BYTES + 1))
    except (URLError, TimeoutError, ValueError, ET.ParseError) as error:
        print(f"Blog feed unavailable; keeping the last successful cache ({error}).")
        return
    if not any(parsed.values()):
        print("No valid entries. Keeping the last successful cache.")
        return
    if CACHE.exists():
        previous = json.loads(CACHE.read_text(encoding="utf-8"))
        for lang in parsed:
            parsed[lang] = parsed[lang] or previous.get(lang, [])
    data = json.dumps(parsed, ensure_ascii=False, indent=2) + "\n"
    if not CACHE.exists() or CACHE.read_text(encoding="utf-8") != data:
        CACHE.write_text(data, encoding="utf-8")


if __name__ == "__main__":
    main()
