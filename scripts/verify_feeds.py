#!/usr/bin/env python3
"""Verify that every RSS URL in feeds.csv returns a non-empty RSS, Atom, or RDF feed.

Usage:
    python3 scripts/verify_feeds.py feeds.csv
    python3 scripts/verify_feeds.py feeds.csv --workers 12 --verbose

Uses only the Python standard library. Exits non-zero if any feed fails.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import csv
import gzip
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
ACCEPT = (
    "application/rss+xml, application/atom+xml, application/xml;q=0.9, "
    "text/xml;q=0.8, */*;q=0.1"
)
MAX_BYTES = 8 * 1024 * 1024


def local_name(tag: object) -> str:
    """Return a lower-case XML local name without its namespace."""
    return tag.rsplit("}", 1)[-1].lower() if isinstance(tag, str) else ""


def parse_feed(body: bytes) -> tuple[str, int]:
    """Return (feed kind, item count) or raise ValueError if body is not a non-empty feed."""
    if body[:2] == b"\x1f\x8b":
        body = gzip.decompress(body)
    if len(body) > MAX_BYTES:
        raise ValueError("feed is larger than 8 MB")
    root = ET.fromstring(body.lstrip(b"\xef\xbb\xbf \t\r\n"))
    kind = local_name(root.tag)
    if kind == "rss":
        items = sum(1 for el in root.iter() if local_name(el.tag) == "item")
    elif kind == "feed":
        items = sum(1 for el in root.iter() if local_name(el.tag) == "entry")
    elif kind == "rdf":
        items = sum(1 for el in root.iter() if local_name(el.tag) == "item")
    else:
        raise ValueError(f"not an RSS/Atom/RDF document (root element: {kind or 'unknown'})")
    if items < 1:
        raise ValueError("feed contains zero items")
    return kind, items


def check(row: dict[str, str]) -> tuple[dict[str, str], bool, str]:
    """Fetch one CSV row and return (row, valid, detail)."""
    request = urllib.request.Request(
        row["rss_url"],
        headers={
            "User-Agent": USER_AGENT,
            "Accept": ACCEPT,
            "Accept-Language": "en-US,en;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            body = response.read(MAX_BYTES + 1)
            if response.status != 200:
                return row, False, f"HTTP {response.status}"
            kind, items = parse_feed(body)
            return row, True, f"{kind}, {items} items"
    except urllib.error.HTTPError as exc:
        return row, False, f"HTTP {exc.code}"
    except Exception as exc:  # noqa: BLE001 - one bad feed must not stop the run
        return row, False, f"{type(exc).__name__}: {str(exc)[:160]}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", nargs="?", default="feeds.csv", type=Path)
    parser.add_argument("--workers", type=int, default=20, help="concurrent HTTP requests (default: 20)")
    parser.add_argument("--verbose", action="store_true", help="print every verified feed, not only failures")
    args = parser.parse_args()

    with args.csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"country", "site", "rss_url"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            print(f"error: {args.csv_path} must have columns: country,site,rss_url", file=sys.stderr)
            return 2
        rows = [row for row in reader if row.get("rss_url")]

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(check, rows))

    failed = 0
    for row, valid, detail in results:
        if valid and args.verbose:
            print(f"OK   [{row['country']}] {row['site']}: {detail}")
        elif not valid:
            failed += 1
            print(f"FAIL [{row['country']}] {row['site']} <{row['rss_url']}>: {detail}")
    print(f"verified={len(rows) - failed} failed={failed} total={len(rows)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
