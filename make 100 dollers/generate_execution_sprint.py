#!/usr/bin/env python3
"""Generate a focused 90-minute execution sprint from the current queues."""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def fixed_service_rows(rows: list[dict[str, str]], limit: int) -> list[dict[str, str]]:
    return [row for row in rows if row.get("status") == "not_started"][:limit]


def ai_rows(rows: list[dict[str, str]], limit: int) -> list[dict[str, str]]:
    selected = []
    for row in rows:
        if row.get("channel") == "AI training" and row.get("status") == "not_started":
            selected.append(row)
        if len(selected) >= limit:
            break
    return selected


def write_sprint(output: Path, bid_rows: list[dict[str, str]], tracker_rows: list[dict[str, str]]) -> None:
    bids = fixed_service_rows(bid_rows, 6)
    ai_targets = ai_rows(tracker_rows, 4)

    lines: list[str] = []
    lines.append(f"# 90-Minute $100/day Execution Sprint - {date.today().isoformat()}")
    lines.append("")
    lines.append("Goal: produce at least one real-world signal today: sent proposal, submitted application, qualified reply, booked call, paid task, or rejected bad opportunity.")
    lines.append("")
    lines.append("## Block 1: Fixed-Service Bids - 45 minutes")
    lines.append("")
    lines.append("Send these first. Tailor the first sentence to the buyer's exact task before submitting.")
    lines.append("")
    for index, row in enumerate(bids, start=1):
        lines.append(f"### Bid {index}: {row['platform']} - {row['query']}")
        lines.append("")
        lines.append(f"- Search URL: {row['search_url']}")
        lines.append(f"- Target price: {row['target_price']}")
        lines.append(f"- Proposal: {row['proposal']}")
        lines.append("- After sending: update `bid_queue.csv` status to `sent` and add the job URL in notes.")
        lines.append("")

    lines.append("## Block 2: AI Training Applications - 30 minutes")
    lines.append("")
    for index, row in enumerate(ai_targets, start=1):
        lines.append(f"{index}. {row['platform_or_contact']} - {row['action']} - {row['price_or_expected_pay']}")
        lines.append(f"   - Note: {row['notes']}")
        lines.append("")

    lines.append("## Block 3: Log and Follow Up - 15 minutes")
    lines.append("")
    lines.append("- Update `daily_execution_tracker.csv` for every application or proposal sent.")
    lines.append("- If a reply asks for price, quote the fixed package from `fixed_service_bid_pack.md`.")
    lines.append("- If a route requires driving, resale inventory, or platform fees, run `net_profit_calculator.py` first.")
    lines.append("- Regenerate `progress_dashboard.md` after logging.")
    lines.append("")
    lines.append("## Stop Conditions")
    lines.append("")
    lines.append("- Stop any opportunity that asks for upfront payment, fake checks, crypto, app optimization, liking/rating tasks, or off-platform payment before trust exists.")
    lines.append("- Stop any job below the hourly floor unless it is a deliberate short filler task.")
    lines.append("")

    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a 90-minute execution sprint.")
    parser.add_argument("--bid-queue", default="bid_queue.csv")
    parser.add_argument("--tracker", default="daily_execution_tracker.csv")
    parser.add_argument("--output", default="execution_sprint.md")
    args = parser.parse_args()

    write_sprint(Path(args.output), read_csv(Path(args.bid_queue)), read_csv(Path(args.tracker)))


if __name__ == "__main__":
    main()

