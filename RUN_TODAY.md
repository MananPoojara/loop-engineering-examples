# Run Today

1. Open `today_priority_plan.md` and work from the top.
2. Open `today_outbound_batch.md` and send the first direct $149 rush messages.
3. Open `direct_offer_pack.md` if you need the offer details.
4. Open `execution_sprint.md` and send the first fixed-service bids.
5. Open `follow_up_queue.md` and handle every due follow-up.
6. Use `profile_assets.md` when filling marketplace or AI-training profiles.
7. Complete the listed AI training applications.
8. Log every action in `daily_execution_tracker.csv`, `direct_outreach_queue.csv`, and `bid_queue.csv`.
9. Log paid proof in `evidence_log.csv` with `action_logger.py log-evidence`.
10. Run `python3 run_daily_system.py` again after logging to refresh the dashboards.

Examples:

```bash
python3 action_logger.py mark-outbound --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-direct --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-bid --row 1 --status sent --note "JOB_URL" --add-tracker-row
python3 action_logger.py log-income --channel "Freelance service" --platform Upwork --offer "Spreadsheet cleanup" --gross 149 --net 109.57 --hours 3 --paid
python3 action_logger.py log-evidence --channel "Freelance service" --platform Upwork --offer "Spreadsheet cleanup" --evidence-type "platform receipt" --evidence-reference "screenshot-or-transaction-id" --gross 149 --net 109.57 --hours 3
```

The goal is not complete until `progress_dashboard.md` shows verified net income of at least $100 for a real day.
