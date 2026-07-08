#!/usr/bin/env python3
"""Summarize execution progress toward verified $100/day income."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from datetime import date
from pathlib import Path


SUCCESS_WORDS = {"paid", "booked", "accepted", "scheduled", "reply", "completed"}
FAIL_WORDS = {"rejected", "scam", "declined", "waitlisted", "below_floor"}
ACTIONABLE_LAPTOP_TYPES = {
    "AI training",
    "AI tasks",
    "Expert network",
    "Freelance service",
    "Paid research",
    "Paid testing",
    "Remote customer support",
    "Transcription/captioning",
    "Microtask",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def to_float(value: str) -> float:
    try:
        return float(value or 0)
    except ValueError:
        return 0.0


def summarize_tracker(rows: list[dict[str, str]]) -> dict[str, object]:
    by_status = Counter((row.get("status") or "blank").strip() or "blank" for row in rows)
    by_channel = Counter((row.get("channel") or "blank").strip() or "blank" for row in rows)
    actual_net = sum(to_float(row.get("actual_net", "")) for row in rows)
    actual_gross = sum(to_float(row.get("actual_gross", "")) for row in rows)
    hours = sum(to_float(row.get("hours", "")) for row in rows)

    successes = []
    risks = []
    for row in rows:
        status = (row.get("status") or "").lower()
        text = " ".join(str(row.get(key, "")) for key in ("status", "notes", "action")).lower()
        if any(word in status or word in text for word in SUCCESS_WORDS):
            successes.append(row)
        if any(word in status or word in text for word in FAIL_WORDS):
            risks.append(row)

    return {
        "by_status": by_status,
        "by_channel": by_channel,
        "actual_net": actual_net,
        "actual_gross": actual_gross,
        "hours": hours,
        "successes": successes,
        "risks": risks,
    }


def summarize_profit(rows: list[dict[str, str]]) -> dict[str, object]:
    decisions = Counter(row.get("decision", "blank") for row in rows)
    accepted = [row for row in rows if row.get("decision") == "accept"]
    rejected = [row for row in rows if row.get("decision", "").startswith("reject")]
    return {"decisions": decisions, "accepted": accepted, "rejected": rejected}


def summarize_evidence(rows: list[dict[str, str]]) -> dict[str, object]:
    verified = [row for row in rows if (row.get("status") or "").strip().lower() == "verified"]
    pending = [row for row in rows if (row.get("status") or "").strip().lower() != "verified"]
    verified_net = sum(to_float(row.get("net", "")) for row in verified)
    verified_gross = sum(to_float(row.get("gross", "")) for row in verified)
    return {
        "verified": verified,
        "pending": pending,
        "verified_net": verified_net,
        "verified_gross": verified_gross,
    }


def write_report(
    output: Path,
    tracker_rows: list[dict[str, str]],
    source_rows: list[dict[str, str]],
    profit_rows: list[dict[str, str]],
    bid_rows: list[dict[str, str]],
    direct_rows: list[dict[str, str]],
    outbound_rows: list[dict[str, str]],
    prospect_rows: list[dict[str, str]],
    application_rows: list[dict[str, str]],
    evidence_rows: list[dict[str, str]],
    source_health_rows: list[dict[str, str]],
) -> None:
    tracker = summarize_tracker(tracker_rows)
    profit = summarize_profit(profit_rows)
    evidence = summarize_evidence(evidence_rows)
    source_types = Counter(row.get("source_type", "blank") for row in source_rows)
    actionable_source_types = Counter(
        row.get("source_type", "blank")
        for row in source_rows
        if row.get("source_type") in ACTIONABLE_LAPTOP_TYPES
    )
    bid_status = Counter((row.get("status") or "blank").strip() or "blank" for row in bid_rows)
    direct_status = Counter((row.get("status") or "blank").strip() or "blank" for row in direct_rows)
    outbound_status = Counter((row.get("status") or "blank").strip() or "blank" for row in outbound_rows)
    prospect_status = Counter((row.get("status") or "blank").strip() or "blank" for row in prospect_rows)
    application_status = Counter((row.get("status") or "blank").strip() or "blank" for row in application_rows)
    source_health_status = Counter((row.get("status") or "blank").strip() or "blank" for row in source_health_rows)

    actual_net = tracker["actual_net"]
    actual_gross = tracker["actual_gross"]
    verified_net = evidence["verified_net"]
    verified_gross = evidence["verified_gross"]
    hours = tracker["hours"]
    hourly = actual_net / hours if hours else 0.0

    lines: list[str] = []
    lines.append(f"# $100/day Progress Dashboard - {date.today().isoformat()}")
    lines.append("")
    lines.append("## Current Evidence")
    lines.append("")
    lines.append(f"- Source rows researched: {len(source_rows)}")
    lines.append(f"- Tracker action rows: {len(tracker_rows)}")
    lines.append(f"- Actual gross logged: ${actual_gross:.2f}")
    lines.append(f"- Actual net logged: ${actual_net:.2f}")
    lines.append(f"- Verified gross with evidence: ${verified_gross:.2f}")
    lines.append(f"- Verified net with evidence: ${verified_net:.2f}")
    lines.append(f"- Hours logged: {hours:.2f}")
    lines.append(f"- Net hourly from logged work: ${hourly:.2f}/hr")
    lines.append("")

    if verified_net >= 100:
        lines.append("Status: verified evidence shows at least $100 net income logged. Confirm the entries belong to one real day before marking the goal complete.")
    else:
        lines.append("Status: not complete. There is not yet verified $100 net income logged in `evidence_log.csv`.")
    lines.append("")

    lines.append("## Evidence Status")
    lines.append("")
    lines.append(f"- Evidence rows: {len(evidence_rows)}")
    lines.append(f"- Verified rows: {len(evidence['verified'])}")
    lines.append(f"- Pending/unverified rows: {len(evidence['pending'])}")
    lines.append("")

    lines.append("## Tracker Status")
    lines.append("")
    for status, count in tracker["by_status"].most_common():
        lines.append(f"- {status}: {count}")
    lines.append("")

    if bid_rows:
        lines.append("## Bid Queue Status")
        lines.append("")
        lines.append(f"- Bid rows: {len(bid_rows)}")
        for status, count in bid_status.most_common():
            lines.append(f"- {status}: {count}")
        lines.append("")

    if direct_rows:
        lines.append("## Direct Outreach Status")
        lines.append("")
        lines.append(f"- Direct rows: {len(direct_rows)}")
        for status, count in direct_status.most_common():
            lines.append(f"- {status}: {count}")
        lines.append("")

    if outbound_rows:
        lines.append("## Outbound Batch Status")
        lines.append("")
        lines.append(f"- Outbound rows: {len(outbound_rows)}")
        for status, count in outbound_status.most_common():
            lines.append(f"- {status}: {count}")
        lines.append("")

    if prospect_rows:
        lines.append("## Prospect Capture Status")
        lines.append("")
        lines.append(f"- Prospect rows: {len(prospect_rows)}")
        for status, count in prospect_status.most_common():
            lines.append(f"- {status}: {count}")
        lines.append("")

    if application_rows:
        lines.append("## Remote Application Status")
        lines.append("")
        lines.append(f"- Application rows: {len(application_rows)}")
        for status, count in application_status.most_common():
            lines.append(f"- {status}: {count}")
        lines.append("")

    if source_health_rows:
        lines.append("## Source Health Status")
        lines.append("")
        lines.append(f"- Checked source URLs: {len(source_health_rows)}")
        for status, count in source_health_status.most_common():
            lines.append(f"- {status}: {count}")
        problem_rows = [
            row
            for row in source_health_rows
            if (row.get("status") or "").strip() in {"broken", "error", "retry", "manual_check", "redirect", "unknown"}
        ]
        if problem_rows:
            lines.append("- Review before applying:")
            for row in problem_rows[:8]:
                lines.append(f"  - {row.get('source', '')}: {row.get('status', '')} ({row.get('note', '')})")
        lines.append("- Full report: `source_health_report.md`")
        lines.append("")

    lines.append("## Channels")
    lines.append("")
    for channel, count in tracker["by_channel"].most_common():
        lines.append(f"- {channel}: {count}")
    lines.append("")

    lines.append("## Laptop-Actionable Source Mix")
    lines.append("")
    for source_type, count in actionable_source_types.most_common():
        lines.append(f"- {source_type}: {count}")
    lines.append("")

    lines.append("## Full Researched Source Mix")
    lines.append("")
    for source_type, count in source_types.most_common():
        lines.append(f"- {source_type}: {count}")
    lines.append("")

    lines.append("## Profit Calculator Decisions")
    lines.append("")
    for decision, count in profit["decisions"].most_common():
        lines.append(f"- {decision}: {count}")
    lines.append("")

    if profit["accepted"]:
        lines.append("Accepted sample scenarios:")
        for row in profit["accepted"][:5]:
            lines.append(f"- {row.get('scenario')}: net ${to_float(row.get('net_after_reserve', '')):.2f}, hourly ${to_float(row.get('hourly_after_reserve', '')):.2f}/hr")
        lines.append("")

    lines.append("## Next Action")
    lines.append("")
    if verified_net >= 100:
        lines.append("- Audit payment received, exact date, expenses, tax reserve, and repeatability. Then repeat the source that produced the money.")
    else:
        lines.append("- Execute `today_priority_plan.md`: send laptop-only direct outbound messages first, then fixed-service bids, then AI-training applications.")
        lines.append("- Update `daily_execution_tracker.csv` immediately after each application, reply, booking, payment, and rejection.")
        lines.append("- Add paid proof to `evidence_log.csv` with `action_logger.py log-evidence` before treating income as verified.")
    lines.append("")

    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate progress dashboard for $100/day plan.")
    parser.add_argument("--tracker", default="daily_execution_tracker.csv")
    parser.add_argument("--sources", default="source_database.csv")
    parser.add_argument("--profit", default="profit_results.csv")
    parser.add_argument("--bid-queue", default="bid_queue.csv")
    parser.add_argument("--direct-queue", default="direct_outreach_queue.csv")
    parser.add_argument("--outbound-batch", default="today_outbound_batch.csv")
    parser.add_argument("--prospect-queue", default="prospect_capture_queue.csv")
    parser.add_argument("--application-queue", default="remote_application_queue.csv")
    parser.add_argument("--evidence-log", default="evidence_log.csv")
    parser.add_argument("--source-health", default="source_health_report.csv")
    parser.add_argument("--output", default="progress_dashboard.md")
    args = parser.parse_args()

    write_report(
        Path(args.output),
        read_csv(Path(args.tracker)),
        read_csv(Path(args.sources)),
        read_csv(Path(args.profit)),
        read_csv(Path(args.bid_queue)),
        read_csv(Path(args.direct_queue)),
        read_csv(Path(args.outbound_batch)),
        read_csv(Path(args.prospect_queue)),
        read_csv(Path(args.application_queue)),
        read_csv(Path(args.evidence_log)),
        read_csv(Path(args.source_health)),
    )


if __name__ == "__main__":
    main()
