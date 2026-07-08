# Reply To Payment Playbook

Use this after any prospect replies. The objective is to turn interest into a clear scope, payment path, and deliverable without accepting risky work.

## Reply Triage

| Reply type | Your next move |
|---|---|
| Interested / asks how it works | Confirm scope and quote the fixed $149 rush job. |
| Asks for proof | Send one relevant sample from `portfolio_proof_packet.md`. |
| Says price is high | Offer the $49 starter only if the scope is much smaller; do not discount the full rush package below the $100 net target. |
| Wants unpaid test work | Offer the sample packet instead; do not perform custom unpaid work. |
| Wants password, bank, customer, medical, legal, or production access | Decline or ask for safe public/exported data only. |
| Mentions checks, crypto, equipment purchase, gift cards, payment forwarding, or task optimization | Stop and log as rejected scam/risk. |

## Scope Confirmation Message

```text
Yes, I can help with that as a fixed $149 rush job if the scope fits. Please send the URL/file/draft/topic, the one outcome you care about most, any limits I should follow, and your preferred delivery format. I will confirm the exact scope before starting.
```

## Proof Message

```text
Here is the sample format I use: [paste the relevant sample file path from portfolio_proof_packet.md]. The sample shows the structure of the deliverable; your job would be customized to your URL/file/topic after scope is confirmed.
```

## Price Objection

```text
The $149 rush version is priced for a focused 24-hour deliverable with review notes and one revision. If you only need a smaller starter pass, I can quote a narrower $49 version, but it would include fewer findings/rows/edits and no broad cleanup.
```

## Payment / Milestone Message

```text
Before I start, let us use a traceable payment path or funded platform milestone. I can begin after scope is confirmed and payment/milestone is set. I do not accept checks, crypto, gift cards, or payment-forwarding arrangements.
```

## Delivery Message

```text
Delivered: [file/report link]. I included the main findings, what changed, and any limits or follow-up items. Please review and send any one revision request within the agreed scope.
```

## Decline Unsafe Work

```text
I cannot take this on because it requires access or payment handling that is outside my safe scope. I only work from public pages, exported files, non-sensitive drafts, or platform-approved tasks.
```

## Offer-Specific Close Lines

### AI-assisted website QA rush

```text
For $149, I can deliver desktop/mobile test notes, screenshots, severity labels, recommended fixes, focused retest within 24 hours after scope is confirmed.
```

### Spreadsheet cleanup rush

```text
For $149, I can deliver cleaned file, standardized columns, duplicate flags, summary tab, change notes within 24 hours after scope is confirmed.
```

### Small script or automation triage

```text
For $149, I can deliver one small script, bug triage note, automation plan, or reproducible fix checklist within 24 hours after scope is confirmed.
```

### AI content fact-check rush

```text
For $149, I can deliver edited draft up to 2500 words, unsupported-claim flags, freshness notes, clean final copy within 24 hours after scope is confirmed.
```

### Lead research rush

```text
For $149, I can deliver 75 public-source leads with company, website, role target, fit reason, contact path, notes within 24 hours after scope is confirmed.
```

## Log Every Step

```bash
python3 action_logger.py mark-outbound --row ROW --status replied --note "reply: asked for scope/proof"
python3 action_logger.py log-action --channel "Direct offer" --platform Direct --action "Confirmed scope" --offer "AI-assisted website QA rush" --expected-pay 149 --status scoped --next-follow-up 2026-07-08
python3 action_logger.py log-income --channel "Direct offer" --platform Direct --offer "$149 rush job" --gross 149 --net 109.57 --hours 3 --paid
python3 action_logger.py log-evidence --channel "Direct offer" --platform Direct --offer "$149 rush job" --evidence-type "payment receipt" --evidence-reference "receipt-or-transaction-id" --gross 149 --net 109.57 --hours 3
python3 run_daily_system.py
```

The $100/day goal is not complete until `progress_dashboard.md` shows verified net income of at least $100 for a real day.
