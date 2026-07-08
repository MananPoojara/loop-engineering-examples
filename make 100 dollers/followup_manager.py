#!/usr/bin/env python3
"""Generate due follow-ups and conversion metrics for the $100/day system."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from datetime import date, datetime
from pathlib import Path


ACTIVE_STATUSES = {"sent", "applied", "submitted", "reply", "replied", "interview", "booked", "pending"}
CLOSED_STATUSES = {"paid", "completed", "rejected", "declined", "scam", "below_floor", "withdrawn"}
REPLY_STATUSES = {"reply", "replied", "interview", "booked", "paid", "completed"}
BOOKED_STATUSES = {"booked", "paid", "completed"}
PAID_STATUSES = {"paid", "completed"}


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def parse_date(value: str) -> date | None:
    value = (value or "").strip()
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def clean_status(value: str) -> str:
    return (value or "").strip().lower()


def due_bid_rows(rows: list[dict[str, str]], today: date) -> list[tuple[int, dict[str, str]]]:
    due = []
    for index, row in enumerate(rows, start=1):
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("follow_up_date", ""))
        if follow_up and follow_up <= today and status in ACTIVE_STATUSES:
            due.append((index, row))
    return due


def due_tracker_rows(rows: list[dict[str, str]], today: date) -> list[tuple[int, dict[str, str]]]:
    due = []
    for index, row in enumerate(rows, start=1):
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("next_follow_up", ""))
        if follow_up and follow_up <= today and status not in CLOSED_STATUSES and status != "not_started":
            due.append((index, row))
    return due


def due_direct_rows(rows: list[dict[str, str]], today: date) -> list[tuple[int, dict[str, str]]]:
    due = []
    for index, row in enumerate(rows, start=1):
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("follow_up_date", ""))
        if follow_up and follow_up <= today and status in ACTIVE_STATUSES:
            due.append((index, row))
    return due


def due_prospect_rows(rows: list[dict[str, str]], today: date) -> list[tuple[int, dict[str, str]]]:
    due = []
    for index, row in enumerate(rows, start=1):
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("follow_up_date", ""))
        if follow_up and follow_up <= today and status in ACTIVE_STATUSES:
            due.append((index, row))
    return due


def rate(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return "0.0%"
    return f"{(numerator / denominator) * 100:.1f}%"


def write_followups(
    output: Path,
    bid_due: list[tuple[int, dict[str, str]]],
    tracker_due: list[tuple[int, dict[str, str]]],
    direct_due: list[tuple[int, dict[str, str]]],
    prospect_due: list[tuple[int, dict[str, str]]],
    today: date,
) -> None:
    lines: list[str] = []
    lines.append(f"# Follow-Up Queue - {today.isoformat()}")
    lines.append("")
    lines.append("Follow up only on real proposals, applications, and replies. If there is no due follow-up, send more first-touch bids from `execution_sprint.md`.")
    lines.append("")

    lines.append("## Bid Follow-Ups")
    lines.append("")
    if not bid_due:
        lines.append("- No due bid follow-ups.")
    for row_number, row in bid_due:
        lines.append(f"- Row {row_number}: {row.get('platform', '')} - {row.get('query', '')}")
        lines.append(f"  Message: Quick follow-up on my proposal for `{row.get('query', '')}`. I can keep the scope fixed at {row.get('target_price', '')} and deliver a clean first version within the agreed window.")
    lines.append("")

    lines.append("## Direct Offer Follow-Ups")
    lines.append("")
    if not direct_due:
        lines.append("- No due direct-offer follow-ups.")
    for row_number, row in direct_due:
        lines.append(f"- Row {row_number}: {row.get('offer', '')} - {row.get('audience', '')}")
        lines.append(f"  Message: Quick follow-up. I still have one {row.get('price', '$149')} rush slot for `{row.get('offer', '')}`. Send the file/link/details and I will confirm scope before starting.")
    lines.append("")

    lines.append("## Prospect Follow-Ups")
    lines.append("")
    if not prospect_due:
        lines.append("- No due named-prospect follow-ups.")
    for row_number, row in prospect_due:
        prospect = row.get("prospect_name", "") or row.get("contact_path", "") or row.get("prospect_url", "")
        lines.append(f"- Row {row_number}: {prospect} - {row.get('offer', '')}")
        lines.append(f"  Message: Quick follow-up on my {row.get('price', '$149')} `{row.get('offer', '')}` note. If useful, send the file/link/path and I will confirm the exact scope before starting.")
        lines.append(f"  Log after follow-up: `python3 action_logger.py mark-prospect --row {row_number} --status sent --note \"followed up\" --add-tracker-row`")
    lines.append("")

    lines.append("## Tracker Follow-Ups")
    lines.append("")
    if not tracker_due:
        lines.append("- No due tracker follow-ups.")
    for row_number, row in tracker_due:
        lines.append(f"- Row {row_number}: {row.get('platform_or_contact', '')} - {row.get('action', '')}")
        lines.append("  Next message: Ask whether there is a decision, next step, missing information, or a paid task available now.")
    lines.append("")

    lines.append("## Logging After Follow-Up")
    lines.append("")
    lines.append("- If a reply arrives, set status to `reply` or append a tracker row with `action_logger.py log-action`.")
    lines.append("- If the work is booked, log expected gross/net, hours, and follow-up date.")
    lines.append("- If paid, log both income and evidence; dashboard completion depends on `evidence_log.csv`.")
    lines.append("")
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")


def write_conversion_dashboard(
    output: Path,
    bid_rows: list[dict[str, str]],
    direct_rows: list[dict[str, str]],
    outbound_rows: list[dict[str, str]],
    prospect_rows: list[dict[str, str]],
    tracker_rows: list[dict[str, str]],
    evidence_rows: list[dict[str, str]],
    today: date,
) -> None:
    bid_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in bid_rows)
    direct_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in direct_rows)
    outbound_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in outbound_rows)
    prospect_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in prospect_rows)
    tracker_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in tracker_rows)
    sent_or_more = sum(count for status, count in bid_statuses.items() if status != "not_started")
    replies = sum(bid_statuses.get(status, 0) for status in REPLY_STATUSES)
    booked = sum(bid_statuses.get(status, 0) for status in BOOKED_STATUSES)
    paid = sum(bid_statuses.get(status, 0) for status in PAID_STATUSES)
    direct_sent_or_more = sum(count for status, count in direct_statuses.items() if status != "not_started")
    direct_replies = sum(direct_statuses.get(status, 0) for status in REPLY_STATUSES)
    direct_booked = sum(direct_statuses.get(status, 0) for status in BOOKED_STATUSES)
    direct_paid = sum(direct_statuses.get(status, 0) for status in PAID_STATUSES)
    outbound_sent_or_more = sum(count for status, count in outbound_statuses.items() if status != "not_started")
    outbound_replies = sum(outbound_statuses.get(status, 0) for status in REPLY_STATUSES)
    outbound_booked = sum(outbound_statuses.get(status, 0) for status in BOOKED_STATUSES)
    outbound_paid = sum(outbound_statuses.get(status, 0) for status in PAID_STATUSES)
    prospect_progressed = sum(count for status, count in prospect_statuses.items() if status != "not_started")
    prospect_replies = sum(prospect_statuses.get(status, 0) for status in REPLY_STATUSES)
    prospect_booked = sum(prospect_statuses.get(status, 0) for status in BOOKED_STATUSES)
    prospect_paid = sum(prospect_statuses.get(status, 0) for status in PAID_STATUSES)
    evidence_verified = [row for row in evidence_rows if clean_status(row.get("status", "")) == "verified"]

    lines: list[str] = []
    lines.append(f"# Conversion Dashboard - {today.isoformat()}")
    lines.append("")
    lines.append("## Bid Funnel")
    lines.append("")
    lines.append(f"- Bid rows: {len(bid_rows)}")
    lines.append(f"- Sent or progressed: {sent_or_more}")
    lines.append(f"- Replies: {replies} ({rate(replies, sent_or_more)})")
    lines.append(f"- Booked: {booked} ({rate(booked, sent_or_more)})")
    lines.append(f"- Paid: {paid} ({rate(paid, sent_or_more)})")
    lines.append("")
    for status, count in bid_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")

    lines.append("## Direct Offer Funnel")
    lines.append("")
    lines.append(f"- Direct rows: {len(direct_rows)}")
    lines.append(f"- Sent or progressed: {direct_sent_or_more}")
    lines.append(f"- Replies: {direct_replies} ({rate(direct_replies, direct_sent_or_more)})")
    lines.append(f"- Booked: {direct_booked} ({rate(direct_booked, direct_sent_or_more)})")
    lines.append(f"- Paid: {direct_paid} ({rate(direct_paid, direct_sent_or_more)})")
    lines.append("")
    for status, count in direct_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")

    lines.append("## Outbound Batch Funnel")
    lines.append("")
    lines.append(f"- Outbound rows: {len(outbound_rows)}")
    lines.append(f"- Sent or progressed: {outbound_sent_or_more}")
    lines.append(f"- Replies: {outbound_replies} ({rate(outbound_replies, outbound_sent_or_more)})")
    lines.append(f"- Booked: {outbound_booked} ({rate(outbound_booked, outbound_sent_or_more)})")
    lines.append(f"- Paid: {outbound_paid} ({rate(outbound_paid, outbound_sent_or_more)})")
    lines.append("")
    for status, count in outbound_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")

    lines.append("## Named Prospect Funnel")
    lines.append("")
    lines.append(f"- Prospect rows: {len(prospect_rows)}")
    lines.append(f"- Sent or progressed: {prospect_progressed}")
    lines.append(f"- Replies: {prospect_replies} ({rate(prospect_replies, prospect_progressed)})")
    lines.append(f"- Booked: {prospect_booked} ({rate(prospect_booked, prospect_progressed)})")
    lines.append(f"- Paid: {prospect_paid} ({rate(prospect_paid, prospect_progressed)})")
    lines.append("")
    for status, count in prospect_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")

    lines.append("## Tracker Funnel")
    lines.append("")
    for status, count in tracker_statuses.most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")

    lines.append("## Evidence")
    lines.append("")
    lines.append(f"- Evidence rows: {len(evidence_rows)}")
    lines.append(f"- Verified evidence rows: {len(evidence_verified)}")
    lines.append("")

    lines.append("## Decision Rules")
    lines.append("")
    lines.append("- If sent proposals have no replies after 10 attempts, change the first sentence and target narrower urgent jobs.")
    lines.append("- If replies do not book, simplify scope and quote one fixed deliverable.")
    lines.append("- If jobs book but do not clear $100 net, raise the package price or bundle two same-day jobs.")
    lines.append("- If verified evidence reaches $100 net for one day, repeat the exact channel before exploring new ones.")
    lines.append("")
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate follow-up and conversion files.")
    parser.add_argument("--bid-queue", default="bid_queue.csv")
    parser.add_argument("--direct-queue", default="direct_outreach_queue.csv")
    parser.add_argument("--outbound-batch", default="today_outbound_batch.csv")
    parser.add_argument("--prospect-queue", default="prospect_capture_queue.csv")
    parser.add_argument("--tracker", default="daily_execution_tracker.csv")
    parser.add_argument("--evidence-log", default="evidence_log.csv")
    parser.add_argument("--followups", default="follow_up_queue.md")
    parser.add_argument("--conversion", default="conversion_dashboard.md")
    args = parser.parse_args()

    today = date.today()
    bid_rows = read_csv(Path(args.bid_queue))
    direct_rows = read_csv(Path(args.direct_queue))
    outbound_rows = read_csv(Path(args.outbound_batch))
    prospect_rows = read_csv(Path(args.prospect_queue))
    tracker_rows = read_csv(Path(args.tracker))
    evidence_rows = read_csv(Path(args.evidence_log))
    write_followups(
        Path(args.followups),
        due_bid_rows(bid_rows, today),
        due_tracker_rows(tracker_rows, today),
        due_direct_rows(direct_rows, today),
        due_prospect_rows(prospect_rows, today),
        today,
    )
    write_conversion_dashboard(Path(args.conversion), bid_rows, direct_rows, outbound_rows, prospect_rows, tracker_rows, evidence_rows, today)


if __name__ == "__main__":
    main()
