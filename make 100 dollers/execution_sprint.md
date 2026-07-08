# 90-Minute $100/day Execution Sprint - 2026-07-07

Goal: produce at least one real-world signal today: sent proposal, submitted application, qualified reply, booked call, paid task, or rejected bad opportunity.

## Block 1: Direct Outbound - 35 minutes

Send these first. This is the fastest laptop-only lane because it does not wait for platform ranking or approval. Use `prospect_capture_queue.md` to record the specific person/business before sending.

### Outbound 1: AI-assisted website QA rush - LinkedIn

- Search URL: https://www.linkedin.com/search/results/all/?keywords=shopify+store+contact+remote+US
- Prospect type: founders and operators
- Message: Hi [name], I am taking one rush website checkout/signup test today. For $149 I will test the flow on desktop and mobile and send screenshots, severity labels, and fix recommendations. I use a laptop, browser testing, and AI-assisted note cleanup so the report is concise. Send the URL and the one path you care about most.
- After sending: `python3 action_logger.py mark-outbound --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row`

### Outbound 2: AI-assisted website QA rush - Google Maps

- Search URL: https://www.google.com/maps/search/saas%20founder%20signup%20flow
- Prospect type: local businesses with booking/order flows
- Message: Hi [name], I am taking one rush website checkout/signup test today. For $149 I will test the flow on desktop and mobile and send screenshots, severity labels, and fix recommendations. I use a laptop, browser testing, and AI-assisted note cleanup so the report is concise. Send the URL and the one path you care about most.
- After sending: `python3 action_logger.py mark-outbound --row 2 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row`

### Outbound 3: AI-assisted website QA rush - Google Search

- Search URL: https://www.google.com/search?q=ecommerce+checkout+issues
- Prospect type: ecommerce stores
- Message: Hi [name], I am taking one rush website checkout/signup test today. For $149 I will test the flow on desktop and mobile and send screenshots, severity labels, and fix recommendations. I use a laptop, browser testing, and AI-assisted note cleanup so the report is concise. Send the URL and the one path you care about most.
- After sending: `python3 action_logger.py mark-outbound --row 3 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row`

### Outbound 4: AI-assisted website QA rush - LinkedIn

- Search URL: https://www.linkedin.com/search/results/all/?keywords=landing+page+agency+contact
- Prospect type: founders and operators
- Message: Hi [name], I am taking one rush website checkout/signup test today. For $149 I will test the flow on desktop and mobile and send screenshots, severity labels, and fix recommendations. I use a laptop, browser testing, and AI-assisted note cleanup so the report is concise. Send the URL and the one path you care about most.
- After sending: `python3 action_logger.py mark-outbound --row 4 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row`

### Outbound 5: AI-assisted website QA rush - Google Maps

- Search URL: https://www.google.com/maps/search/online%20booking%20website%20small%20business
- Prospect type: local businesses with booking/order flows
- Message: Hi [name], I am taking one rush website checkout/signup test today. For $149 I will test the flow on desktop and mobile and send screenshots, severity labels, and fix recommendations. I use a laptop, browser testing, and AI-assisted note cleanup so the report is concise. Send the URL and the one path you care about most.
- After sending: `python3 action_logger.py mark-outbound --row 5 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row`

## Block 2: Fixed-Service Bids - 25 minutes

### Bid 1: Upwork - spreadsheet cleanup

- Search URL: https://www.upwork.com/nx/search/jobs/?q=spreadsheet+cleanup
- Target price: $99-$149
- Proposal: I can clean this spreadsheet into a consistent table and add a summary tab so it is usable. The $149 rush version includes standardized headers, duplicate flags, cleaned dates/currency/status fields, a summary tab, and change notes within 24 hours after receiving the file.
- After sending: update `bid_queue.csv` status to `sent` and add the job URL in notes.

### Bid 2: Upwork - google sheets cleanup

- Search URL: https://www.upwork.com/nx/search/jobs/?q=google+sheets+cleanup
- Target price: $99-$149
- Proposal: I can clean this Google Sheet into a consistent table and add a summary tab. The $149 rush version includes standardized columns, duplicate flags, cleaned dates/currency/status values, and clear notes on what changed.
- After sending: update `bid_queue.csv` status to `sent` and add the job URL in notes.

### Bid 3: Upwork - excel formatting

- Search URL: https://www.upwork.com/nx/search/jobs/?q=excel+formatting
- Target price: $99-$149
- Proposal: I can format and clean this Excel file so it is easier to read, filter, and summarize. The $149 rush version includes standardized headers, cleaned key fields, table formatting, and a short summary tab.
- After sending: update `bid_queue.csv` status to `sent` and add the job URL in notes.

### Bid 4: Upwork - website testing

- Search URL: https://www.upwork.com/nx/search/jobs/?q=website+testing
- Target price: $99-$149
- Proposal: I can test the signup/checkout flow and return a concise report with screenshots, severity, and recommended fixes. The $149 rush version focuses on issues that block conversion or create buyer confusion, not generic opinions.
- After sending: update `bid_queue.csv` status to `sent` and add the job URL in notes.

## Block 3: AI Training Applications - 20 minutes

Open `application_answer_pack.md` first. Use it for truthful draft answers and assessment guardrails.

1. Application row 1: DataAnnotation - Apply and complete assessment - ok
   - $100/day path: 2-5 paid hours if accepted at advertised $20-$60+/hr
   - Note: Assessment gate; work availability is not guaranteed | Medium: impersonators may copy platform names; use official domain only

2. Application row 2: Outlier - Apply and choose strongest domain - ok
   - $100/day path: 2-5 paid hours if accepted; many AI trainer listings cluster around $25-$50/hr
   - Note: Assessment gate; project availability varies | Medium: use official site and verified communications

3. Application row 3: Appen - Create profile and check projects - ok
   - $100/day path: Several short projects or a part-time rater role can reach $100 on good days
   - Note: Availability varies by country/language; rates often project-specific | Low-medium: reject any off-platform payment request

## Block 4: Log and Follow Up - 10 minutes

- Update `daily_execution_tracker.csv` for every application or proposal sent.
- If a reply asks for examples, send the matching sample from `portfolio_proof_packet.md`.
- If a reply asks for price or next steps, open `reply_to_payment_playbook.md` and `fulfillment_kits.md` before accepting.
- If a route requires anything outside laptop + internet + Codex/Claude, reject or defer it.
- Regenerate `progress_dashboard.md` after logging.

## Stop Conditions

- Stop any opportunity that asks for upfront payment, fake checks, crypto, app optimization, liking/rating tasks, or off-platform payment before trust exists.
- Stop any job below the hourly floor unless it is a deliberate short filler task.
