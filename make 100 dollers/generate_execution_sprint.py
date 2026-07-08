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


def ai_rows(rows: list[dict[str, str]], limit: int) -> list[tuple[int, dict[str, str]]]:
    selected = []
    for row_number, row in enumerate(rows, start=1):
        if row.get("source_type") == "AI training" and row.get("status") == "not_started":
            selected.append((row_number, row))
        if len(selected) >= limit:
            break
    return selected


def outbound_rows(rows: list[dict[str, str]], limit: int) -> list[dict[str, str]]:
    return [row for row in rows if row.get("status") == "not_started"][:limit]


def write_sprint(
    output: Path,
    outbound_batch: list[dict[str, str]],
    bid_rows: list[dict[str, str]],
    application_rows: list[dict[str, str]],
) -> None:
    outbound = outbound_rows(outbound_batch, 5)
    bids = fixed_service_rows(bid_rows, 4)
    ai_targets = ai_rows(application_rows, 3)

    lines: list[str] = []
    lines.append(f"# 90-Minute $100/day Execution Sprint - {date.today().isoformat()}")
    lines.append("")
    lines.append("Goal: produce at least one real-world signal today: sent proposal, submitted application, qualified reply, booked call, paid task, or rejected bad opportunity.")
    lines.append("")
    lines.append("## Block 1: Direct Outbound - 35 minutes")
    lines.append("")
    lines.append("Send these first. This is the fastest laptop-only lane because it does not wait for platform ranking or approval. Use `prospect_capture_queue.md` to record the specific person/business before sending.")
    lines.append("")
    for row in outbound:
        lines.append(f"### Outbound {row['batch_row']}: {row['offer']} - {row['platform']}")
        lines.append("")
        lines.append(f"- Search URL: {row.get('search_url', '')}")
        lines.append(f"- Prospect type: {row.get('prospect_type', '')}")
        lines.append(f"- Message: {row.get('message', '')}")
        lines.append(f"- After sending: `{row.get('log_command', '')}`")
        lines.append("")

    lines.append("## Block 2: Fixed-Service Bids - 25 minutes")
    lines.append("")
    for index, row in enumerate(bids, start=1):
        lines.append(f"### Bid {index}: {row['platform']} - {row['query']}")
        lines.append("")
        lines.append(f"- Search URL: {row['search_url']}")
        lines.append(f"- Target price: {row['target_price']}")
        lines.append(f"- Proposal: {row['proposal']}")
        lines.append("- After sending: update `bid_queue.csv` status to `sent` and add the job URL in notes.")
        lines.append("")

    lines.append("## Block 3: AI Training Applications - 20 minutes")
    lines.append("")
    lines.append("Open `application_answer_pack.md` first. Use it for truthful draft answers and assessment guardrails.")
    lines.append("")
    for index, (row_number, row) in enumerate(ai_targets, start=1):
        lines.append(f"{index}. Application row {row_number}: {row['platform']} - {row['action']} - {row['source_health_status']}")
        lines.append(f"   - $100/day path: {row['target_pay_path']}")
        lines.append(f"   - Note: {row['notes']}")
        lines.append("")

    lines.append("## Block 4: Log and Follow Up - 10 minutes")
    lines.append("")
    lines.append("- Update `daily_execution_tracker.csv` for every application or proposal sent.")
    lines.append("- If a reply asks for examples, send the matching sample from `portfolio_proof_packet.md`.")
    lines.append("- If a reply asks for price or next steps, open `reply_to_payment_playbook.md` and `fulfillment_kits.md` before accepting.")
    lines.append("- If a route requires anything outside laptop + internet + Codex/Claude, reject or defer it.")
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
    parser.add_argument("--outbound-batch", default="today_outbound_batch.csv")
    parser.add_argument("--bid-queue", default="bid_queue.csv")
    parser.add_argument("--application-queue", default="remote_application_queue.csv")
    parser.add_argument("--output", default="execution_sprint.md")
    args = parser.parse_args()

    write_sprint(Path(args.output), read_csv(Path(args.outbound_batch)), read_csv(Path(args.bid_queue)), read_csv(Path(args.application_queue)))


if __name__ == "__main__":
    main()
