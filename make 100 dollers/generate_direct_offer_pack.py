#!/usr/bin/env python3
"""Generate direct same-day offer materials and outreach queue."""

from __future__ import annotations

import argparse
import csv
from datetime import date, timedelta
from pathlib import Path

from queue_utils import merge_existing_rows
from route_score import load_profile


QUEUE_FIELDS = [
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


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def flag(value: str) -> bool:
    return (value or "").strip().lower() in {"yes", "true", "1"}


def eligible_rows(rows: list[dict[str, str]], profile: dict[str, float]) -> list[dict[str, str]]:
    remote_only = profile.get("remote_only", 1) >= 1
    can_local = profile.get("can_do_local_service", 0) > 0 or profile.get("physical_labor_ok", 0) > 0
    eligible = []
    for row in rows:
        if flag(row.get("remote_ok", "")):
            eligible.append(row)
            continue
        if not remote_only and can_local and flag(row.get("local_ok", "")):
            eligible.append(row)
    eligible.sort(key=lambda row: int(row.get("priority", "99")))
    return eligible


def queue_rows(rows: list[dict[str, str]], today: date) -> list[dict[str, str]]:
    follow_up = today + timedelta(days=1)
    queue = []
    for row in rows:
        queue.append(
            {
                "date": today.isoformat(),
                "offer": row["offer"],
                "audience": row["audience"],
                "channel": row["channel"],
                "price": row["price"],
                "message": row["message"],
                "status": "not_started",
                "follow_up_date": follow_up.isoformat(),
                "notes": row["notes"],
            }
        )
    return queue


def write_pack(output: Path, rows: list[dict[str, str]], today: date) -> None:
    follow_up = today + timedelta(days=1)
    lines: list[str] = []
    lines.append(f"# Direct $149 Offer Pack - {today.isoformat()}")
    lines.append("")
    lines.append("Use this when platform approval, marketplace ranking, or payout delay is slowing the path to a verified $100 net day.")
    lines.append("")
    lines.append("## Rule")
    lines.append("")
    lines.append("Sell one narrow $149 rush service. Confirm scope before starting. Log the message, reply, booking, payment, and proof.")
    lines.append("")
    lines.append("Before accepting a job, open `fulfillment_kits.md` and use the matching deliverable template.")
    lines.append("If the prospect asks for examples, send the matching sample from `portfolio_proof_packet.md`. If they ask how to start, use `reply_to_payment_playbook.md`.")
    lines.append("")

    for index, row in enumerate(rows, start=1):
        lines.append(f"## {index}. {row['offer']}")
        lines.append("")
        lines.append(f"- Audience: {row['audience']}")
        lines.append(f"- Channels: {row['channel']}")
        lines.append(f"- Price: {row['price']}")
        lines.append(f"- Turnaround: {row['turnaround']}")
        lines.append(f"- Deliverable: {row['deliverable']}")
        lines.append(f"- Proof asset: `{row['proof_asset']}`")
        lines.append("")
        lines.append("Message:")
        lines.append("")
        lines.append("```text")
        lines.append(row["message"])
        lines.append("```")
        lines.append("")

    lines.append("## Posting Copy")
    lines.append("")
    lines.append("```text")
    lines.append("I have one $149 rush slot today for a narrow business cleanup task: spreadsheet cleanup, checkout/signup QA, AI-content fact-checking, or targeted lead research. I confirm scope before starting, keep the deliverable fixed, and send clear notes on what changed. Reply with the file/link/topic and what outcome you need.")
    lines.append("```")
    lines.append("")

    lines.append("## Logging")
    lines.append("")
    lines.append("```bash")
    lines.append("python3 action_logger.py mark-direct --row 1 --status sent --note \"CONTACT_OR_GROUP\" --add-tracker-row")
    lines.append(f"python3 action_logger.py log-action --channel \"Direct offer\" --platform \"Warm contact\" --action \"Sent $149 rush offer\" --offer \"Spreadsheet cleanup rush\" --expected-pay 149 --status sent --next-follow-up {follow_up.isoformat()}")
    lines.append("python3 action_logger.py log-income --channel \"Direct offer\" --platform \"Warm contact\" --offer \"Spreadsheet cleanup rush\" --gross 149 --net 109.57 --hours 3 --paid")
    lines.append("python3 action_logger.py log-evidence --channel \"Direct offer\" --platform \"Warm contact\" --offer \"Spreadsheet cleanup rush\" --evidence-type \"payment receipt\" --evidence-reference \"receipt-or-transaction-id\" --gross 149 --net 109.57 --hours 3")
    lines.append("```")
    lines.append("")

    lines.append("## Fulfillment Kit")
    lines.append("")
    lines.append("- Website QA: `deliverables/website_qa_report_template.md`")
    lines.append("- Spreadsheet cleanup: `deliverables/spreadsheet_cleanup_change_log.md`")
    lines.append("- Small automation or bug triage: `deliverables/automation_triage_report.md`")
    lines.append("- AI content fact-checking: `deliverables/content_fact_check_report.md`")
    lines.append("- Lead research: `deliverables/lead_research_template.csv`")
    lines.append("")

    lines.append("## Safety")
    lines.append("")
    lines.append("- Do not accept checks from strangers for direct work.")
    lines.append("- Do not buy equipment, gift cards, crypto, inventory, or software to unlock a job.")
    lines.append("- Do not ask for passwords; have the client type them.")
    lines.append("- For local work, use public/safe meeting norms and do not take work outside your ability, tools, or insurance comfort.")
    lines.append("")
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate direct same-day offer materials.")
    parser.add_argument("--templates", default="direct_offer_templates.csv")
    parser.add_argument("--profile", default="user_profile_template.csv")
    parser.add_argument("--pack", default="direct_offer_pack.md")
    parser.add_argument("--queue", default="direct_outreach_queue.csv")
    args = parser.parse_args()

    today = date.today()
    rows = eligible_rows(read_csv(Path(args.templates)), load_profile(Path(args.profile)))
    write_pack(Path(args.pack), rows, today)
    queued = merge_existing_rows(queue_rows(rows, today), read_csv(Path(args.queue)), ["offer"])
    write_csv(Path(args.queue), queued, QUEUE_FIELDS)
    print(f"wrote {args.queue}")


if __name__ == "__main__":
    main()
