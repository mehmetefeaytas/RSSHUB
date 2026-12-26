#!/usr/bin/env python3
"""Scan candidate feeds and keep only URLs that pass the same rules as verify_feeds.py.

Candidate file format, one feed per line (blank lines and lines starting with # are ignored):
    CC | Country | Site name | https://example.com/feed.xml

Usage:
    python3 scripts/validate.py candidates.txt results.jsonl
    python3 scripts/validate.py candidates.txt results.jsonl --workers 16

Each candidate is fetched with a browser User-Agent and redirects are followed. A feed is
valid only when the response is HTTP 200, the body is at most 8 MB, and the body parses as
RSS 2.0, Atom, or RDF (RSS 1.0) with at least one item/entry. Results are written as JSON
Lines so every attempted URL, including rejected ones, is recorded.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import gzip
import json
import sys
import time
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


def child_text(parent: ET.Element, names: set[str]) -> str:
    """Return the text of the first direct child whose local name is in names."""
    for child in parent:
        if local_name(child.tag) in names:
            return (child.text or "").strip()
    return ""


def inspect_xml(body: bytes) -> tuple[bool, str | None, str | None, str | None, int]:
    """Parse a response body and return (valid, kind, title, error, item_count)."""
    if body[:2] == b"\x1f\x8b":
        try:
            body = gzip.decompress(body)
        except Exception as exc:  # noqa: BLE001 - recorded per candidate
            return False, None, None, f"gzip_error:{exc}", 0
    if len(body) > MAX_BYTES:
        return False, None, None, "larger_than_8_mb", 0
    text = body.lstrip(b"\xef\xbb\xbf \t\r\n")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        snippet = text[:80].decode("utf-8", "replace").replace("\n", " ")
        return False, None, None, f"xml_parse_error: {exc}; starts={snippet!r}", 0
    kind = local_name(root.tag)
    if kind == "rss":
        channel = next((el for el in root if local_name(el.tag) == "channel"), None)
        if channel is None:
            return False, kind, None, "rss_without_channel", 0
        title = child_text(channel, {"title"})
        items = sum(1 for el in channel.iter() if local_name(el.tag) == "item")
    elif kind == "feed":
        title = child_text(root, {"title"})
        items = sum(1 for el in root.iter() if local_name(el.tag) == "entry")
    elif kind == "rdf":
        title = child_text(root, {"title"})
        items = sum(1 for el in root.iter() if local_name(el.tag) == "item")
    else:
        return False, kind, None, f"not_a_feed_root:{kind or 'unknown'}", 0
    if items < 1:
        return False, kind, title, "zero_items", 0
    return True, kind, title, None, items


def check(row: dict[str, str]) -> dict[str, object]:
    """Fetch one candidate URL and return a JSON-serialisable result row."""
    url = row["url"]
    started = time.time()
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": ACCEPT,
            "Accept-Language": "en-US,en;q=0.8",
        },
    )
    result: dict[str, object] = dict(row)
    result.update(
        {
            "valid": False,
            "http_status": None,
            "final_url": None,
            "content_type": None,
            "kind": None,
            "feed_title": None,
            "items": 0,
            "error": None,
            "bytes": 0,
        }
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            body = response.read(MAX_BYTES + 1)
            result.update(
                {
                    "http_status": response.status,
                    "final_url": response.geturl(),
                    "content_type": response.headers.get("Content-Type"),
                    "bytes": len(body),
                }
            )
            if response.status != 200:
                result["error"] = f"http_error:{response.status}"
            else:
                valid, kind, title, error, items = inspect_xml(body)
                result.update(
                    {
                        "valid": valid,
                        "kind": kind,
                        "feed_title": title,
                        "error": error,
                        "items": items,
                    }
                )
    except urllib.error.HTTPError as exc:
        result.update({"http_status": exc.code, "error": f"http_error:{exc.code}"})
    except Exception as exc:  # noqa: BLE001 - one bad feed must not stop the run
        result["error"] = f"{type(exc).__name__}: {str(exc)[:180]}"
    result["seconds"] = round(time.time() - started, 2)
    return result


def load_candidates(path: Path) -> list[dict[str, str]]:
    """Read pipe-separated candidate lines and drop duplicate URLs."""
    rows: list[dict[str, str]] = []
    seen: set[str] = set()
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split(" | ")
        if len(parts) != 4:
            raise SystemExit(f"error: bad candidate line {line_number}: {line!r}")
        cc, country, site, url = (part.strip() for part in parts)
        if url in seen:
            continue
        seen.add(url)
        rows.append({"cc": cc, "country": country, "site": site, "url": url})
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidates", type=Path, help="pipe-separated candidate list")
    parser.add_argument("results", type=Path, help="output JSON Lines file")
    parser.add_argument("--workers", type=int, default=24, help="concurrent HTTP requests (default: 24)")
    args = parser.parse_args()

    rows = load_candidates(args.candidates)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(check, rows))
    with args.results.open("w", encoding="utf-8") as handle:
        for result in results:
            handle.write(json.dumps(result, ensure_ascii=False) + "\n")
    valid = sum(1 for result in results if result["valid"])
    print(f"attempted={len(results)} valid={valid} rejected={len(results) - valid}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
