#!/usr/bin/env python3
"""Generate a sendable outbound prospect batch for direct $149 offers."""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path
from urllib.parse import quote_plus

from queue_utils import merge_existing_rows


BATCH_FIELDS = [
    "date",
    "batch_row",
    "offer_row",
    "offer",
    "price",
    "platform",
    "prospect_type",
    "search_query",
    "search_url",
    "message",
    "status",
    "log_command",
    "notes",
]


OFFER_KEYWORDS = {
    "AI-assisted website QA rush": [
        "shopify store contact {location}",
        "saas founder signup flow",
        "ecommerce checkout issues",
        "landing page agency contact",
        "online booking website small business",
    ],
    "Spreadsheet cleanup rush": [
        "small business messy spreadsheet",
        "bookkeeper spreadsheet cleanup help",
        "operations manager google sheets cleanup",
        "realtor spreadsheet leads cleanup",
        "coach client spreadsheet cleanup",
    ],
    "Small script or automation triage": [
        "founder repetitive spreadsheet task",
        "small business automation spreadsheet",
        "agency operations automation script",
        "creator workflow automation help",
        "ecommerce csv automation help",
    ],
    "AI content fact-check rush": [
        "agency AI content editing",
        "consultant newsletter AI draft",
        "blog fact check service needed",
        "course creator AI content cleanup",
        "local business blog content {location}",
    ],
    "Lead research rush": [
        "B2B agency lead research",
        "recruiter sourcing spreadsheet",
        "consultant prospect list",
        "local service company sales leads {location}",
        "startup founder lead generation spreadsheet",
    ],
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def read_settings(path: Path) -> dict[str, str]:
    settings = {"location": "United States", "daily_direct_rows": "20", "rows_per_offer": "5"}
    if not path.exists():
        return settings
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            key = row.get("key", "").strip()
            value = row.get("value", "").strip()
            if key and value:
                settings[key] = value
    return settings


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=BATCH_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def row_key(row: dict[str, str]) -> tuple[str, str, str]:
    return (row.get("offer", ""), row.get("platform", ""), row.get("search_query", ""))


def normalize_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    normalized = []
    for index, row in enumerate(rows, start=1):
        clean = {field: row.get(field, "") for field in BATCH_FIELDS}
        clean["batch_row"] = str(index)
        clean["log_command"] = f'python3 action_logger.py mark-outbound --row {index} --status sent --note "CONTACT_OR_GROUP" --add-tracker-row'
        normalized.append(clean)
    return normalized


def keep_progress_rows(new_rows: list[dict[str, str]], existing_rows: list[dict[str, str]], limit: int) -> list[dict[str, str]]:
    progressed = [row for row in existing_rows if row.get("status") and row.get("status") != "not_started"]
    used = {row_key(row) for row in progressed}
    combined = list(progressed)
    for row in new_rows:
        if row_key(row) in used:
            continue
        combined.append(row)
        used.add(row_key(row))
    return normalize_rows(combined[: max(limit, len(progressed))])


def source_score(source: dict[str, str], offer: str) -> int:
    platform = source.get("platform", "")
    if ("Spreadsheet" in offer or "automation" in offer) and platform in {"Google Search", "LinkedIn"}:
        return 0
    if ("Checkout" in offer or "website QA" in offer) and platform in {"Google Maps", "Google Search", "LinkedIn"}:
        return 0
    if "AI content" in offer and platform == "LinkedIn":
        return 0
    if "Lead research" in offer and platform in {"LinkedIn", "Google Search"}:
        return 0
    return int(source.get("priority", "9") or 9)


def source_matches_offer(source: dict[str, str], offer: str) -> bool:
    prospect_type = source.get("prospect_type", "")
    if "Spreadsheet" in offer or "automation" in offer:
        return prospect_type in {
            "small business spreadsheet pain",
            "founders and operators",
            "B2B agencies and recruiters",
        }
    if "Checkout" in offer or "website QA" in offer:
        return prospect_type in {
            "local businesses with booking/order flows",
            "ecommerce stores",
            "founders and operators",
        }
    if "AI content" in offer:
        return prospect_type in {
            "content teams and agencies",
            "founders and operators",
        }
    if "Lead research" in offer:
        return prospect_type in {
            "B2B agencies and recruiters",
            "founders and operators",
        }
    return True


def render_search_url(template: str, query: str) -> str:
    encoded = quote_plus(query)
    path_encoded = quote_plus(query).replace("+", "%20")
    if "google.com/maps/search" in template:
        return template.replace("{query}", path_encoded)
    return template.replace("{query}", encoded)


def build_rows(
    direct_rows: list[dict[str, str]],
    source_rows: list[dict[str, str]],
    settings: dict[str, str],
) -> list[dict[str, str]]:
    location = settings.get("location", "United States")
    daily_limit = int(settings.get("daily_direct_rows", "20"))
    rows_per_offer = int(settings.get("rows_per_offer", "5"))
    today = date.today().isoformat()
    batch_rows: list[dict[str, str]] = []

    for offer_index, offer_row in enumerate(direct_rows, start=1):
        if offer_row.get("status") != "not_started":
            continue
        offer = offer_row["offer"]
        keywords = OFFER_KEYWORDS.get(offer, [f"{offer} {location}"])
        matched_sources = [source for source in source_rows if source_matches_offer(source, offer)]
        sources = sorted(matched_sources or source_rows, key=lambda source: (source_score(source, offer), int(source.get("priority", "9") or 9)))
        for keyword_index, keyword in enumerate(keywords[:rows_per_offer]):
            source = sources[keyword_index % len(sources)]
            query = keyword.replace("{location}", location)
            search_url = render_search_url(source["search_template"], query)
            batch_row_number = len(batch_rows) + 1
            log_command = f'python3 action_logger.py mark-outbound --row {batch_row_number} --status sent --note "CONTACT_OR_GROUP" --add-tracker-row'
            batch_rows.append(
                {
                    "date": today,
                    "batch_row": str(batch_row_number),
                    "offer_row": str(offer_index),
                    "offer": offer,
                    "price": offer_row["price"],
                    "platform": source["platform"],
                    "prospect_type": source["prospect_type"],
                    "search_query": query,
                    "search_url": search_url,
                    "message": offer_row["message"],
                    "status": "not_started",
                    "log_command": log_command,
                    "notes": f"{source['use_case']} | {source['notes']}",
                }
            )
            if len(batch_rows) >= daily_limit:
                return batch_rows

    return batch_rows


def write_markdown(path: Path, rows: list[dict[str, str]], settings: dict[str, str]) -> None:
    lines: list[str] = []
    lines.append(f"# Today Outbound Batch - {date.today().isoformat()}")
    lines.append("")
    lines.append(f"Location setting: `{settings.get('location', 'United States')}`. Edit `prospect_settings.csv` to use your city or metro.")
    lines.append("")
    lines.append("Goal: send real messages to real prospects, then log each sent message. Do not count a row as progress until it is actually sent.")
    lines.append("")
    lines.append("## Batch")
    lines.append("")
    for row in rows:
        lines.append(f"### {row['batch_row']}. {row['offer']} - {row['platform']}")
        lines.append("")
        lines.append(f"- Prospect type: {row['prospect_type']}")
        lines.append(f"- Search query: {row['search_query']}")
        lines.append(f"- Search URL: {row['search_url']}")
        lines.append(f"- Price: {row['price']}")
        lines.append("")
        lines.append("Message:")
        lines.append("")
        lines.append("```text")
        lines.append(row["message"])
        lines.append("```")
        lines.append("")
        lines.append("After sending:")
        lines.append("")
        lines.append("```bash")
        lines.append(row["log_command"])
        lines.append("```")
        lines.append("")

    lines.append("## Rules")
    lines.append("")
    lines.append("- Personalize the first sentence before sending.")
    lines.append("- Do not send to irrelevant people or scraped lists.")
    lines.append("- Use official contact forms, warm contacts, or platform-approved messaging only.")
    lines.append("- Stop immediately on fake-check, crypto, upfront-payment, or rating/liking tasks.")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a direct outbound prospect batch.")
    parser.add_argument("--direct-queue", default="direct_outreach_queue.csv")
    parser.add_argument("--sources", default="prospect_sources.csv")
    parser.add_argument("--settings", default="prospect_settings.csv")
    parser.add_argument("--csv-output", default="today_outbound_batch.csv")
    parser.add_argument("--md-output", default="today_outbound_batch.md")
    args = parser.parse_args()

    settings = read_settings(Path(args.settings))
    existing_rows = read_csv(Path(args.csv_output))
    rows = build_rows(read_csv(Path(args.direct_queue)), read_csv(Path(args.sources)), settings)
    rows = merge_existing_rows(rows, existing_rows, ["offer", "platform", "search_query"])
    rows = keep_progress_rows(rows, existing_rows, int(settings.get("daily_direct_rows", "20")))
    write_csv(Path(args.csv_output), rows)
    write_markdown(Path(args.md_output), rows, settings)
    print(f"wrote {args.csv_output}")


if __name__ == "__main__":
    main()
