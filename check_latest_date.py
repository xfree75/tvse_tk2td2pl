#!/usr/bin/env python3
"""Check how many days have passed since the latest date on an HTML page.

A generic helper for watching pages that list dated items (news lists, notice
boards, blogs, and so on). Give it a URL and a CSS selector; it finds dates
matching a regular expression inside the selected elements and reports the
most recent date found together with the number of days since then.

Requirements:
    pip install requests beautifulsoup4

Example:
    python3 check_latest_date.py \\
        --url https://example.com/list \\
        --selector ".item .date" \\
        --pattern "\\d{4}-\\d{2}-\\d{2}" \\
        --format "%Y-%m-%d"
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime

import requests
from bs4 import BeautifulSoup

DEFAULT_DATE_PATTERN = r"\d{4}-\d{2}-\d{2}"
DEFAULT_DATE_FORMAT = "%Y-%m-%d"


def days_since_latest(
    url: str,
    selector: str,
    date_pattern: str = DEFAULT_DATE_PATTERN,
    date_fmt: str = DEFAULT_DATE_FORMAT,
) -> tuple[date, int] | None:
    """Return the latest date found on the page and the days since that date.

    Args:
        url: Page URL to fetch.
        selector: CSS selector for the elements that contain dates.
        date_pattern: Regular expression matching a date string inside each
            selected element.
        date_fmt: ``datetime.strptime`` format matching ``date_pattern``.

    Returns:
        A tuple ``(latest_date, days_since_latest)`` where ``latest_date`` is
        the most recent date found and ``days_since_latest`` is
        ``(date.today() - latest_date).days``. Returns ``None`` if no matching
        date is found on the page.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    pattern = re.compile(date_pattern)

    latest: date | None = None
    for element in soup.select(selector):
        text = element.get_text(" ", strip=True)
        for match in pattern.finditer(text):
            try:
                parsed = datetime.strptime(match.group(0), date_fmt).date()
            except ValueError:
                continue
            if latest is None or parsed > latest:
                latest = parsed

    if latest is None:
        return None

    return latest, (date.today() - latest).days


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print the latest date on a page and how many days have passed since it."
    )
    parser.add_argument("--url", required=True, help="Page URL to check")
    parser.add_argument(
        "--selector",
        required=True,
        help="CSS selector for the elements that contain dates",
    )
    parser.add_argument(
        "--pattern",
        default=DEFAULT_DATE_PATTERN,
        help="Regular expression matching the date string (default: %(default)s)",
    )
    parser.add_argument(
        "--format",
        dest="date_fmt",
        default=DEFAULT_DATE_FORMAT,
        help="strptime format for the date string (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    result = days_since_latest(args.url, args.selector, args.pattern, args.date_fmt)
    if result is None:
        print("No matching date found.")
        return 1

    latest, days = result
    print(f"Latest date: {latest.isoformat()}")
    print(f"Days since latest: {days}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
