# Evidence Checklist

Use this before treating any logged income as progress toward the $100/day goal.

## Counts As Verified

- Platform payout receipt, completed-job screen, or invoice marked paid.
- Bank, PayPal, Stripe, Venmo, Cash App, or cash receipt reference.
- Gross amount, fees, expenses, tax reserve, and net amount are recorded.
- Date paid or booked is recorded.
- Hours and mileage are recorded when they affect net hourly pay.
- The opportunity did not require upfront payment, fake checks, crypto transfers, review manipulation, or off-platform payment before trust was established.

## Does Not Count Yet

- A promising reply.
- An application submitted.
- A proposal sent.
- A booked job with no payment proof.
- Gross revenue without fees, expenses, or tax reserve.
- Screenshots or claims that cannot be tied to a real platform, client, or transaction.

## Log Evidence

```bash
python3 action_logger.py log-evidence --channel "Freelance service" --platform Upwork --offer "Spreadsheet cleanup" --evidence-type "platform receipt" --evidence-reference "screenshot-or-transaction-id" --gross 149 --net 109.57 --hours 3
```

After logging evidence, run:

```bash
python3 run_daily_system.py
```
