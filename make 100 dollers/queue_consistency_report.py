#!/usr/bin/env python3
"""Report consistency between prospect, outbound, and direct-offer queues."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from datetime import date
from pathlib import Path


PROGRESSED = {"sent", "reply", "replied", "interview", "booked", "paid", "completed", "rejected", "declined", "scam"}


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def clean_status(value: str) -> str:
    return (value or "").strip().lower()


def row_by_number(rows: list[dict[str, str]], field: str) -> dict[str, dict[str, str]]:
    return {row.get(field, ""): row for row in rows}


def write_report(
    output: Path,
    prospect_rows: list[dict[str, str]],
    outbound_rows: list[dict[str, str]],
    direct_rows: list[dict[str, str]],
) -> None:
    outbound_by_row = row_by_number(outbound_rows, "batch_row")
    direct_by_row = {str(index): row for index, row in enumerate(direct_rows, start=1)}
    issues: list[str] = []
    prospect_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in prospect_rows)
    outbound_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in outbound_rows)
    direct_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in direct_rows)

    for index, prospect in enumerate(prospect_rows, start=1):
        prospect_status = clean_status(prospect.get("status", ""))
        outbound_row_number = prospect.get("outbound_row", "")
        outbound = outbound_by_row.get(outbound_row_number)
        if not outbound:
            issues.append(f"- Prospect row {index} points to missing outbound row `{outbound_row_number}`.")
            continue

        outbound_status = clean_status(outbound.get("status", ""))
        if prospect_status in PROGRESSED and outbound_status == "not_started":
            issues.append(f"- Prospect row {index} is `{prospect_status}` but outbound row {outbound_row_number} is still `not_started`.")

        offer_row = outbound.get("offer_row", "")
        direct = direct_by_row.get(offer_row)
        if not direct:
            issues.append(f"- Outbound row {outbound_row_number} points to missing direct offer row `{offer_row}`.")
            continue

        direct_status = clean_status(direct.get("status", ""))
        if prospect_status in PROGRESSED and direct_status == "not_started":
            issues.append(f"- Prospect row {index} is `{prospect_status}` but direct offer row {offer_row} is still `not_started`.")

    lines = [
        f"# Queue Consistency Report - {date.today().isoformat()}",
        "",
        "Checks whether named prospect rows, outbound batch rows, and direct-offer rows agree after logging outreach.",
        "",
        "## Summary",
        "",
        f"- Prospect rows: {len(prospect_rows)}",
        f"- Outbound rows: {len(outbound_rows)}",
        f"- Direct offer rows: {len(direct_rows)}",
        f"- Issues found: {len(issues)}",
        "",
        "## Status Counts",
        "",
        "Prospects:",
    ]
    for status, count in prospect_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")
    lines.append("Outbound:")
    for status, count in outbound_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")
    lines.append("Direct offers:")
    for status, count in direct_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")
    lines.append("## Issues")
    lines.append("")
    if issues:
        lines.extend(issues)
    else:
        lines.append("- No queue relationship issues found.")
    lines.append("")
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate queue consistency report.")
    parser.add_argument("--prospect-queue", default="prospect_capture_queue.csv")
    parser.add_argument("--outbound-batch", default="today_outbound_batch.csv")
    parser.add_argument("--direct-queue", default="direct_outreach_queue.csv")
    parser.add_argument("--output", default="queue_consistency_report.md")
    args = parser.parse_args()

    write_report(
        Path(args.output),
        read_csv(Path(args.prospect_queue)),
        read_csv(Path(args.outbound_batch)),
        read_csv(Path(args.direct_queue)),
    )


if __name__ == "__main__":
    main()
