# Today Priority Plan - 2026-07-07

Objective: move from zero verified income toward a real, repeatable $100 net day.

## Current Constraint

- Verified net income: $0.00
- Remaining verified net needed: $100.00
- Bid queue status: not_started=12
- Direct-offer queue status: not_started=5
- Outbound batch status: not_started=20
- Tracker status: not_started=22
- Due follow-ups: 0 (0 bid, 0 direct, 0 prospect, 0 tracker)

## Priority Order

1. Open `actual_progress_check_2026-07-07.md` and apply its gate: no more research until 20 real applications, screeners, bids, or direct messages are sent and logged.
2. Open `send_console_2026-07-07.html` in a browser and send the direct $149 founder messages. It has copy buttons, public contact links, and log commands.
3. Open `send_apply_now_20_2026-07-07.md` and work the 20 current live targets before researching more. It starts with direct $149 founder outreach, then AI-training, paid-research, and paid-testing applications.
4. Open `direct_outreach_sample_findings_2026-07-07.md` while sending the direct founder messages. Use the 3 sample findings to make each $149 pitch specific.
5. Open `direct_contact_paths_2026-07-07.md` to choose the exact public channel for each direct pitch.
6. Open `submission_workbench_2026-07-07.md` while submitting the first 12 targets. It has exact profile copy, fit gates, and logging commands.
7. Open `submit_next_12_2026-07-07.md` and submit 12 applications, screeners, bids, or direct messages before more research.
8. Open `named_outreach_targets_2026-07-07.md` and send the $149 QA pitch to named founder/product targets. These are direct-cash attempts, not research.
9. Open `apply_now_batch_2026-07-07.md` and submit the highest-fit applications first. This is the current live-search batch with specific AI-training, paid-research, testing, and freelance links.
10. Send the first 5 rows from `today_outbound_batch.md`. Use `prospect_capture_queue.md` to record each named prospect before logging the sent message.
   - Outbound row 1: AI-assisted website QA rush - LinkedIn - founders and operators
   - Outbound row 2: AI-assisted website QA rush - Google Maps - local businesses with booking/order flows
   - Outbound row 3: AI-assisted website QA rush - Google Search - ecommerce stores
   - Outbound row 4: AI-assisted website QA rush - LinkedIn - founders and operators
   - Outbound row 5: AI-assisted website QA rush - Google Maps - local businesses with booking/order flows
11. Send the next 6 fixed-service bids. Use $99 only for small jobs; push $149 for rush or same-day work so net can clear $100.
   - Bid row 1: Upwork - spreadsheet cleanup - $99-$149
   - Bid row 2: Upwork - google sheets cleanup - $99-$149
   - Bid row 3: Upwork - excel formatting - $99-$149
   - Bid row 4: Upwork - website testing - $99-$149
   - Bid row 5: Upwork - checkout flow QA - $99-$149
   - Bid row 6: Upwork - lead research spreadsheet - $99-$149
12. Submit the next 4 AI-training applications or assessments from `remote_application_queue.md`. These are ordered by source-health first, then platform priority.
   - Application row 1: DataAnnotation - ok - 2-5 paid hours if accepted at advertised $20-$60+/hr
   - Application row 2: Outlier - ok - 2-5 paid hours if accepted; many AI trainer listings cluster around $25-$50/hr
   - Application row 3: Appen - ok - Several short projects or a part-time rater role can reach $100 on good days
   - Application row 4: OneForma - ok - Stack AI/data tasks; $100/day depends on accepted projects and rates
13. Fill paid-research screeners after the direct cash and bid work. Treat these as high-value lottery tickets, not today-cash guarantees.
   - Application row 29: Respondent - ok - One accepted $100 study or several smaller studies
   - Application row 31: Prolific - ok - Mostly supplement; $100 day is unlikely without exceptional study flow
   - Application row 32: Dscout - ok - One selected diary/live mission can contribute meaningfully; express missions are smaller
14. If any prospect replies, open `reply_to_payment_playbook.md`, `portfolio_proof_packet.md`, and `fulfillment_kits.md`; confirm scope and payment before starting work.

## Fastest Cash Lanes

- Warm contacts / LinkedIn / direct email: speed 5/5; same day if client pays at completion; self-arranged estimate
  Decision: Fastest laptop-only route; use traceable payment and reject fake checks upfront payments crypto and rating tasks
- AI-assisted website QA rush: speed 5/5; same day if direct client pays at completion; self-arranged estimate
  Decision: Best fit for laptop plus Codex/Claude because delivery is browser testing screenshots and concise report writing
- Spreadsheet cleanup rush: speed 5/5; same day if direct client pays at completion; self-arranged estimate
  Decision: Good laptop-only route using Sheets Excel-compatible files and AI-assisted cleanup notes
- Small script or automation triage: speed 4/5; same day if direct client pays at completion; self-arranged estimate
  Decision: Use Codex for drafts but accept only narrow low-risk tasks you can verify
- Upwork: speed 2/5; fixed-price work should start only after milestone is funded; funds release after approval or review period
  Decision: Prioritize funded fixed-price work; do not start unfunded milestones

## Commands To Use

```bash
python3 action_logger.py mark-outbound --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-prospect --row 1 --status sent --prospect-name "NAME" --prospect-url "URL" --contact-path "CONTACT_PATH" --personalization-note "WHY_THIS_FITS" --add-tracker-row
python3 action_logger.py mark-direct --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-bid --row 1 --status sent --note "JOB_URL" --add-tracker-row
python3 action_logger.py log-action --channel "AI training" --platform DataAnnotation --action "Submitted assessment" --status submitted --next-follow-up 2026-07-08
python3 action_logger.py log-income --channel "Direct offer" --platform Direct --offer "$149 AI-assisted website QA rush" --gross 149 --net 109.57 --hours 3 --paid
python3 action_logger.py log-evidence --channel "Direct offer" --platform Direct --offer "$149 AI-assisted website QA rush" --evidence-type "payment receipt" --evidence-reference "receipt-or-transaction-id" --gross 149 --net 109.57 --hours 3
python3 run_daily_system.py
```

## Stop Rules

- Do not start Upwork fixed-price work until the milestone is funded.
- Do not treat Fiverr, Respondent, or unpaid research screeners as same-day cash.
- Do not do custom unpaid tests; send `portfolio_proof_packet.md` instead.
- Reject fake checks, crypto transfers, task optimization, rating/liking jobs, and any route requiring payment to unlock work.
- If no applications, screeners, bids, or direct messages are submitted today, the system has made no market contact and the goal has not moved materially.
