# Fixed-Service Bid Pack

Use this for the current top-ranked route: one $99-$149 fixed deliverable sold through Upwork, Fiverr, Contra, Freelancer, local businesses, or direct outreach. Use $149 for rush, same-day, or larger jobs because a $99 gross job usually does not clear $100 net after reserves.

## Best First Offers

### 1. Spreadsheet Cleanup

Price:

- Starter: $49 for up to 300 rows.
- Standard: $99 for up to 1,000 rows.
- Rush: $149 for 24-hour delivery or larger files.

Proposal:

```text
I can clean this spreadsheet into a consistent table and add a summary tab so it is usable. The $149 rush version includes standardized headers, duplicate flags, cleaned dates/currency/status fields, a summary tab, and change notes within 24 hours after receiving the file.
```

Search terms:

```text
spreadsheet cleanup
excel formatting
google sheets cleanup
data cleanup
csv cleanup
dashboard summary
```

### 2. Website or App Testing Report

Price:

- Starter: $49 for one flow.
- Standard: $99 for desktop plus mobile or two flows.
- Retest: included once in standard package.

Proposal:

```text
I can test the signup/checkout flow and return a concise report with screenshots, severity, and recommended fixes. I focus on issues that block conversion or create buyer confusion, not generic opinions. The $149 rush version includes desktop, mobile, and one focused retest after fixes.
```

Search terms:

```text
website testing
QA test
bug report
checkout flow
user testing
mobile website review
```

### 3. Lead Research Spreadsheet

Price:

- Starter: $49 for 25 leads.
- Standard: $149 for 75 targeted leads.
- Larger: $149-$249 depending on quality and fields.

Proposal:

```text
I can build a clean lead spreadsheet for this niche with company name, website, role target, fit reason, contact path, and notes. For $149 I will deliver 75 targeted leads using public sources only and include a short summary of which lead segments look strongest.
```

Search terms:

```text
lead research
prospect list
web research
contact research
B2B leads
market research spreadsheet
```

### 4. AI Content Fact-Check and Rewrite

Price:

- Starter: $49 for up to 700 words.
- Standard: $99 for up to 1,500 words.
- Larger: $149-$249 depending on complexity.

Proposal:

```text
I can review this AI-generated draft for unsupported claims, stale facts, vague wording, and reader trust issues. For $149 I will edit up to 2,500 words, flag claims that need sources, and return a clean version plus a short notes section explaining the main fixes.
```

Search terms:

```text
AI content editing
fact check article
rewrite AI content
content QA
blog editing
accuracy review
```

## Rules for Winning First Jobs

- Bid on small urgent tasks, not broad ongoing roles.
- Mention the buyer's exact deliverable in the first sentence.
- Offer a fixed scope and deadline.
- Include one sample link or paste a short sample format.
- Avoid jobs with vague requirements, unpaid tests, or off-platform payment pressure.
- Do not underprice below $49 unless it creates a clear review or repeat-work path.

## 10-Bid Daily Routine

1. Search each term set above.
2. Open jobs posted in the last 24-72 hours.
3. Skip jobs with more than 50 proposals unless the fit is unusually strong.
4. Send 10 tailored bids.
5. Log each bid in [daily_execution_tracker.csv](/home/server/Downloads/make_100Doller_day/daily_execution_tracker.csv).
6. Follow up once after 24 hours if the platform allows it.

You can generate the first queue with:

```bash
python3 generate_search_links.py --links generated_search_links.md --bid-queue bid_queue.csv
```
