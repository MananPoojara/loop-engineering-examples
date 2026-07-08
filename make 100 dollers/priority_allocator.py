#!/usr/bin/env python3
"""Create a single prioritized daily execution plan for the $100/day goal."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

from route_score import load_profile


TRACKER_CLOSED = {"paid", "completed", "rejected", "declined", "scam", "below_floor", "withdrawn"}
FOLLOWUP_ACTIVE = {"sent", "applied", "submitted", "reply", "replied", "interview", "booked", "pending"}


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


def verified_net(evidence_rows: list[dict[str, str]]) -> float:
    return sum(to_float(row.get("net", "")) for row in evidence_rows if clean_status(row.get("status", "")) == "verified")


def due_followups(
    bid_rows: list[dict[str, str]],
    direct_rows: list[dict[str, str]],
    prospect_rows: list[dict[str, str]],
    tracker_rows: list[dict[str, str]],
    today: date,
) -> tuple[int, int, int, int]:
    bid_due = 0
    for row in bid_rows:
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("follow_up_date", ""))
        if follow_up and follow_up <= today and status in FOLLOWUP_ACTIVE:
            bid_due += 1

    direct_due = 0
    for row in direct_rows:
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("follow_up_date", ""))
        if follow_up and follow_up <= today and status in FOLLOWUP_ACTIVE:
            direct_due += 1

    prospect_due = 0
    for row in prospect_rows:
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("follow_up_date", ""))
        if follow_up and follow_up <= today and status in FOLLOWUP_ACTIVE:
            prospect_due += 1

    tracker_due = 0
    for row in tracker_rows:
        status = clean_status(row.get("status", ""))
        follow_up = parse_date(row.get("next_follow_up", ""))
        if follow_up and follow_up <= today and status not in TRACKER_CLOSED and status != "not_started":
            tracker_due += 1

    return bid_due, direct_due, prospect_due, tracker_due


def first_rows(rows: list[dict[str, str]], status: str, count: int) -> list[tuple[int, dict[str, str]]]:
    selected = []
    for index, row in enumerate(rows, start=1):
        if clean_status(row.get("status", "")) == status:
            selected.append((index, row))
        if len(selected) >= count:
            break
    return selected


def tracker_rows_by_channel(rows: list[dict[str, str]], channel: str, status: str, count: int) -> list[tuple[int, dict[str, str]]]:
    selected = []
    for index, row in enumerate(rows, start=1):
        if row.get("channel") == channel and clean_status(row.get("status", "")) == status:
            selected.append((index, row))
        if len(selected) >= count:
            break
    return selected


def application_rows_by_type(rows: list[dict[str, str]], source_type: str, status: str, count: int) -> list[tuple[int, dict[str, str]]]:
    selected = []
    for index, row in enumerate(rows, start=1):
        if row.get("source_type") == source_type and clean_status(row.get("status", "")) == status:
            selected.append((index, row))
        if len(selected) >= count:
            break
    return selected


def fastest_cash_lanes(cash_rows: list[dict[str, str]], limit: int = 5) -> list[dict[str, str]]:
    return sorted(cash_rows, key=lambda row: to_float(row.get("cash_speed", "")), reverse=True)[:limit]


def write_plan(
    output: Path,
    profile: dict[str, float],
    bid_rows: list[dict[str, str]],
    direct_rows: list[dict[str, str]],
    outbound_rows: list[dict[str, str]],
    prospect_rows: list[dict[str, str]],
    tracker_rows: list[dict[str, str]],
    application_rows: list[dict[str, str]],
    evidence_rows: list[dict[str, str]],
    cash_rows: list[dict[str, str]],
    today: date,
) -> None:
    net = verified_net(evidence_rows)
    remaining = max(0.0, 100.0 - net)
    bid_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in bid_rows)
    direct_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in direct_rows)
    outbound_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in outbound_rows)
    tracker_statuses = Counter(clean_status(row.get("status", "")) or "blank" for row in tracker_rows)
    bid_due, direct_due, prospect_due, tracker_due = due_followups(bid_rows, direct_rows, prospect_rows, tracker_rows, today)
    remote_only = profile.get("remote_only", 1) >= 1
    can_local = profile.get("can_do_local_service", 0) > 0 or profile.get("physical_labor_ok", 0) > 0

    unstarted_bids = first_rows(bid_rows, "not_started", 6)
    unstarted_direct = first_rows(direct_rows, "not_started", 4)
    unstarted_outbound = first_rows(outbound_rows, "not_started", 5)
    ai_apps = application_rows_by_type(application_rows, "AI training", "not_started", 4)
    research_apps = application_rows_by_type(application_rows, "Paid research", "not_started", 3)
    shift_apps = tracker_rows_by_channel(tracker_rows, "Shift work", "not_started", 3)

    lines: list[str] = []
    next_follow_up = today + timedelta(days=1)
    lines.append(f"# Today Priority Plan - {today.isoformat()}")
    lines.append("")
    lines.append("Objective: move from zero verified income toward a real, repeatable $100 net day.")
    lines.append("")
    lines.append("## Current Constraint")
    lines.append("")
    lines.append(f"- Verified net income: ${net:.2f}")
    lines.append(f"- Remaining verified net needed: ${remaining:.2f}")
    lines.append(f"- Bid queue status: {', '.join(f'{status}={count}' for status, count in bid_statuses.most_common())}")
    lines.append(f"- Direct-offer queue status: {', '.join(f'{status}={count}' for status, count in direct_statuses.most_common())}")
    lines.append(f"- Outbound batch status: {', '.join(f'{status}={count}' for status, count in outbound_statuses.most_common())}")
    lines.append(f"- Tracker status: {', '.join(f'{status}={count}' for status, count in tracker_statuses.most_common())}")
    lines.append(f"- Due follow-ups: {bid_due + direct_due + prospect_due + tracker_due} ({bid_due} bid, {direct_due} direct, {prospect_due} prospect, {tracker_due} tracker)")
    lines.append("")

    lines.append("## Priority Order")
    lines.append("")
    if net >= 100:
        lines.append("1. Audit the evidence rows, exact date, expenses, and tax reserve. If the $100 net day is real, repeat the same source before testing new ones.")
    else:
        step = 1
        if bid_due or direct_due or prospect_due or tracker_due:
            lines.append(f"{step}. Handle all due follow-ups in `follow_up_queue.md` before sending new first-touch messages.")
            step += 1

        progress_check_path = Path("actual_progress_check_2026-07-07.md")
        if progress_check_path.exists():
            lines.append(f"{step}. Open `actual_progress_check_2026-07-07.md` and apply its gate: no more research until 20 real applications, screeners, bids, or direct messages are sent and logged.")
            step += 1

        send_console_path = Path("send_console_2026-07-07.html")
        if send_console_path.exists():
            lines.append(f"{step}. Open `send_console_2026-07-07.html` in a browser and send the direct $149 founder messages. It has copy buttons, public contact links, and log commands.")
            step += 1

        send_apply_now_path = Path("send_apply_now_20_2026-07-07.md")
        if send_apply_now_path.exists():
            lines.append(f"{step}. Open `send_apply_now_20_2026-07-07.md` and work the 20 current live targets before researching more. It starts with direct $149 founder outreach, then AI-training, paid-research, and paid-testing applications.")
            step += 1

        sample_findings_path = Path("direct_outreach_sample_findings_2026-07-07.md")
        if sample_findings_path.exists():
            lines.append(f"{step}. Open `direct_outreach_sample_findings_2026-07-07.md` while sending the direct founder messages. Use the 3 sample findings to make each $149 pitch specific.")
            step += 1

        contact_paths_path = Path("direct_contact_paths_2026-07-07.md")
        if contact_paths_path.exists():
            lines.append(f"{step}. Open `direct_contact_paths_2026-07-07.md` to choose the exact public channel for each direct pitch.")
            step += 1

        workbench_path = Path("submission_workbench_2026-07-07.md")
        if workbench_path.exists():
            lines.append(f"{step}. Open `submission_workbench_2026-07-07.md` while submitting the first 12 targets. It has exact profile copy, fit gates, and logging commands.")
            step += 1

        submit_next_path = Path("submit_next_12_2026-07-07.md")
        if submit_next_path.exists():
            lines.append(f"{step}. Open `submit_next_12_2026-07-07.md` and submit 12 applications, screeners, bids, or direct messages before more research.")
            step += 1

        named_targets_path = Path("named_outreach_targets_2026-07-07.md")
        if named_targets_path.exists():
            lines.append(f"{step}. Open `named_outreach_targets_2026-07-07.md` and send the $149 QA pitch to named founder/product targets. These are direct-cash attempts, not research.")
            step += 1

        apply_now_path = Path("apply_now_batch_2026-07-07.md")
        if apply_now_path.exists():
            lines.append(f"{step}. Open `apply_now_batch_2026-07-07.md` and submit the highest-fit applications first. This is the current live-search batch with specific AI-training, paid-research, testing, and freelance links.")
            step += 1

        if unstarted_direct:
            if unstarted_outbound:
                lines.append(f"{step}. Send the first {len(unstarted_outbound)} rows from `today_outbound_batch.md`. Use `prospect_capture_queue.md` to record each named prospect before logging the sent message.")
                for row_number, row in unstarted_outbound:
                    lines.append(f"   - Outbound row {row_number}: {row.get('offer', '')} - {row.get('platform', '')} - {row.get('prospect_type', '')}")
            else:
                lines.append(f"{step}. Send the next {len(unstarted_direct)} direct $149 rush offers from `direct_outreach_queue.csv`. This is the fastest route because it does not wait for marketplace ranking or platform approval.")
                for row_number, row in unstarted_direct:
                    lines.append(f"   - Direct row {row_number}: {row.get('offer', '')} - {row.get('price', '')} - {row.get('channel', '')}")
            step += 1

        if unstarted_bids:
            lines.append(f"{step}. Send the next {len(unstarted_bids)} fixed-service bids. Use $99 only for small jobs; push $149 for rush or same-day work so net can clear $100.")
            for row_number, row in unstarted_bids:
                lines.append(f"   - Bid row {row_number}: {row.get('platform', '')} - {row.get('query', '')} - {row.get('target_price', '')}")
            step += 1

        if not unstarted_direct:
            if remote_only and not can_local:
                lines.append(f"{step}. Run a remote/direct $149 offer to warm contacts or local online groups: spreadsheet cleanup, website test report, or AI-content fact-check. A $99 job usually does not clear $100 net after reserve.")
            else:
                lines.append(f"{step}. Run the fastest cash lane: one tightly scoped $149 local/direct service, collected only through a safe, traceable payment path.")
            step += 1

        if ai_apps:
            lines.append(f"{step}. Submit the next {len(ai_apps)} AI-training applications or assessments from `remote_application_queue.md`. These are ordered by source-health first, then platform priority.")
            for row_number, row in ai_apps:
                lines.append(f"   - Application row {row_number}: {row.get('platform', '')} - {row.get('source_health_status', '')} - {row.get('target_pay_path', '')}")
            step += 1

        if shift_apps and not remote_only:
            lines.append(f"{step}. Check same-day shift apps only if commute and tax reserve still leave $100 net.")
            for row_number, row in shift_apps:
                lines.append(f"   - Tracker row {row_number}: {row.get('platform_or_contact', '')} - {row.get('price_or_expected_pay', '')}")
            step += 1

        if research_apps:
            lines.append(f"{step}. Fill paid-research screeners after the direct cash and bid work. Treat these as high-value lottery tickets, not today-cash guarantees.")
            for row_number, row in research_apps:
                lines.append(f"   - Application row {row_number}: {row.get('platform', '')} - {row.get('source_health_status', '')} - {row.get('target_pay_path', '')}")
            step += 1

        lines.append(f"{step}. If any prospect replies, open `reply_to_payment_playbook.md`, `portfolio_proof_packet.md`, and `fulfillment_kits.md`; confirm scope and payment before starting work.")
    lines.append("")

    lines.append("## Fastest Cash Lanes")
    lines.append("")
    for row in fastest_cash_lanes(cash_rows):
        lines.append(f"- {row.get('platform_or_route', '')}: speed {row.get('cash_speed', '')}/5; {row.get('payout_window', '')}")
        lines.append(f"  Decision: {row.get('decision_note', '')}")
    lines.append("")

    lines.append("## Commands To Use")
    lines.append("")
    lines.append("```bash")
    lines.append("python3 action_logger.py mark-outbound --row 1 --status sent --note \"CONTACT_OR_GROUP\" --add-tracker-row")
    lines.append("python3 action_logger.py mark-prospect --row 1 --status sent --prospect-name \"NAME\" --prospect-url \"URL\" --contact-path \"CONTACT_PATH\" --personalization-note \"WHY_THIS_FITS\" --add-tracker-row")
    lines.append("python3 action_logger.py mark-direct --row 1 --status sent --note \"CONTACT_OR_GROUP\" --add-tracker-row")
    lines.append("python3 action_logger.py mark-bid --row 1 --status sent --note \"JOB_URL\" --add-tracker-row")
    lines.append(f"python3 action_logger.py log-action --channel \"AI training\" --platform DataAnnotation --action \"Submitted assessment\" --status submitted --next-follow-up {next_follow_up.isoformat()}")
    lines.append("python3 action_logger.py log-income --channel \"Direct offer\" --platform Direct --offer \"$149 AI-assisted website QA rush\" --gross 149 --net 109.57 --hours 3 --paid")
    lines.append("python3 action_logger.py log-evidence --channel \"Direct offer\" --platform Direct --offer \"$149 AI-assisted website QA rush\" --evidence-type \"payment receipt\" --evidence-reference \"receipt-or-transaction-id\" --gross 149 --net 109.57 --hours 3")
    lines.append("python3 run_daily_system.py")
    lines.append("```")
    lines.append("")

    lines.append("## Stop Rules")
    lines.append("")
    lines.append("- Do not start Upwork fixed-price work until the milestone is funded.")
    lines.append("- Do not treat Fiverr, Respondent, or unpaid research screeners as same-day cash.")
    lines.append("- Do not do custom unpaid tests; send `portfolio_proof_packet.md` instead.")
    lines.append("- Reject fake checks, crypto transfers, task optimization, rating/liking jobs, and any route requiring payment to unlock work.")
    lines.append("- If no applications, screeners, bids, or direct messages are submitted today, the system has made no market contact and the goal has not moved materially.")
    lines.append("")

    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate today's priority plan for the $100/day goal.")
    parser.add_argument("--profile", default="user_profile_template.csv")
    parser.add_argument("--bid-queue", default="bid_queue.csv")
    parser.add_argument("--direct-queue", default="direct_outreach_queue.csv")
    parser.add_argument("--outbound-batch", default="today_outbound_batch.csv")
    parser.add_argument("--prospect-queue", default="prospect_capture_queue.csv")
    parser.add_argument("--tracker", default="daily_execution_tracker.csv")
    parser.add_argument("--application-queue", default="remote_application_queue.csv")
    parser.add_argument("--evidence-log", default="evidence_log.csv")
    parser.add_argument("--cash-speed", default="cash_speed_matrix.csv")
    parser.add_argument("--output", default="today_priority_plan.md")
    args = parser.parse_args()

    write_plan(
        Path(args.output),
        load_profile(Path(args.profile)),
        read_csv(Path(args.bid_queue)),
        read_csv(Path(args.direct_queue)),
        read_csv(Path(args.outbound_batch)),
        read_csv(Path(args.prospect_queue)),
        read_csv(Path(args.tracker)),
        read_csv(Path(args.application_queue)),
        read_csv(Path(args.evidence_log)),
        read_csv(Path(args.cash_speed)),
        date.today(),
    )


if __name__ == "__main__":
    main()
