#!/usr/bin/env python3
"""Generate a dated daily action checklist from the scored income sources."""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path

from route_score import load_profile, score_row


DEFAULT_QUOTAS = {
    "Freelance service": "send 10 targeted bids or publish one fixed package",
    "AI training": "apply/check 6 roles or complete available assessments",
    "Paid research": "complete 10-15 high-fit screeners",
    "Paid testing": "check dashboard and complete available tests",
    "Local service": "send 20 local messages and check 10 local posts",
    "Shift work": "check shifts and accept only if the net hourly floor is met",
    "Moving/delivery": "check routes/blocks and estimate net after mileage",
    "Tutoring": "send 10 subject-specific tutoring messages",
    "Remote customer support": "apply/check programs and verify productive-minute pay",
    "Transcription/captioning": "check only high-rate/specialized work",
    "Microtask": "use as filler after higher-value applications",
    "Field task": "check nearby tasks only if already near the location",
    "Care work": "apply only for roles you can handle responsibly",
    "Pet care": "send trust-based local pitches and ask for references",
    "Asset rental": "check calculator/listing economics",
    "Medical-adjacent": "review official health guidance first",
    "Reselling": "list owned items first; buy inventory only after profit math",
}


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_checklist(
    rows: list[tuple[float, dict[str, str], list[str]]],
    output: Path,
    today: str,
    top: int,
) -> None:
    lines: list[str] = []
    lines.append(f"# Daily $100/day Action Checklist - {today}")
    lines.append("")
    lines.append("Goal: create at least one paid booking, accepted project, qualified reply, or scheduled research call today.")
    lines.append("")
    lines.append("## Top Actions")
    lines.append("")
    for index, (score, row, reasons) in enumerate(rows[:top], start=1):
        source_type = row["source_type"]
        lines.append(f"### {index}. {row['source']} ({source_type})")
        lines.append("")
        lines.append(f"- Score: {score:.1f}")
        lines.append(f"- $100/day path: {row['realistic_100_day_path']}")
        lines.append(f"- Action: {row['action']}")
        lines.append(f"- Daily quota: {DEFAULT_QUOTAS.get(source_type, 'take one concrete action and log it')}")
        lines.append(f"- URL: {row['signup_or_info_url']}")
        if reasons:
            lines.append(f"- Notes: {'; '.join(dict.fromkeys(reasons))}")
        lines.append("- Status: [ ] not started [ ] applied/checked [ ] reply/booked [ ] rejected")
        lines.append("")

    lines.append("## Non-Negotiable Filters")
    lines.append("")
    lines.append("- Do not pay money to unlock work.")
    lines.append("- Do not accept fake-check, crypto, app-optimization, or off-platform payment schemes.")
    lines.append("- Reject anything below the hourly floor unless it is a short filler task.")
    lines.append("- Log every application, message, reply, hour, mile, and dollar in `daily_execution_tracker.csv`.")
    lines.append("")
    lines.append("## End-of-Day Review")
    lines.append("")
    lines.append("- Applications/messages sent:")
    lines.append("- Replies received:")
    lines.append("- Paid work booked:")
    lines.append("- Gross booked:")
    lines.append("- Actual net:")
    lines.append("- Source to double down tomorrow:")
    lines.append("- Source to stop using:")
    lines.append("")

    output.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate today's $100/day action checklist.")
    parser.add_argument("--profile", default="user_profile_template.csv")
    parser.add_argument("--sources", default="source_database.csv")
    parser.add_argument("--output", default="daily_checklist.md")
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()

    profile = load_profile(Path(args.profile))
    rows = load_rows(Path(args.sources))
    scored = []
    for row in rows:
        score, reasons = score_row(row, profile)
        scored.append((score, row, reasons))
    scored.sort(key=lambda item: item[0], reverse=True)
    write_checklist(scored, Path(args.output), date.today().isoformat(), args.top)
    print(f"wrote {args.output} with top {args.top} actions")


if __name__ == "__main__":
    main()
