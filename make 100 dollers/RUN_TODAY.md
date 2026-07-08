# Run Today

1. Open `actual_progress_check_2026-07-07.md` and treat it as the rule: no more research until 20 real submissions/messages are sent and logged.
2. Open `send_console_2026-07-07.html` in a browser and send the direct $149 founder messages.
3. Open `send_apply_now_20_2026-07-07.md` and work the 20 current live targets before researching more.
4. Open `direct_outreach_sample_findings_2026-07-07.md` while sending the direct $149 founder messages.
5. Open `direct_contact_paths_2026-07-07.md` to choose the exact public channel for each direct pitch.
6. Open `submission_workbench_2026-07-07.md` while submitting the first 12 targets.
7. Open `submit_next_12_2026-07-07.md` and submit 12 applications, screeners, bids, or direct messages before more research.
8. Open `named_outreach_targets_2026-07-07.md` and send the $149 QA pitch to named founder/product targets.
9. Open `apply_now_batch_2026-07-07.md` and submit the highest-fit applications first.
10. Open `high_ticket_sources_2026-07-07.md` for expert networks and higher-paying research panels.
11. Open `live_work_leads.md` and continue the live-searched targets before more planning.
12. Open `today_priority_plan.md` and work from the top.
13. Open `today_outbound_batch.md` and send the first direct $149 rush messages.
14. Open `prospect_capture_queue.md` while searching; log named prospects with `mark-prospect`.
15. Open `direct_offer_pack.md` if you need the offer details.
16. Use `portfolio_proof_packet.md` if anyone asks for examples.
17. If a prospect replies, open `reply_to_payment_playbook.md` and `fulfillment_kits.md` before accepting the job.
18. Open `execution_sprint.md` and send the first fixed-service bids.
19. Open `follow_up_queue.md` and handle every due follow-up, including named prospects from `prospect_capture_queue.csv`.
20. Open `remote_application_queue.md` for AI-training, expert-network, and paid-research applications.
21. Open `source_health_report.md` before spending time on a platform that looks stale or redirects unexpectedly.
22. Use `application_answer_pack.md` before submitting AI-training, paid-research, or support applications.
23. Use `profile_assets.md` when filling marketplace profiles or freelance gigs.
24. Check `queue_consistency_report.md` after logging named prospects.
25. Log every action in `daily_execution_tracker.csv`, `prospect_capture_queue.csv`, `direct_outreach_queue.csv`, `bid_queue.csv`, and `remote_application_queue.csv`.
26. Log paid proof in `evidence_log.csv` with `action_logger.py log-evidence`.
27. Run `python3 run_daily_system.py` again after logging to refresh the dashboards.

Examples:

```bash
python3 action_logger.py mark-outbound --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-prospect --row 1 --status sent --prospect-name "NAME" --prospect-url "URL" --contact-path "CONTACT_PATH" --personalization-note "WHY_THIS_FITS" --add-tracker-row
python3 action_logger.py mark-direct --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-bid --row 1 --status sent --note "JOB_URL" --add-tracker-row
python3 action_logger.py mark-application --row 1 --status submitted --note "ACCOUNT_OR_APPLICATION_NOTE" --add-tracker-row
python3 action_logger.py log-income --channel "Direct offer" --platform Direct --offer "$149 AI-assisted website QA rush" --gross 149 --net 109.57 --hours 3 --paid
python3 action_logger.py log-evidence --channel "Direct offer" --platform Direct --offer "$149 AI-assisted website QA rush" --evidence-type "payment receipt" --evidence-reference "receipt-or-transaction-id" --gross 149 --net 109.57 --hours 3
```

The goal is not complete until `progress_dashboard.md` shows verified net income of at least $100 for a real day.
