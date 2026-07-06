#!/usr/bin/env python3
"""Generate platform-ready profile and gig copy from profile_assets_input.csv."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def load_profile(path: Path) -> dict[str, str]:
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    return {row["key"]: row.get("value", "").strip() for row in rows}


def val(profile: dict[str, str], key: str, default: str = "") -> str:
    return profile.get(key) or default


def generate(profile: dict[str, str]) -> str:
    primary = val(profile, "primary_skill", "spreadsheet cleanup")
    secondary = val(profile, "secondary_skill", "website testing")
    strengths = val(profile, "domain_strengths", "spreadsheets, web research, QA testing")
    tools = val(profile, "tools", "Google Sheets, Excel, Chrome")
    turnaround = val(profile, "turnaround", "24 hours")
    availability = val(profile, "availability", "10-20 hours per week")
    starting = val(profile, "starting_price", "$49")
    standard = val(profile, "standard_price", "$99")
    rush = val(profile, "rush_price", "$149")
    proof = val(profile, "proof_sample", "samples/spreadsheet_cleanup_offer.md")

    return f"""# Marketplace Profile Assets

Generated from `profile_assets_input.csv`. Replace any claim that is not true before posting.

## Upwork / Contra Headline

```text
{primary.title()} Specialist | {secondary.title()} | Fast Fixed-Scope Help
```

## Short Profile Bio

```text
I help small businesses, founders, and busy teams turn messy work into clean, usable deliverables. My strongest areas are {strengths}. I work with {tools}, and I prefer fixed-scope jobs with clear outcomes, fast turnaround, and practical communication.

Good first projects for me: {primary}, {secondary}, lead research spreadsheets, website/app testing reports, and AI-generated content cleanup. I can usually deliver a focused starter project within {turnaround}.
```

## AI Training / Data Annotation Bio

```text
I evaluate written and structured outputs for accuracy, clarity, instruction following, and usefulness. I am comfortable comparing multiple answers, identifying unsupported claims, checking whether an answer satisfies the prompt, and rewriting content so it is concise and correct. My strongest areas are {strengths}. I am available {availability} and I follow task instructions carefully before submitting judgments.
```

## Fiverr Gig 1: {primary.title()}

Title:

```text
I will clean and organize your spreadsheet into a usable table
```

Description:

```text
I will clean a messy spreadsheet and turn it into a clear, usable file. The standard package includes one file, up to 1,000 rows, cleaned headers, duplicate removal or flagging, standardized date/currency/status fields, basic formatting, and a short notes section explaining what changed.

Starter: {starting} for a small file or focused cleanup.
Standard: {standard} for one spreadsheet up to 1,000 rows.
Rush/Larger: {rush}+ depending on size and turnaround.

Please send the file, the desired format, and which columns matter most before I start.
```

Buyer requirements:

```text
Upload the spreadsheet file, describe the desired result, identify any columns that should not be changed, and tell me your preferred output format.
```

## Fiverr Gig 2: Website/App Testing

Title:

```text
I will test your website or app flow and send a clear bug report
```

Description:

```text
I will test one website or app flow and return a concise report with findings, severity, screenshots if relevant, and recommended fixes. I focus on issues that block signups, checkout, contact forms, navigation, readability, or buyer trust.

Starter: {starting} for one flow and up to 5 findings.
Standard: {standard} for desktop plus mobile or two flows.
Rush/Larger: {rush}+ for broader testing or faster turnaround.
```

## Direct Pitch

```text
Hi, I help with {primary} and {secondary}. I can deliver a fixed-scope result by {turnaround}: clean file/report, notes on what changed, and one revision if needed. My standard package is {standard}. If you send the file/site/link and desired outcome, I can confirm scope before starting.
```

## Proposal First-Line Options

```text
Your project needs a clean deliverable, not vague admin help. I can turn this into a usable spreadsheet with a summary tab by {turnaround}.
```

```text
I can test this flow like a first-time user and return a concise report with screenshots, severity, and recommended fixes.
```

```text
I can build this lead list as a structured spreadsheet with fit notes and public contact paths, then summarize which lead segment looks strongest.
```

## Proof Sample

Use this file as the proof-of-work reference:

```text
{proof}
```

## Claims to Avoid

- Do not claim years of experience you do not have.
- Do not say you are an expert in a regulated field unless you have credentials.
- Do not promise revenue, rankings, legal/medical/financial outcomes, or guaranteed acceptance.
- Do not offer unpaid tests outside the platform.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate marketplace profile assets.")
    parser.add_argument("--input", default="profile_assets_input.csv")
    parser.add_argument("--output", default="profile_assets.md")
    args = parser.parse_args()

    profile = load_profile(Path(args.input))
    Path(args.output).write_text(generate(profile), encoding="utf-8")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()

