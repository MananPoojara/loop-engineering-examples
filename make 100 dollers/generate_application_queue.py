#!/usr/bin/env python3
"""Generate a laptop-only application queue for AI training and paid research."""

from __future__ import annotations

import argparse
import csv
from datetime import date, timedelta
from pathlib import Path

from queue_utils import merge_existing_rows, read_csv


APPLICATION_TYPES = {
    "AI tasks",
    "AI training",
    "Expert network",
    "Paid research",
    "Paid testing",
    "Remote customer support",
}

PLATFORM_ORDER = {
    "DataAnnotation": 1,
    "Outlier": 2,
    "Mindrift": 3,
    "Appen": 4,
    "TELUS Digital AI Community": 5,
    "OneForma": 6,
    "RWS TrainAI": 7,
    "Welo Data": 8,
    "Welocalize/Welo jobs": 9,
    "Alignerr": 10,
    "Mercor Experts": 11,
    "Remotasks data science experts": 12,
    "Remotasks chatbot training": 13,
    "Remotasks": 14,
    "GLG Experts": 15,
    "Guidepoint Advisors": 16,
    "Maven Consultant": 17,
    "Atheneum Expert Network": 18,
    "NewtonX Professionals": 19,
    "VISASQ Coleman Experts": 20,
    "Third Bridge Experts": 21,
    "User Interviews": 30,
    "Respondent": 31,
    "UserTesting": 32,
    "Prolific": 33,
    "CloudResearch Connect": 34,
}

QUEUE_FIELDS = [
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

HEALTH_ORDER = {
    "ok": 0,
    "ok_redirect": 1,
    "manual_check": 2,
    "redirect": 3,
    "retry": 4,
    "unknown": 5,
    "error": 6,
    "broken": 7,
}


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=QUEUE_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def health_by_source(health_rows: list[dict[str, str]]) -> dict[tuple[str, str], dict[str, str]]:
    return {
        (row.get("source_type", ""), row.get("source", "")): row
        for row in health_rows
    }


def build_rows(source_rows: list[dict[str, str]], health_rows: list[dict[str, str]], today: date) -> list[dict[str, str]]:
    follow_up = today + timedelta(days=1)
    health_lookup = health_by_source(health_rows)
    rows = []
    for row in source_rows:
        source_type = row.get("source_type", "")
        if source_type not in APPLICATION_TYPES:
            continue
        platform = row.get("source", "")
        action = row.get("action", "")
        health = health_lookup.get((source_type, platform), {})
        rows.append(
            {
                "date": today.isoformat(),
                "source_type": source_type,
                "platform": platform,
                "signup_or_info_url": row.get("signup_or_info_url", ""),
                "action": action,
                "target_pay_path": row.get("realistic_100_day_path", ""),
                "source_health_status": health.get("status", "not_checked"),
                "source_health_note": health.get("note", "Run source health check before applying"),
                "source_health_final_url": health.get("final_url", ""),
                "status": "not_started",
                "follow_up_date": follow_up.isoformat(),
                "log_command": f'python3 action_logger.py mark-application --row {len(rows) + 1} --status submitted --note "ACCOUNT_OR_APPLICATION_NOTE" --add-tracker-row',
                "notes": f"{row.get('main_constraints', '')} | {row.get('scam_or_loss_risk', '')}",
            }
        )
    rows.sort(
        key=lambda item: (
            item["source_type"] != "AI training",
            item["source_type"] != "Expert network",
            HEALTH_ORDER.get(item["source_health_status"], 8),
            PLATFORM_ORDER.get(item["platform"], 99),
            item["source_type"],
            item["platform"],
        )
    )
    for index, row in enumerate(rows, start=1):
        row["log_command"] = f'python3 action_logger.py mark-application --row {index} --status submitted --note "ACCOUNT_OR_APPLICATION_NOTE" --add-tracker-row'
    return rows


def write_markdown(path: Path, rows: list[dict[str, str]]) -> None:
    lines = [f"# Remote Application Queue - {date.today().isoformat()}", ""]
    lines.append("Use this after the first outbound messages. Applications are pipeline work: valuable, but usually slower than direct $149 offers.")
    lines.append("Open `application_answer_pack.md` before submitting forms or assessments so answers stay truthful, consistent, and within each platform's tool policy.")
    lines.append("")
    for index, row in enumerate(rows, start=1):
        lines.append(f"## {index}. {row['platform']} ({row['source_type']})")
        lines.append("")
        lines.append(f"- URL: {row['signup_or_info_url']}")
        lines.append(f"- Action: {row['action']}")
        lines.append(f"- $100/day path: {row['target_pay_path']}")
        lines.append(f"- Source health: {row['source_health_status']} - {row['source_health_note']}")
        if row.get("source_health_final_url") and row.get("source_health_final_url") != row.get("signup_or_info_url"):
            lines.append(f"- Final URL from health check: {row['source_health_final_url']}")
        lines.append(f"- Status: {row['status']}")
        lines.append(f"- Follow-up: {row['follow_up_date']}")
        lines.append("- Prep: use `application_answer_pack.md`; replace any claim that is not true.")
        lines.append(f"- Notes: {row['notes']}")
        lines.append("")
        lines.append("After applying/checking:")
        lines.append("")
        lines.append("```bash")
        lines.append(row["log_command"])
        lines.append("```")
        lines.append("")
    lines.append("## Rules")
    lines.append("")
    lines.append("- Use official domains only.")
    lines.append("- Do not claim credentials, location, language ability, or work history you do not have.")
    lines.append("- Do not use AI during assessments if the platform prohibits it.")
    lines.append("- Do not upload confidential employer/client materials.")
    lines.append("- Reject any request for upfront payment, crypto, fake checks, or off-platform payment tricks.")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate remote application queue.")
    parser.add_argument("--sources", default="source_database.csv")
    parser.add_argument("--source-health", default="source_health_report.csv")
    parser.add_argument("--csv-output", default="remote_application_queue.csv")
    parser.add_argument("--md-output", default="remote_application_queue.md")
    args = parser.parse_args()

    output = Path(args.csv_output)
    rows = build_rows(read_csv(Path(args.sources)), read_csv(Path(args.source_health)), date.today())
    rows = merge_existing_rows(rows, read_csv(output), ["source_type", "platform"])
    write_csv(output, rows)
    write_markdown(Path(args.md_output), rows)
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
