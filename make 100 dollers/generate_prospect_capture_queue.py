#!/usr/bin/env python3
"""Generate prospect capture slots from today's outbound search batch."""

from __future__ import annotations

import argparse
import csv
from datetime import date, timedelta
from pathlib import Path

from queue_utils import merge_existing_rows, read_csv


FIELDS = [
    "date",
    "capture_row",
    "outbound_row",
    "slot",
    "offer",
    "price",
    "platform",
    "prospect_type",
    "search_query",
    "search_url",
    "prospect_name",
    "prospect_url",
    "contact_path",
    "personalization_note",
    "message",
    "status",
    "follow_up_date",
    "log_command",
    "notes",
]

PRESERVE_FIELDS = {
    "date",
    "prospect_name",
    "prospect_url",
    "contact_path",
    "personalization_note",
    "status",
    "follow_up_date",
    "notes",
}


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def build_rows(outbound_rows: list[dict[str, str]], slots_per_outbound: int, today: date) -> list[dict[str, str]]:
    follow_up = today + timedelta(days=1)
    rows: list[dict[str, str]] = []
    for outbound in outbound_rows:
        if outbound.get("status") not in {"", "not_started", "sent"}:
            continue
        outbound_row = outbound.get("batch_row", "")
        for slot in range(1, slots_per_outbound + 1):
            capture_row = len(rows) + 1
            rows.append(
                {
                    "date": today.isoformat(),
                    "capture_row": str(capture_row),
                    "outbound_row": outbound_row,
                    "slot": str(slot),
                    "offer": outbound.get("offer", ""),
                    "price": outbound.get("price", ""),
                    "platform": outbound.get("platform", ""),
                    "prospect_type": outbound.get("prospect_type", ""),
                    "search_query": outbound.get("search_query", ""),
                    "search_url": outbound.get("search_url", ""),
                    "prospect_name": "",
                    "prospect_url": "",
                    "contact_path": "",
                    "personalization_note": "",
                    "message": outbound.get("message", ""),
                    "status": "not_started",
                    "follow_up_date": follow_up.isoformat(),
                    "log_command": f'python3 action_logger.py mark-prospect --row {capture_row} --status sent --prospect-name "NAME" --prospect-url "URL" --contact-path "CONTACT_PATH" --personalization-note "WHY_THIS_FITS" --add-tracker-row',
                    "notes": outbound.get("notes", ""),
                }
            )
    return rows


def normalize_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    normalized = []
    for index, row in enumerate(rows, start=1):
        clean = {field: row.get(field, "") for field in FIELDS}
        clean["capture_row"] = str(index)
        clean["log_command"] = f'python3 action_logger.py mark-prospect --row {index} --status sent --prospect-name "NAME" --prospect-url "URL" --contact-path "CONTACT_PATH" --personalization-note "WHY_THIS_FITS" --add-tracker-row'
        normalized.append(clean)
    return normalized


def write_markdown(path: Path, rows: list[dict[str, str]], limit: int) -> None:
    lines = [
        f"# Prospect Capture Queue - {date.today().isoformat()}",
        "",
        "Use this while working `today_outbound_batch.md`. Each row is one real prospect slot found from a search URL. Do not mark it sent until a message/contact form/email has actually been sent.",
        "",
        "## First Slots",
        "",
    ]
    for row in rows[:limit]:
        lines.append(f"### {row['capture_row']}. {row['offer']} - outbound row {row['outbound_row']} - slot {row['slot']}")
        lines.append("")
        lines.append(f"- Search URL: {row['search_url']}")
        lines.append(f"- Prospect type: {row['prospect_type']}")
        lines.append(f"- Status: {row['status']}")
        lines.append(f"- Prospect name: {row['prospect_name'] or 'TBD'}")
        lines.append(f"- Prospect URL: {row['prospect_url'] or 'TBD'}")
        lines.append(f"- Contact path: {row['contact_path'] or 'TBD'}")
        lines.append("")
        lines.append("Message to personalize:")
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
    lines.append("- Use one row per real prospect, not per search result page.")
    lines.append("- Fill `prospect_name`, `prospect_url`, `contact_path`, and `personalization_note` before sending.")
    lines.append("- Personalize the first sentence using a public, relevant detail.")
    lines.append("- Do not scrape private data, buy lists, or send irrelevant bulk spam.")
    lines.append("- Reject any prospect asking for fake checks, crypto, upfront payments, rating/liking tasks, or credentials.")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate direct prospect capture queue.")
    parser.add_argument("--outbound-batch", default="today_outbound_batch.csv")
    parser.add_argument("--csv-output", default="prospect_capture_queue.csv")
    parser.add_argument("--md-output", default="prospect_capture_queue.md")
    parser.add_argument("--slots-per-outbound", type=int, default=2)
    parser.add_argument("--markdown-limit", type=int, default=20)
    args = parser.parse_args()

    output = Path(args.csv_output)
    rows = build_rows(read_csv(Path(args.outbound_batch)), args.slots_per_outbound, date.today())
    rows = merge_existing_rows(rows, read_csv(output), ["outbound_row", "slot"], PRESERVE_FIELDS)
    rows = normalize_rows(rows)
    write_csv(output, rows)
    write_markdown(Path(args.md_output), rows, args.markdown_limit)
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
