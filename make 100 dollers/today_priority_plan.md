# Today Priority Plan - 2026-07-03

Objective: move from zero verified income toward a real, repeatable $100 net day.

## Current Constraint

- Verified net income: $0.00
- Remaining verified net needed: $100.00
- Bid queue status: not_started=12
- Direct-offer queue status: not_started=4
- Outbound batch status: not_started=20
- Tracker status: not_started=41
- Due follow-ups: 0 (0 bid, 0 direct, 0 tracker)

## Priority Order

1. Send the first 5 rows from `today_outbound_batch.md`. These are concrete prospect searches and messages for the direct $149 rush offers.
   - Outbound row 1: Spreadsheet cleanup rush - Google Search - small business spreadsheet pain
   - Outbound row 2: Spreadsheet cleanup rush - LinkedIn - founders and operators
   - Outbound row 3: Spreadsheet cleanup rush - Google Search - B2B agencies and recruiters
   - Outbound row 4: Spreadsheet cleanup rush - Google Search - small business spreadsheet pain
   - Outbound row 5: Spreadsheet cleanup rush - LinkedIn - founders and operators
2. Send the next 6 fixed-service bids. Use $99 only for small jobs; push $149 for rush or same-day work so net can clear $100.
   - Bid row 1: Upwork - spreadsheet cleanup - $99-$149
   - Bid row 2: Upwork - google sheets cleanup - $99-$149
   - Bid row 3: Upwork - excel formatting - $99-$149
   - Bid row 4: Upwork - website testing - $99-$149
   - Bid row 5: Upwork - checkout flow QA - $99-$149
   - Bid row 6: Upwork - lead research spreadsheet - $99-$149
3. Submit the next 4 AI-training applications or assessments for higher repeatability.
   - Tracker row 1: DataAnnotation - $20-$60+/hr
   - Tracker row 2: Outlier - Varies; salary data around $30/hr for trainer roles
   - Tracker row 8: Appen - Project-specific
   - Tracker row 9: TELUS Digital AI Community - Role-specific
4. Fill paid-research screeners after the direct cash and bid work. Treat these as high-value lottery tickets, not today-cash guarantees.
   - Tracker row 3: User Interviews - Average study over $45
   - Tracker row 4: Respondent - $50-$400+ per study
   - Tracker row 30: CloudResearch Connect - Supplement only; apply hourly floor

## Fastest Cash Lanes

- Direct client / local marketplace: speed 5/5; same day if client pays at completion; self-arranged estimate
  Decision: Fastest route but verify buyer identity; avoid fake checks upfront payment crypto and off-platform pressure from strangers
- Instawork: speed 5/5; Instapay eligible portion can be deposited within about 1 hour after eligible shift clock-out/confirmation
  Decision: Fast cash bridge where available; not every shift or worker is eligible for instant pay
- Qwick: speed 4/5; instant payout in about 30 minutes after time is verified; verification may take up to 48 hours and instant pay fee applies
  Decision: Good cash bridge; account eligibility and time verification control payout speed
- Indeed Flex: speed 4/5; same-day pay can allow access to part of earnings after a shift; standard payroll is Friday
  Decision: Useful urgent-cash lane where available
- Amazon Flex: speed 3/5; earnings available on next scheduled payment day; Instant Pay requires Amazon Flex Debit Card
  Decision: Use only after mileage math; not always same-day cash

## Commands To Use

```bash
python3 action_logger.py mark-outbound --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-direct --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py mark-bid --row 1 --status sent --note "JOB_URL" --add-tracker-row
python3 action_logger.py log-action --channel "AI training" --platform DataAnnotation --action "Submitted assessment" --status submitted --next-follow-up 2026-07-04
python3 action_logger.py log-income --channel "Freelance service" --platform Direct --offer "$149 rush spreadsheet cleanup" --gross 149 --net 109.57 --hours 3 --paid
python3 action_logger.py log-evidence --channel "Freelance service" --platform Direct --offer "$149 rush spreadsheet cleanup" --evidence-type "payment receipt" --evidence-reference "receipt-or-transaction-id" --gross 149 --net 109.57 --hours 3
python3 run_daily_system.py
```

## Stop Rules

- Do not start Upwork fixed-price work until the milestone is funded.
- Do not treat Fiverr, Respondent, or unpaid research screeners as same-day cash.
- Reject fake checks, crypto transfers, task optimization, rating/liking jobs, and any route requiring payment to unlock work.
- If no bids are sent today, the system has made no market contact and the goal has not moved materially.
