#!/usr/bin/env python3
"""Generate live search links and a first bid queue."""

from __future__ import annotations

import argparse
import csv
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote_plus

from queue_utils import merge_existing_rows, read_csv


PROPOSALS = {
    "spreadsheet cleanup": "I can clean this spreadsheet into a consistent table and add a summary tab so it is usable. The $149 rush version includes standardized headers, duplicate flags, cleaned dates/currency/status fields, a summary tab, and change notes within 24 hours after receiving the file.",
    "google sheets cleanup": "I can clean this Google Sheet into a consistent table and add a summary tab. The $149 rush version includes standardized columns, duplicate flags, cleaned dates/currency/status values, and clear notes on what changed.",
    "excel formatting": "I can format and clean this Excel file so it is easier to read, filter, and summarize. The $149 rush version includes standardized headers, cleaned key fields, table formatting, and a short summary tab.",
    "website testing": "I can test the signup/checkout flow and return a concise report with screenshots, severity, and recommended fixes. The $149 rush version focuses on issues that block conversion or create buyer confusion, not generic opinions.",
    "checkout flow QA": "I can test the checkout flow on desktop and mobile and return a clear bug/usability report with screenshots, severity, and recommended fixes. The $149 rush version includes one focused retest after fixes.",
    "lead research spreadsheet": "I can build a clean lead spreadsheet with company name, website, role target, fit reason, contact path, and notes. The $149 version includes 75 targeted leads using public sources only.",
    "AI content editing": "I can review this AI-generated draft for unsupported claims, stale facts, vague wording, and reader trust issues. The $149 version covers up to 2,500 words and returns a clean version plus notes.",
    "data cleanup": "I can clean the data into a usable table, flag duplicates, standardize fields, and provide a short summary of changes. I work best with a clear file and a fixed turnaround.",
    "lead research": "I can research targeted leads and return a structured spreadsheet with fit notes and contact paths from public sources. I will keep scope fixed so the result is usable quickly.",
}


def read_queries(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def build_url(row: dict[str, str]) -> str:
    template = row["url_template"]
    return template.replace("{query}", quote_plus(row["query"]))


def write_markdown(rows: list[dict[str, str]], output: Path) -> None:
    lines = ["# Live Search Links", "", "Open the priority-1 links first. Log every action in `daily_execution_tracker.csv`.", ""]
    for row in sorted(rows, key=lambda item: (int(item["priority"]), item["category"], item["platform"])):
        lines.append(f"## {row['category']} - {row['platform']} - {row['query']}")
        lines.append("")
        lines.append(f"- Priority: {row['priority']}")
        lines.append(f"- URL: {build_url(row)}")
        lines.append(f"- Notes: {row['notes']}")
        lines.append("")
    output.write_text("\n".join(lines), encoding="utf-8")


def write_bid_queue(rows: list[dict[str, str]], output: Path) -> None:
    bid_rows = []
    today = date.today()
    follow_up = today + timedelta(days=1)
    for row in rows:
        if row["category"] != "fixed_service":
            continue
        proposal = PROPOSALS.get(row["query"], "Use the fixed-service bid pack and tailor the first sentence to the buyer's task.")
        bid_rows.append(
            {
                "date": today.isoformat(),
                "platform": row["platform"],
                "query": row["query"],
                "search_url": build_url(row),
                "target_price": "$99-$149",
                "proposal": proposal,
                "status": "not_started",
                "follow_up_date": follow_up.isoformat(),
                "notes": row["notes"],
            }
        )

    bid_rows = merge_existing_rows(bid_rows, read_csv(output), ["platform", "query"])

    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["date", "platform", "query", "search_url", "target_price", "proposal", "status", "follow_up_date", "notes"],
        )
        writer.writeheader()
        writer.writerows(bid_rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate search links and fixed-service bid queue.")
    parser.add_argument("--queries", default="search_queries.csv")
    parser.add_argument("--links", default="generated_search_links.md")
    parser.add_argument("--bid-queue", default="bid_queue.csv")
    args = parser.parse_args()

    rows = read_queries(Path(args.queries))
    write_markdown(rows, Path(args.links))
    write_bid_queue(rows, Path(args.bid_queue))
    print(f"wrote {args.links} and {args.bid_queue}")


if __name__ == "__main__":
    main()
