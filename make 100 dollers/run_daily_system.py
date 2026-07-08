#!/usr/bin/env python3
"""Regenerate the daily $100/day operating files in the correct order."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


COMMANDS = [
    ["generate_search_links.py", "--links", "generated_search_links.md", "--bid-queue", "bid_queue.csv"],
    [
        "generate_direct_offer_pack.py",
        "--templates",
        "direct_offer_templates.csv",
        "--profile",
        "user_profile_template.csv",
        "--pack",
        "direct_offer_pack.md",
        "--queue",
        "direct_outreach_queue.csv",
    ],
    [
        "generate_conversion_assets.py",
        "--templates",
        "direct_offer_templates.csv",
        "--portfolio",
        "portfolio_proof_packet.md",
        "--reply-playbook",
        "reply_to_payment_playbook.md",
    ],
    [
        "generate_outbound_batch.py",
        "--direct-queue",
        "direct_outreach_queue.csv",
        "--sources",
        "prospect_sources.csv",
        "--settings",
        "prospect_settings.csv",
        "--csv-output",
        "today_outbound_batch.csv",
        "--md-output",
        "today_outbound_batch.md",
    ],
    [
        "generate_prospect_capture_queue.py",
        "--outbound-batch",
        "today_outbound_batch.csv",
        "--csv-output",
        "prospect_capture_queue.csv",
        "--md-output",
        "prospect_capture_queue.md",
        "--slots-per-outbound",
        "2",
    ],
    [
        "queue_consistency_report.py",
        "--prospect-queue",
        "prospect_capture_queue.csv",
        "--outbound-batch",
        "today_outbound_batch.csv",
        "--direct-queue",
        "direct_outreach_queue.csv",
        "--output",
        "queue_consistency_report.md",
    ],
    ["generate_profile_assets.py", "--input", "profile_assets_input.csv", "--output", "profile_assets.md"],
    ["generate_application_answer_pack.py", "--input", "profile_assets_input.csv", "--output", "application_answer_pack.md"],
    ["net_profit_calculator.py", "--input", "sample_profit_scenarios.csv", "--output", "profit_results.csv"],
    [
        "check_source_health.py",
        "--sources",
        "source_database.csv",
        "--csv-output",
        "source_health_report.csv",
        "--md-output",
        "source_health_report.md",
        "--timeout",
        "4",
        "--source-types",
        "AI tasks,AI training,Expert network,Freelance service,Paid research,Paid testing,Remote customer support,Transcription/captioning,Microtask",
    ],
    ["generate_execution_tracker.py", "--tracker", "daily_execution_tracker.csv"],
    [
        "generate_application_queue.py",
        "--sources",
        "source_database.csv",
        "--source-health",
        "source_health_report.csv",
        "--csv-output",
        "remote_application_queue.csv",
        "--md-output",
        "remote_application_queue.md",
    ],
    ["daily_checklist.py", "--profile", "user_profile_template.csv", "--output", "daily_checklist.md", "--top", "12"],
    [
        "generate_execution_sprint.py",
        "--outbound-batch",
        "today_outbound_batch.csv",
        "--bid-queue",
        "bid_queue.csv",
        "--application-queue",
        "remote_application_queue.csv",
        "--output",
        "execution_sprint.md",
    ],
    [
        "followup_manager.py",
        "--bid-queue",
        "bid_queue.csv",
        "--direct-queue",
        "direct_outreach_queue.csv",
        "--outbound-batch",
        "today_outbound_batch.csv",
        "--prospect-queue",
        "prospect_capture_queue.csv",
        "--tracker",
        "daily_execution_tracker.csv",
        "--evidence-log",
        "evidence_log.csv",
        "--followups",
        "follow_up_queue.md",
        "--conversion",
        "conversion_dashboard.md",
    ],
    [
        "priority_allocator.py",
        "--profile",
        "user_profile_template.csv",
        "--bid-queue",
        "bid_queue.csv",
        "--direct-queue",
        "direct_outreach_queue.csv",
        "--outbound-batch",
        "today_outbound_batch.csv",
        "--prospect-queue",
        "prospect_capture_queue.csv",
        "--tracker",
        "daily_execution_tracker.csv",
        "--application-queue",
        "remote_application_queue.csv",
        "--evidence-log",
        "evidence_log.csv",
        "--cash-speed",
        "cash_speed_matrix.csv",
        "--output",
        "today_priority_plan.md",
    ],
    [
        "progress_dashboard.py",
        "--bid-queue",
        "bid_queue.csv",
        "--direct-queue",
        "direct_outreach_queue.csv",
        "--outbound-batch",
        "today_outbound_batch.csv",
        "--prospect-queue",
        "prospect_capture_queue.csv",
        "--application-queue",
        "remote_application_queue.csv",
        "--evidence-log",
        "evidence_log.csv",
        "--source-health",
        "source_health_report.csv",
        "--output",
        "progress_dashboard.md",
    ],
]


def run(command: list[str]) -> None:
    full = [sys.executable, *command]
    print("$ " + " ".join(full))
    subprocess.run(full, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the daily $100/day operating system.")
    parser.add_argument("--skip-compile", action="store_true")
    args = parser.parse_args()

    if not args.skip_compile:
        scripts = [item[0] for item in COMMANDS] + ["route_score.py", "action_logger.py"]
        run(["-m", "py_compile", *scripts])

    for command in COMMANDS:
        run(command)

    Path("RUN_TODAY.md").write_text(
        "\n".join(
            [
                "# Run Today",
                "",
                "1. Open `actual_progress_check_2026-07-07.md` and treat it as the rule: no more research until 20 real submissions/messages are sent and logged.",
                "2. Open `send_console_2026-07-07.html` in a browser and send the direct $149 founder messages.",
                "3. Open `send_apply_now_20_2026-07-07.md` and work the 20 current live targets before researching more.",
                "4. Open `direct_outreach_sample_findings_2026-07-07.md` while sending the direct $149 founder messages.",
                "5. Open `direct_contact_paths_2026-07-07.md` to choose the exact public channel for each direct pitch.",
                "6. Open `submission_workbench_2026-07-07.md` while submitting the first 12 targets.",
                "7. Open `submit_next_12_2026-07-07.md` and submit 12 applications, screeners, bids, or direct messages before more research.",
                "8. Open `named_outreach_targets_2026-07-07.md` and send the $149 QA pitch to named founder/product targets.",
                "9. Open `apply_now_batch_2026-07-07.md` and submit the highest-fit applications first.",
                "10. Open `high_ticket_sources_2026-07-07.md` for expert networks and higher-paying research panels.",
                "11. Open `live_work_leads.md` and continue the live-searched targets before more planning.",
                "12. Open `today_priority_plan.md` and work from the top.",
                "13. Open `today_outbound_batch.md` and send the first direct $149 rush messages.",
                "14. Open `prospect_capture_queue.md` while searching; log named prospects with `mark-prospect`.",
                "15. Open `direct_offer_pack.md` if you need the offer details.",
                "16. Use `portfolio_proof_packet.md` if anyone asks for examples.",
                "17. If a prospect replies, open `reply_to_payment_playbook.md` and `fulfillment_kits.md` before accepting the job.",
                "18. Open `execution_sprint.md` and send the first fixed-service bids.",
                "19. Open `follow_up_queue.md` and handle every due follow-up, including named prospects from `prospect_capture_queue.csv`.",
                "20. Open `remote_application_queue.md` for AI-training, expert-network, and paid-research applications.",
                "21. Open `source_health_report.md` before spending time on a platform that looks stale or redirects unexpectedly.",
                "22. Use `application_answer_pack.md` before submitting AI-training, paid-research, or support applications.",
                "23. Use `profile_assets.md` when filling marketplace profiles or freelance gigs.",
                "24. Check `queue_consistency_report.md` after logging named prospects.",
                "25. Log every action in `daily_execution_tracker.csv`, `prospect_capture_queue.csv`, `direct_outreach_queue.csv`, `bid_queue.csv`, and `remote_application_queue.csv`.",
                "26. Log paid proof in `evidence_log.csv` with `action_logger.py log-evidence`.",
                "27. Run `python3 run_daily_system.py` again after logging to refresh the dashboards.",
                "",
                "Examples:",
                "",
                "```bash",
                "python3 action_logger.py mark-outbound --row 1 --status sent --note \"CONTACT_OR_GROUP\" --add-tracker-row",
                "python3 action_logger.py mark-prospect --row 1 --status sent --prospect-name \"NAME\" --prospect-url \"URL\" --contact-path \"CONTACT_PATH\" --personalization-note \"WHY_THIS_FITS\" --add-tracker-row",
                "python3 action_logger.py mark-direct --row 1 --status sent --note \"CONTACT_OR_GROUP\" --add-tracker-row",
                "python3 action_logger.py mark-bid --row 1 --status sent --note \"JOB_URL\" --add-tracker-row",
                "python3 action_logger.py mark-application --row 1 --status submitted --note \"ACCOUNT_OR_APPLICATION_NOTE\" --add-tracker-row",
                "python3 action_logger.py log-income --channel \"Direct offer\" --platform Direct --offer \"$149 AI-assisted website QA rush\" --gross 149 --net 109.57 --hours 3 --paid",
                "python3 action_logger.py log-evidence --channel \"Direct offer\" --platform Direct --offer \"$149 AI-assisted website QA rush\" --evidence-type \"payment receipt\" --evidence-reference \"receipt-or-transaction-id\" --gross 149 --net 109.57 --hours 3",
                "```",
                "",
                "The goal is not complete until `progress_dashboard.md` shows verified net income of at least $100 for a real day.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print("wrote RUN_TODAY.md")


if __name__ == "__main__":
    main()
