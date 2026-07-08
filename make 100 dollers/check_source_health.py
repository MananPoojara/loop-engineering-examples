#!/usr/bin/env python3
"""Check whether source-database URLs still resolve to reachable pages."""

from __future__ import annotations

import argparse
import csv
import http.client
import socket
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path


FIELDS = [
    "date",
    "priority",
    "source_type",
    "source",
    "url",
    "status",
    "http_status",
    "final_url",
    "domain",
    "elapsed_seconds",
    "note",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def domain(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    return parsed.netloc.lower().removeprefix("www.")


def classify(http_status: int | None, final_url: str, original_url: str, error: str) -> tuple[str, str]:
    if error:
        return "error", error[:180]
    if http_status is None:
        return "unknown", "No HTTP status returned"
    if 200 <= http_status < 300:
        if domain(final_url) != domain(original_url):
            return "ok_redirect", "Reachable but final domain differs; verify manually before entering personal data"
        return "ok", "Reachable"
    if 300 <= http_status < 400:
        return "redirect", "Redirect response; verify final page manually"
    if http_status in {401, 403, 405, 429}:
        return "manual_check", "Site blocks automated checks; open manually"
    if 400 <= http_status < 500:
        return "broken", "Client error; open manually before spending time"
    if 500 <= http_status < 600:
        return "retry", "Server error; retry later"
    return "unknown", "Unexpected status"


def check_url(url: str, timeout: float) -> tuple[int | None, str, str, float]:
    start = time.monotonic()
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 source-health-check/1.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        },
        method="GET",
    )
    try:
        context = ssl.create_default_context()
        with urllib.request.urlopen(request, timeout=timeout, context=context) as response:
            elapsed = time.monotonic() - start
            return response.status, response.geturl(), "", elapsed
    except urllib.error.HTTPError as exc:
        elapsed = time.monotonic() - start
        return exc.code, exc.geturl(), "", elapsed
    except (urllib.error.URLError, TimeoutError, socket.timeout, ssl.SSLError, http.client.HTTPException) as exc:
        elapsed = time.monotonic() - start
        return None, url, str(exc.reason if isinstance(exc, urllib.error.URLError) else exc), elapsed


def allowed_types(value: str) -> set[str]:
    return {item.strip() for item in value.split(",") if item.strip()}


def build_rows(
    source_rows: list[dict[str, str]],
    timeout: float,
    limit: int | None,
    source_types: set[str],
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    today = date.today().isoformat()
    selected_sources = []
    for source in source_rows:
        if source_types and source.get("source_type", "") not in source_types:
            continue
        selected_sources.append(source)
    for source in selected_sources[:limit]:
        url = source.get("signup_or_info_url", "").strip()
        if not url:
            continue
        http_status, final_url, error, elapsed = check_url(url, timeout)
        status, note = classify(http_status, final_url, url, error)
        rows.append(
            {
                "date": today,
                "priority": source.get("priority", ""),
                "source_type": source.get("source_type", ""),
                "source": source.get("source", ""),
                "url": url,
                "status": status,
                "http_status": "" if http_status is None else str(http_status),
                "final_url": final_url,
                "domain": domain(final_url or url),
                "elapsed_seconds": f"{elapsed:.2f}",
                "note": note,
            }
        )
    return rows


def write_markdown(path: Path, rows: list[dict[str, str]], timeout: float) -> None:
    statuses = Counter(row["status"] for row in rows)
    lines = [
        f"# Source Health Report - {date.today().isoformat()}",
        "",
        f"Checked {len(rows)} URLs from `source_database.csv` with a {timeout:.1f}s timeout.",
        "Automated checks can be blocked by legitimate sites, so `manual_check`, `retry`, and `error` rows should be opened manually before spending time or entering personal data.",
        "",
        "## Summary",
        "",
    ]
    for status, count in statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")

    for heading, wanted in [
        ("Use Normally", {"ok", "ok_redirect"}),
        ("Open Manually Before Applying", {"manual_check", "redirect", "retry", "unknown"}),
        ("Lowest Priority Until Fixed", {"broken", "error"}),
    ]:
        selected = [row for row in rows if row["status"] in wanted]
        if not selected:
            continue
        lines.append(f"## {heading}")
        lines.append("")
        lines.append("| Source | Type | Status | HTTP | URL | Note |")
        lines.append("|---|---|---:|---:|---|---|")
        for row in selected:
            lines.append(
                f"| {row['source']} | {row['source_type']} | {row['status']} | {row['http_status']} | {row['url']} | {row['note']} |"
            )
        lines.append("")

    lines.extend(
        [
            "## Rules",
            "",
            "- Use only official domains from `source_database.csv` or the platform's verified app store listing.",
            "- Never continue if a page redirects to a suspicious domain, asks for upfront payment, or moves onboarding to crypto, gift cards, fake checks, or private messaging.",
            "- Treat blocked automated checks as inconclusive, not as proof the source is bad.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Check official source URLs for reachability.")
    parser.add_argument("--sources", default="source_database.csv")
    parser.add_argument("--csv-output", default="source_health_report.csv")
    parser.add_argument("--md-output", default="source_health_report.md")
    parser.add_argument("--timeout", type=float, default=6.0)
    parser.add_argument("--limit", type=int, default=None, help="Optional number of source rows to check.")
    parser.add_argument(
        "--source-types",
        default="",
        help="Comma-separated source_type values to check. Empty checks every source.",
    )
    args = parser.parse_args()

    rows = build_rows(read_csv(Path(args.sources)), args.timeout, args.limit, allowed_types(args.source_types))
    write_csv(Path(args.csv_output), rows)
    write_markdown(Path(args.md_output), rows, args.timeout)
    print(f"wrote {args.csv_output}")


if __name__ == "__main__":
    main()
