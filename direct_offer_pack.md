# Direct $149 Offer Pack - 2026-07-03

Use this when platform approval, marketplace ranking, or payout delay is slowing the path to a verified $100 net day.

## Rule

Sell one narrow $149 rush service. Confirm scope before starting. Log the message, reply, booking, payment, and proof.

## 1. Spreadsheet cleanup rush

- Audience: small business owner, freelancer, coach, realtor, ecommerce seller, local service provider
- Channels: warm contact / LinkedIn / Facebook group / direct email
- Price: $149
- Turnaround: 24 hours
- Deliverable: cleaned file, standardized columns, duplicate flags, summary tab, change notes
- Proof asset: `samples/spreadsheet_cleanup_offer.md`

Message:

```text
Hi [name], I am taking one rush spreadsheet cleanup today. For $149 I will turn a messy sheet into a clean table with duplicate flags, standardized dates/currency/status fields, a summary tab, and notes on what changed. If you have a file that is slowing you down, send the file or a screenshot and I will confirm scope before starting.
```

## 2. Checkout or signup QA rush

- Audience: ecommerce store, SaaS founder, landing page owner, agency, local business with online booking
- Channels: warm contact / LinkedIn / Facebook group / direct email
- Price: $149
- Turnaround: 24 hours
- Deliverable: desktop/mobile test notes, screenshots, severity labels, recommended fixes, focused retest
- Proof asset: `samples/website_testing_report_sample.md`

Message:

```text
Hi [name], I am taking one rush website checkout/signup test today. For $149 I will test the flow on desktop and mobile and send screenshots, severity labels, and fix recommendations. If you want, send the URL and the one path you care about most.
```

## 3. AI content fact-check rush

- Audience: newsletter writer, agency, consultant, blogger, course creator, local business with blog
- Channels: warm contact / LinkedIn / Facebook group / direct email
- Price: $149
- Turnaround: 24 hours
- Deliverable: edited draft up to 2500 words, unsupported-claim flags, freshness notes, clean final copy
- Proof asset: `samples/ai_content_fact_check_sample.md`

Message:

```text
Hi [name], I am taking one rush AI-content cleanup today. For $149 I will edit up to 2,500 words for unsupported claims, stale facts, vague wording, and trust issues, then return clean copy plus notes. Send the draft or topic and I will confirm scope.
```

## 4. Lead research rush

- Audience: agency, recruiter, B2B consultant, local service company, freelancer
- Channels: warm contact / LinkedIn / Facebook group / direct email
- Price: $149
- Turnaround: 24 hours
- Deliverable: 75 public-source leads with company, website, role target, fit reason, contact path, notes
- Proof asset: `samples/lead_research_sample.csv`

Message:

```text
Hi [name], I am taking one rush lead-research job today. For $149 I will build a spreadsheet of 75 targeted leads with company, website, role target, fit reason, contact path, and notes from public sources. Tell me the niche and region and I will confirm scope.
```

## Posting Copy

```text
I have one $149 rush slot today for a narrow business cleanup task: spreadsheet cleanup, checkout/signup QA, AI-content fact-checking, or targeted lead research. I confirm scope before starting, keep the deliverable fixed, and send clear notes on what changed. Reply with the file/link/topic and what outcome you need.
```

## Logging

```bash
python3 action_logger.py mark-direct --row 1 --status sent --note "CONTACT_OR_GROUP" --add-tracker-row
python3 action_logger.py log-action --channel "Direct offer" --platform "Warm contact" --action "Sent $149 rush offer" --offer "Spreadsheet cleanup rush" --expected-pay 149 --status sent --next-follow-up 2026-07-04
python3 action_logger.py log-income --channel "Direct offer" --platform "Warm contact" --offer "Spreadsheet cleanup rush" --gross 149 --net 109.57 --hours 3 --paid
python3 action_logger.py log-evidence --channel "Direct offer" --platform "Warm contact" --offer "Spreadsheet cleanup rush" --evidence-type "payment receipt" --evidence-reference "receipt-or-transaction-id" --gross 149 --net 109.57 --hours 3
```

## Safety

- Do not accept checks from strangers for direct work.
- Do not buy equipment, gift cards, crypto, inventory, or software to unlock a job.
- Do not ask for passwords; have the client type them.
- For local work, use public/safe meeting norms and do not take work outside your ability, tools, or insurance comfort.
