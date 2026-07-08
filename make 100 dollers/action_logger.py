#!/usr/bin/env python3
"""Log bids, applications, and income for the $100/day tracker."""

from __future__ import annotations

import argparse
import csv
from datetime import date, timedelta
from pathlib import Path


TRACKER_FIELDS = [
    "date",
    "channel",
    "platform_or_contact",
    "action",
    "target_job_or_offer",
    "price_or_expected_pay",
    "status",
    "next_follow_up",
    "actual_gross",
    "actual_net",
    "hours",
    "miles",
    "notes",
]

EVIDENCE_FIELDS = [
    "date",
    "paid_date",
    "channel",
    "platform_or_contact",
    "offer",
    "evidence_type",
    "evidence_reference",
    "gross",
    "net",
    "hours",
    "status",
    "verified_by",
    "notes",
]


DIRECT_FIELDS = [
    "date",
    "offer",
    "audience",
    "channel",
    "price",
    "message",
    "status",
    "follow_up_date",
    "notes",
]


OUTBOUND_FIELDS = [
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

APPLICATION_FIELDS = [
    "date",
    "source_type",
    "platform",
    "signup_or_info_url",
    "action",
    "target_pay_path",
    "source_health_status",
    "source_health_note",
    "source_health_final_url",
    "status",
    "follow_up_date",
    "log_command",
    "notes",
]

PROSPECT_FIELDS = [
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


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def append_tracker(path: Path, row: dict[str, str]) -> None:
    rows = read_csv(path) if path.exists() else []
    rows.append({field: row.get(field, "") for field in TRACKER_FIELDS})
    write_csv(path, rows, TRACKER_FIELDS)


def append_evidence(path: Path, row: dict[str, str]) -> None:
    rows = read_csv(path) if path.exists() else []
    rows.append({field: row.get(field, "") for field in EVIDENCE_FIELDS})
    write_csv(path, rows, EVIDENCE_FIELDS)


def append_note(row: dict[str, str], note: str) -> None:
    if not note:
        return
    existing = row.get("notes", "")
    row["notes"] = f"{existing} | {note}" if existing else note


def rollup_prospect_to_parent_rows(args: argparse.Namespace, prospect_row: dict[str, str]) -> None:
    outbound_row_number = int(prospect_row.get("outbound_row", "0") or 0)
    if not outbound_row_number:
        return

    outbound_path = Path(args.outbound_batch)
    outbound_rows = read_csv(outbound_path)
    outbound_index = outbound_row_number - 1
    if not 0 <= outbound_index < len(outbound_rows):
        return

    outbound_row = outbound_rows[outbound_index]
    if outbound_row.get("status") == "not_started" or args.status in {"reply", "replied", "booked", "paid", "completed", "rejected", "declined", "scam"}:
        outbound_row["status"] = args.status
    append_note(
        outbound_row,
        f"prospect_row_{args.row}: {prospect_row.get('prospect_name') or prospect_row.get('contact_path') or prospect_row.get('prospect_url') or 'named prospect'}",
    )
    write_csv(outbound_path, outbound_rows, list(outbound_rows[0].keys()))

    direct_row_number = int(outbound_row.get("offer_row", "0") or 0)
    if not direct_row_number:
        return

    direct_path = Path(args.direct_queue)
    direct_rows = read_csv(direct_path)
    direct_index = direct_row_number - 1
    if not 0 <= direct_index < len(direct_rows):
        return

    direct_row = direct_rows[direct_index]
    if direct_row.get("status") == "not_started" or args.status in {"reply", "replied", "booked", "paid", "completed", "rejected", "declined", "scam"}:
        direct_row["status"] = args.status
    if args.follow_up_date:
        direct_row["follow_up_date"] = args.follow_up_date
    append_note(
        direct_row,
        f"prospect_row_{args.row}: {prospect_row.get('prospect_name') or prospect_row.get('contact_path') or prospect_row.get('prospect_url') or 'named prospect'}",
    )
    write_csv(direct_path, direct_rows, list(direct_rows[0].keys()))


def mark_bid(args: argparse.Namespace) -> None:
    path = Path(args.bid_queue)
    rows = read_csv(path)
    index = args.row - 1
    if index < 0 or index >= len(rows):
        raise SystemExit(f"bid row {args.row} out of range; queue has {len(rows)} rows")

    row = rows[index]
    row["status"] = args.status
    append_note(row, args.note)
    if args.follow_up_date:
        row["follow_up_date"] = args.follow_up_date
    write_csv(path, rows, list(rows[0].keys()))

    if args.add_tracker_row:
        append_tracker(
            Path(args.tracker),
            {
                "date": args.date,
                "channel": "Freelance service",
                "platform_or_contact": row["platform"],
                "action": f"Bid sent: {row['query']}",
                "target_job_or_offer": row["query"],
                "price_or_expected_pay": row["target_price"],
                "status": args.status,
                "next_follow_up": row.get("follow_up_date", ""),
                "notes": row.get("notes", ""),
            },
        )

    print(f"updated bid row {args.row} to {args.status}")


def mark_direct(args: argparse.Namespace) -> None:
    path = Path(args.direct_queue)
    rows = read_csv(path)
    index = args.row - 1
    if index < 0 or index >= len(rows):
        raise SystemExit(f"direct row {args.row} out of range; queue has {len(rows)} rows")

    row = rows[index]
    row["status"] = args.status
    append_note(row, args.note)
    if args.follow_up_date:
        row["follow_up_date"] = args.follow_up_date
    write_csv(path, rows, list(rows[0].keys()))

    if args.add_tracker_row:
        append_tracker(
            Path(args.tracker),
            {
                "date": args.date,
                "channel": "Direct offer",
                "platform_or_contact": row["channel"],
                "action": f"Direct offer sent: {row['offer']}",
                "target_job_or_offer": row["offer"],
                "price_or_expected_pay": row["price"],
                "status": args.status,
                "next_follow_up": row.get("follow_up_date", ""),
                "notes": row.get("notes", ""),
            },
        )

    print(f"updated direct row {args.row} to {args.status}")


def mark_outbound(args: argparse.Namespace) -> None:
    path = Path(args.outbound_batch)
    rows = read_csv(path)
    index = args.row - 1
    if index < 0 or index >= len(rows):
        raise SystemExit(f"outbound row {args.row} out of range; batch has {len(rows)} rows")

    row = rows[index]
    row["status"] = args.status
    append_note(row, args.note)
    write_csv(path, rows, list(rows[0].keys()))

    direct_row_number = int(row.get("offer_row", "0") or 0)
    if direct_row_number:
        direct_path = Path(args.direct_queue)
        direct_rows = read_csv(direct_path)
        direct_index = direct_row_number - 1
        if 0 <= direct_index < len(direct_rows):
            direct_row = direct_rows[direct_index]
            if direct_row.get("status") == "not_started":
                direct_row["status"] = args.status
            if args.note:
                existing = direct_row.get("notes", "")
                direct_row["notes"] = f"{existing} | outbound_row_{args.row}: {args.note}" if existing else f"outbound_row_{args.row}: {args.note}"
            write_csv(direct_path, direct_rows, list(direct_rows[0].keys()))

    if args.add_tracker_row:
        append_tracker(
            Path(args.tracker),
            {
                "date": args.date,
                "channel": "Direct offer",
                "platform_or_contact": row.get("platform", ""),
                "action": f"Outbound sent: {row.get('offer', '')}",
                "target_job_or_offer": row.get("search_query", row.get("offer", "")),
                "price_or_expected_pay": row.get("price", ""),
                "status": args.status,
                "next_follow_up": args.follow_up_date,
                "notes": row.get("notes", ""),
            },
        )

    print(f"updated outbound row {args.row} to {args.status}")


def mark_application(args: argparse.Namespace) -> None:
    path = Path(args.application_queue)
    rows = read_csv(path)
    index = args.row - 1
    if index < 0 or index >= len(rows):
        raise SystemExit(f"application row {args.row} out of range; queue has {len(rows)} rows")

    row = rows[index]
    row["status"] = args.status
    append_note(row, args.note)
    if args.follow_up_date:
        row["follow_up_date"] = args.follow_up_date
    write_csv(path, rows, list(rows[0].keys()))

    if args.add_tracker_row:
        append_tracker(
            Path(args.tracker),
            {
                "date": args.date,
                "channel": row.get("source_type", ""),
                "platform_or_contact": row.get("platform", ""),
                "action": row.get("action", ""),
                "target_job_or_offer": row.get("target_pay_path", ""),
                "price_or_expected_pay": "",
                "status": args.status,
                "next_follow_up": row.get("follow_up_date", ""),
                "notes": row.get("notes", ""),
            },
        )

    print(f"updated application row {args.row} to {args.status}")


def mark_prospect(args: argparse.Namespace) -> None:
    path = Path(args.prospect_queue)
    rows = read_csv(path)
    index = args.row - 1
    if index < 0 or index >= len(rows):
        raise SystemExit(f"prospect row {args.row} out of range; queue has {len(rows)} rows")

    row = rows[index]
    row["status"] = args.status
    for field, value in {
        "prospect_name": args.prospect_name,
        "prospect_url": args.prospect_url,
        "contact_path": args.contact_path,
        "personalization_note": args.personalization_note,
    }.items():
        if value:
            row[field] = value
    if args.note:
        append_note(row, args.note)
    if args.follow_up_date:
        row["follow_up_date"] = args.follow_up_date
    write_csv(path, rows, list(rows[0].keys()))
    rollup_prospect_to_parent_rows(args, row)

    if args.add_tracker_row:
        prospect = row.get("prospect_name") or row.get("contact_path") or row.get("platform", "")
        append_tracker(
            Path(args.tracker),
            {
                "date": args.date,
                "channel": "Direct offer",
                "platform_or_contact": prospect,
                "action": f"Prospect {args.status}: {row.get('offer', '')}",
                "target_job_or_offer": row.get("offer", ""),
                "price_or_expected_pay": row.get("price", ""),
                "status": args.status,
                "next_follow_up": row.get("follow_up_date", ""),
                "notes": " | ".join(
                    item
                    for item in [
                        row.get("platform", ""),
                        row.get("prospect_url", ""),
                        row.get("contact_path", ""),
                        row.get("personalization_note", ""),
                        row.get("notes", ""),
                    ]
                    if item
                ),
            },
        )

    print(f"updated prospect row {args.row} to {args.status}")


def log_action(args: argparse.Namespace) -> None:
    append_tracker(
        Path(args.tracker),
        {
            "date": args.date,
            "channel": args.channel,
            "platform_or_contact": args.platform,
            "action": args.action,
            "target_job_or_offer": args.offer,
            "price_or_expected_pay": args.expected_pay,
            "status": args.status,
            "next_follow_up": args.next_follow_up,
            "actual_gross": args.gross,
            "actual_net": args.net,
            "hours": args.hours,
            "miles": args.miles,
            "notes": args.notes,
        },
    )
    print(f"logged tracker action: {args.platform} - {args.action}")


def log_income(args: argparse.Namespace) -> None:
    append_tracker(
        Path(args.tracker),
        {
            "date": args.date,
            "channel": args.channel,
            "platform_or_contact": args.platform,
            "action": "Income received/booked",
            "target_job_or_offer": args.offer,
            "price_or_expected_pay": args.expected_pay,
            "status": "paid" if args.paid else "booked",
            "actual_gross": args.gross,
            "actual_net": args.net,
            "hours": args.hours,
            "miles": args.miles,
            "notes": args.notes,
        },
    )
    print(f"logged income: gross {args.gross}, net {args.net}")


def log_evidence(args: argparse.Namespace) -> None:
    append_evidence(
        Path(args.evidence_log),
        {
            "date": args.date,
            "paid_date": args.paid_date,
            "channel": args.channel,
            "platform_or_contact": args.platform,
            "offer": args.offer,
            "evidence_type": args.evidence_type,
            "evidence_reference": args.evidence_reference,
            "gross": args.gross,
            "net": args.net,
            "hours": args.hours,
            "status": args.status,
            "verified_by": args.verified_by,
            "notes": args.notes,
        },
    )
    print(f"logged evidence: {args.platform} - {args.offer} - {args.status}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Log $100/day execution evidence.")
    parser.add_argument("--tracker", default="daily_execution_tracker.csv")
    parser.add_argument("--evidence-log", default="evidence_log.csv")
    parser.add_argument("--direct-queue", default="direct_outreach_queue.csv")
    parser.add_argument("--outbound-batch", default="today_outbound_batch.csv")
    parser.add_argument("--application-queue", default="remote_application_queue.csv")
    parser.add_argument("--prospect-queue", default="prospect_capture_queue.csv")
    subparsers = parser.add_subparsers(required=True)

    bid = subparsers.add_parser("mark-bid", help="Update a bid_queue.csv row by 1-based row number")
    bid.add_argument("--bid-queue", default="bid_queue.csv")
    bid.add_argument("--row", type=int, required=True)
    bid.add_argument("--status", default="sent")
    bid.add_argument("--note", default="")
    bid.add_argument("--follow-up-date", default="")
    bid.add_argument("--date", default=date.today().isoformat())
    bid.add_argument("--add-tracker-row", action="store_true")
    bid.set_defaults(func=mark_bid)

    direct = subparsers.add_parser("mark-direct", help="Update a direct_outreach_queue.csv row by 1-based row number")
    direct.add_argument("--row", type=int, required=True)
    direct.add_argument("--status", default="sent")
    direct.add_argument("--note", default="")
    direct.add_argument("--follow-up-date", default="")
    direct.add_argument("--date", default=date.today().isoformat())
    direct.add_argument("--add-tracker-row", action="store_true")
    direct.set_defaults(func=mark_direct)

    outbound = subparsers.add_parser("mark-outbound", help="Update a today_outbound_batch.csv row by 1-based row number")
    outbound.add_argument("--row", type=int, required=True)
    outbound.add_argument("--status", default="sent")
    outbound.add_argument("--note", default="")
    outbound.add_argument("--follow-up-date", default=(date.today() + timedelta(days=1)).isoformat())
    outbound.add_argument("--date", default=date.today().isoformat())
    outbound.add_argument("--add-tracker-row", action="store_true")
    outbound.set_defaults(func=mark_outbound)

    application = subparsers.add_parser("mark-application", help="Update a remote_application_queue.csv row by 1-based row number")
    application.add_argument("--row", type=int, required=True)
    application.add_argument("--status", default="submitted")
    application.add_argument("--note", default="")
    application.add_argument("--follow-up-date", default=(date.today() + timedelta(days=1)).isoformat())
    application.add_argument("--date", default=date.today().isoformat())
    application.add_argument("--add-tracker-row", action="store_true")
    application.set_defaults(func=mark_application)

    prospect = subparsers.add_parser("mark-prospect", help="Update a prospect_capture_queue.csv row by 1-based row number")
    prospect.add_argument("--row", type=int, required=True)
    prospect.add_argument("--status", default="sent")
    prospect.add_argument("--prospect-name", default="")
    prospect.add_argument("--prospect-url", default="")
    prospect.add_argument("--contact-path", default="")
    prospect.add_argument("--personalization-note", default="")
    prospect.add_argument("--note", default="")
    prospect.add_argument("--follow-up-date", default=(date.today() + timedelta(days=1)).isoformat())
    prospect.add_argument("--date", default=date.today().isoformat())
    prospect.add_argument("--add-tracker-row", action="store_true")
    prospect.set_defaults(func=mark_prospect)

    action = subparsers.add_parser("log-action", help="Append an arbitrary tracker action")
    action.add_argument("--date", default=date.today().isoformat())
    action.add_argument("--channel", required=True)
    action.add_argument("--platform", required=True)
    action.add_argument("--action", required=True)
    action.add_argument("--offer", default="")
    action.add_argument("--expected-pay", default="")
    action.add_argument("--status", default="sent")
    action.add_argument("--next-follow-up", default="")
    action.add_argument("--gross", default="")
    action.add_argument("--net", default="")
    action.add_argument("--hours", default="")
    action.add_argument("--miles", default="")
    action.add_argument("--notes", default="")
    action.set_defaults(func=log_action)

    income = subparsers.add_parser("log-income", help="Append booked or paid income")
    income.add_argument("--date", default=date.today().isoformat())
    income.add_argument("--channel", required=True)
    income.add_argument("--platform", required=True)
    income.add_argument("--offer", required=True)
    income.add_argument("--expected-pay", default="")
    income.add_argument("--gross", required=True)
    income.add_argument("--net", required=True)
    income.add_argument("--hours", default="")
    income.add_argument("--miles", default="")
    income.add_argument("--notes", default="")
    income.add_argument("--paid", action="store_true")
    income.set_defaults(func=log_income)

    evidence = subparsers.add_parser("log-evidence", help="Append paid-income proof for dashboard verification")
    evidence.add_argument("--date", default=date.today().isoformat())
    evidence.add_argument("--paid-date", default=date.today().isoformat())
    evidence.add_argument("--channel", required=True)
    evidence.add_argument("--platform", required=True)
    evidence.add_argument("--offer", required=True)
    evidence.add_argument("--evidence-type", required=True, help="Example: platform receipt, bank deposit, cash receipt, client confirmation")
    evidence.add_argument("--evidence-reference", required=True, help="Screenshot path, transaction id, email subject, or other audit reference")
    evidence.add_argument("--gross", required=True)
    evidence.add_argument("--net", required=True)
    evidence.add_argument("--hours", default="")
    evidence.add_argument("--status", default="verified", choices=["verified", "pending", "rejected"])
    evidence.add_argument("--verified-by", default="user")
    evidence.add_argument("--notes", default="")
    evidence.set_defaults(func=log_evidence)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
