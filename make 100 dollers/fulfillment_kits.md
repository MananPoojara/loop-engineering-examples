# Laptop-Only Fulfillment Kits

Use this after a prospect replies. The goal is to close one narrow $149 job, deliver it from a laptop, and collect proof of payment.

## Universal Acceptance Rules

- Confirm the exact deliverable before starting.
- Keep the job narrow enough to finish in 2-4 focused hours.
- Do not accept production credentials, bank data, medical/legal/financial advice tasks, password handling, fake-check payments, crypto tasks, review/rating manipulation, or anything requiring upfront spend.
- Ask for a traceable payment path or platform-funded milestone before delivery when trust is low.
- Log the booking, income, hours, and proof in `daily_execution_tracker.csv` and `evidence_log.csv`.

## Close Message

```text
Yes, I can do that as a fixed $149 rush job. Before I start, please send:

1. The URL/file/draft/task details.
2. The one outcome you care about most.
3. Any limits: pages to avoid, columns not to change, claims not to edit, or tools not to use.
4. Preferred delivery format.

I will confirm scope first. If it fits the $149 rush package, I will deliver the report/file/notes within 24 hours.
```

## Website QA Rush

Use for: ecommerce checkout, signup, contact form, booking flow, landing page trust review.

Ask for:
- Public URL.
- One flow to test.
- Desktop only, mobile only, or both.
- Any test account or coupon code if required. Do not ask for sensitive credentials.

Timebox:
- 20 minutes: understand flow and define path.
- 60-90 minutes: test desktop and mobile-sized browser.
- 45 minutes: write report with screenshots and severity.
- 20 minutes: final pass and delivery message.

Deliver:
- `deliverables/website_qa_report_template.md`
- Screenshots named clearly.
- Short summary: top 3 blockers, quick wins, optional retest note.

Claude/Codex help:
- Use Claude to tighten wording and severity labels after you collect evidence.
- Use Codex only for small browser-console interpretation or reproducible issue notes. Do not invent findings.

## Spreadsheet Cleanup Rush

Use for: CSV, Excel-compatible files, Google Sheets exports, lead lists, sales/order lists, simple operations trackers.

Ask for:
- File or share link.
- Desired output format.
- Columns that must not change.
- Definition of duplicates.
- Required summary fields.

Timebox:
- 20 minutes: inspect data and confirm scope.
- 90-150 minutes: clean headers, obvious duplicates, dates, currency, statuses, blanks.
- 30 minutes: create summary tab or notes.
- 20 minutes: final QA and delivery message.

Deliver:
- Cleaned file.
- `deliverables/spreadsheet_cleanup_change_log.md`
- Notes on what changed and what you did not change.

Claude/Codex help:
- Ask Codex for formulas, validation checks, or small cleanup scripts on local copies.
- Do not upload sensitive client data into tools unless the client explicitly allows it.

## Small Script Or Automation Triage

Use for: one repetitive CSV/spreadsheet/browser/content workflow, small bug triage, reproducible fix checklist.

Accept only:
- One input file or one public page.
- One narrow output.
- Non-critical workflow.
- No secrets, production credentials, payment systems, regulated data, or destructive actions.

Deliver:
- `deliverables/automation_triage_report.md`
- Optional script only if it is simple and tested on sample data.
- Clear run instructions and limitations.

## AI Content Fact-Check Rush

Use for: AI-written blog posts, landing pages, emails, product descriptions, newsletters.

Ask for:
- Draft text.
- Intended audience.
- Claims that must stay.
- Sources the buyer already trusts.

Deliver:
- Edited draft.
- `deliverables/content_fact_check_report.md`
- Claim list: supported, needs source, softened, removed.

Rule:
- Do not fabricate citations or guarantee legal, medical, financial, ranking, or revenue outcomes.

## Lead Research Rush

Use for: one niche, one geography or segment, one buyer profile.

Ask for:
- Target niche.
- Geography.
- Exclusions.
- Required fields.
- Public-source-only confirmation.

Deliver:
- `deliverables/lead_research_template.csv`
- 75 rows if scope is narrow.
- Short segment summary.

Rule:
- Use public contact paths only. Do not scrape private data, bypass access controls, or spam.

## Completion Logging

```bash
python3 action_logger.py log-income --channel "Direct offer" --platform Direct --offer "$149 AI-assisted website QA rush" --gross 149 --net 109.57 --hours 3 --paid
python3 action_logger.py log-evidence --channel "Direct offer" --platform Direct --offer "$149 AI-assisted website QA rush" --evidence-type "payment receipt" --evidence-reference "receipt-or-transaction-id" --gross 149 --net 109.57 --hours 3
python3 run_daily_system.py
```
