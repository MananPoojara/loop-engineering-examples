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
    ["generate_profile_assets.py", "--input", "profile_assets_input.csv", "--output", "profile_assets.md"],
    ["net_profit_calculator.py", "--input", "sample_profit_scenarios.csv", "--output", "profit_results.csv"],
    ["daily_checklist.py", "--profile", "user_profile_template.csv", "--output", "daily_checklist.md", "--top", "12"],
    ["generate_execution_sprint.py", "--bid-queue", "bid_queue.csv", "--tracker", "daily_execution_tracker.csv", "--output", "execution_sprint.md"],
    [
        "followup_manager.py",
        "--bid-queue",
        "bid_queue.csv",
        "--direct-queue",
        "direct_outreach_queue.csv",
        "--outbound-batch",
        "today_outbound_batch.csv",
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
        "--tracker",
        "daily_execution_tracker.csv",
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
        "--evidence-log",
        "evidence_log.csv",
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
                "1. Open `today_priority_plan.md` and work from the top.",
                "2. Open `today_outbound_batch.md` and send the first direct $149 rush messages.",
                "3. Open `direct_offer_pack.md` if you need the offer details.",
                "4. Open `execution_sprint.md` and send the first fixed-service bids.",
                "5. Open `follow_up_queue.md` and handle every due follow-up.",
                "6. Use `profile_assets.md` when filling marketplace or AI-training profiles.",
                "7. Complete the listed AI training applications.",
                "8. Log every action in `daily_execution_tracker.csv`, `direct_outreach_queue.csv`, and `bid_queue.csv`.",
                "9. Log paid proof in `evidence_log.csv` with `action_logger.py log-evidence`.",
                "10. Run `python3 run_daily_system.py` again after logging to refresh the dashboards.",
                "",
                "Examples:",
                "",
                "```bash",
                "python3 action_logger.py mark-outbound --row 1 --status sent --note \"CONTACT_OR_GROUP\" --add-tracker-row",
                "python3 action_logger.py mark-direct --row 1 --status sent --note \"CONTACT_OR_GROUP\" --add-tracker-row",
                "python3 action_logger.py mark-bid --row 1 --status sent --note \"JOB_URL\" --add-tracker-row",
                "python3 action_logger.py log-income --channel \"Freelance service\" --platform Upwork --offer \"Spreadsheet cleanup\" --gross 149 --net 109.57 --hours 3 --paid",
                "python3 action_logger.py log-evidence --channel \"Freelance service\" --platform Upwork --offer \"Spreadsheet cleanup\" --evidence-type \"platform receipt\" --evidence-reference \"screenshot-or-transaction-id\" --gross 149 --net 109.57 --hours 3",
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
