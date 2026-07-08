#!/usr/bin/env python3
"""Generate a laptop-only execution tracker while preserving logged progress."""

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

PRESERVE_FIELDS = set(TRACKER_FIELDS) - {"date"}

REMOTE_ROWS = [
    ("Direct offer", "Outbound batch", "Send first 5 outbound messages", "$149 AI-assisted website QA / spreadsheet / automation offer", "$149", "Use today_outbound_batch.md; personalize first line before sending"),
    ("Direct offer", "Warm contacts / LinkedIn / direct email", "Send direct $149 rush offer", "AI-assisted website QA rush", "$149", "Use direct_offer_pack.md and fulfillment_kits.md"),
    ("Freelance service", "Upwork", "Send 10 targeted proposals", "Spreadsheet cleanup / website QA / automation triage", "$99-$149 fixed package", "Start only after funded milestone"),
    ("Freelance service", "Contra", "Create profile and pitch direct", "Laptop-only fixed remote service", "$149 rush package", "Use narrow deliverables only"),
    ("Freelance service", "Fiverr", "Publish 3 gigs", "Website QA / spreadsheet cleanup / AI content fact-check", "$49 starter; $149 standard/rush", "Pipeline route, not same-day payout"),
    ("AI training", "DataAnnotation", "Apply and complete assessment", "AI trainer assessment", "$20-$60+/hr", "Complete assessment slowly and accurately"),
    ("AI training", "Outlier", "Apply and choose strongest domain", "AI trainer profile", "Varies; salary data around $30/hr for trainer roles", "Use credible domain strengths only"),
    ("AI training", "Appen", "Create profile and check projects", "AI/data projects", "Project-specific", "Use official appen.com/jobs"),
    ("AI training", "TELUS Digital AI Community", "Apply for rater/community roles", "AI rater", "Role-specific", "Expect exams and locale matching"),
    ("AI training", "OneForma", "Create profile and apply to projects", "Data/AI/language tasks", "Project-specific", "Prioritize higher-value language/domain projects"),
    ("AI training", "RWS TrainAI", "Join community", "AI data/language work", "Project-specific", "Good fit if language or domain expertise exists"),
    ("AI training", "Alignerr", "Apply to skill-matched roles", "Expert AI training", "Listed roles vary; some high hourly ranges", "Apply only where skills are credible"),
    ("AI training", "Mercor Experts", "Apply to qualified expert roles", "Expert AI projects", "Role-specific high-upside", "Do not upload confidential employer-owned work"),
    ("AI training", "Mindrift", "Create profile and apply", "AI training", "$15-$100+/hr advertised", "Project availability varies"),
    ("AI training", "Welo Data", "Join community", "AI evaluation/data quality", "Project-specific", "Expect screening and language/cultural assessment"),
    ("Paid research", "User Interviews", "Create profile and apply to 5 studies", "Research participant", "Average study over $45", "Prioritize high-fit software, AI, ecommerce, and productivity studies"),
    ("Paid research", "Respondent", "Create profile and apply to 5 studies", "Research participant", "$50-$400+ per study", "Screeners are unpaid; volume matters"),
    ("Paid testing", "UserTesting", "Create profile and check tests", "Website/app tester", "Dashboard shows reward by test", "Use as supplement, not guaranteed daily cash"),
    ("Paid research", "Prolific", "Create profile and check studies", "Online research participant", "$8/hr minimum; recommends $12/hr+", "Use only studies that clear hourly floor"),
    ("Paid research", "CloudResearch Connect", "Create profile and check studies", "Online research participant", "Supplement only", "Use as filler after higher-value outreach"),
    ("Remote customer support", "Working Solutions", "Review programs and apply if chat/support fits", "Remote customer support", "Program-specific productive-minute pay", "Verify pay model before accepting"),
    ("Remote customer support", "Liveops", "Review client programs", "Remote phone support", "Client-program specific", "Only if phone support is acceptable"),
]


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=TRACKER_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def tracker_key(row: dict[str, str]) -> tuple[str, str, str]:
    return (row.get("channel", ""), row.get("platform_or_contact", ""), row.get("action", ""))


def new_rows(today: date) -> list[dict[str, str]]:
    follow_up = today + timedelta(days=1)
    rows = []
    for channel, platform, action, offer, pay, notes in REMOTE_ROWS:
        rows.append(
            {
                "date": today.isoformat(),
                "channel": channel,
                "platform_or_contact": platform,
                "action": action,
                "target_job_or_offer": offer,
                "price_or_expected_pay": pay,
                "status": "not_started",
                "next_follow_up": follow_up.isoformat(),
                "actual_gross": "",
                "actual_net": "",
                "hours": "",
                "miles": "",
                "notes": notes,
            }
        )
    return rows


def merge_rows(rows: list[dict[str, str]], existing_rows: list[dict[str, str]]) -> list[dict[str, str]]:
    existing_by_key = {tracker_key(row): row for row in existing_rows}
    merged = []
    used = set()
    for row in rows:
        key = tracker_key(row)
        existing = existing_by_key.get(key)
        if existing:
            used.add(key)
            if existing.get("status") and existing.get("status") != "not_started":
                for field in PRESERVE_FIELDS:
                    if existing.get(field):
                        row[field] = existing[field]
                row["date"] = existing.get("date", row["date"])
            else:
                existing_notes = existing.get("notes", "")
                if existing_notes and existing_notes != row["notes"]:
                    row["notes"] = existing_notes
        merged.append(row)

    for row in existing_rows:
        if tracker_key(row) in used:
            continue
        if row.get("status") and row.get("status") != "not_started":
            merged.append({field: row.get(field, "") for field in TRACKER_FIELDS})
    return merged


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate laptop-only execution tracker.")
    parser.add_argument("--tracker", default="daily_execution_tracker.csv")
    args = parser.parse_args()

    path = Path(args.tracker)
    rows = merge_rows(new_rows(date.today()), read_csv(path))
    write_csv(path, rows)
    print(f"wrote {path} with {len(rows)} laptop-only tracker rows")


if __name__ == "__main__":
    main()
