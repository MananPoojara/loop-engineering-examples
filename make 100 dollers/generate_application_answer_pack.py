#!/usr/bin/env python3
"""Generate truthful reusable answers for remote application forms."""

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


def bullet_list(value: str) -> str:
    items = [item.strip() for item in value.split(",") if item.strip()]
    return "\n".join(f"- {item}" for item in items)


def generate(profile: dict[str, str]) -> str:
    primary = val(profile, "primary_skill", "AI-assisted website QA and spreadsheet cleanup")
    secondary = val(profile, "secondary_skill", "small automation scripts and AI content fact-checking")
    strengths = val(profile, "domain_strengths", "web research, QA testing, spreadsheet cleanup, AI content review")
    tools = val(profile, "tools", "Laptop, internet, Google Sheets, Google Docs, Chrome")
    availability = val(profile, "availability", "20-35 hours per week")
    timezone = val(profile, "timezone", "US time zones")
    turnaround = val(profile, "turnaround", "24 hours")

    strengths_bullets = bullet_list(strengths)
    tools_bullets = bullet_list(tools)

    return f"""# Remote Application Answer Pack

Generated from `profile_assets_input.csv`. Treat this as reusable draft language, not a script to paste blindly. Replace any claim that is not true before submitting.

## Fast Form Fields

- Work type: remote AI training, data annotation, paid research, user testing, and fixed-scope freelance services.
- Availability: {availability}.
- Time zone: {timezone}.
- Tools available: {tools}.
- Strongest service offer: {primary}.
- Secondary offer: {secondary}.
- Preferred first project size: focused task with clear instructions, defined output, and {turnaround} turnaround when scope is small.

## One-Sentence Profile

```text
I evaluate written and structured outputs for accuracy, clarity, instruction following, and usefulness, with practical strengths in {strengths}.
```

## Short AI Training Bio

```text
I am interested in AI training and data annotation because the work rewards careful reading, accurate judgment, and clear explanations. I am comfortable comparing responses, checking whether an answer follows the prompt, identifying unsupported claims, and rewriting content so it is more useful. My strongest areas are {strengths}. I use {tools}, and I am available {availability}.
```

## Longer AI Training Bio

```text
I can help evaluate AI responses for instruction following, factual accuracy, clarity, completeness, tone, and usefulness. I work carefully from the rubric before making a judgment, and I explain decisions with concrete criteria instead of vague preferences. My practical strengths are {strengths}. I am most comfortable with tasks involving web research, QA-style review, spreadsheet/data cleanup, content evaluation, and small coding or automation checks when the platform allows those skills. I am available {availability} and can work in {timezone}.
```

## Common Question Answers

### Why are you interested in AI training?

```text
I like work that requires careful judgment and clear reasoning. AI training fits my strengths because I can compare outputs against instructions, spot missing or unsupported claims, and explain why one answer is more useful than another.
```

### What skills do you bring?

```text
My strongest skills are {strengths}. I am careful with written instructions, comfortable with structured review tasks, and able to produce concise notes that explain what changed or why a response was rated a certain way.
```

### What tools can you use?

```text
I can work with {tools}. I only use external tools or AI assistance when the platform instructions explicitly allow it.
```

### What is your availability?

```text
I am available {availability}, primarily in {timezone}. I prefer focused blocks where I can read the instructions carefully and submit consistent work.
```

### What domains should you choose?

Choose only domains you can judge truthfully. Based on the current profile, start with:

{strengths_bullets}

Avoid claiming professional credentials, regulated expertise, native-level language fluency, or work history that you cannot prove.

## Paid Research Profile Answers

Use for User Interviews, Respondent, Prolific, CloudResearch Connect, Dscout, and similar research panels.

### Good profile positioning

```text
I use a laptop and online productivity tools regularly, including {tools}. I can give practical feedback about websites, signup flows, spreadsheets, AI-assisted workflows, documentation, and online services that I genuinely use or test.
```

### Screening rule

Answer screeners literally. Do not stretch job titles, purchase authority, industry experience, income, location, devices owned, or software usage to qualify for a study.

### Studies to prioritize

- $75+ moderated interviews where your real background matches the screener.
- Website, SaaS, productivity, spreadsheet, AI workflow, user testing, or small-business operations studies.
- Short unmoderated tests only when the expected hourly rate clears your floor.

## Remote Customer Support Answers

Use only if you are willing to do phone, chat, or email support.

```text
I can follow scripts, document issues clearly, and handle practical customer questions with a calm, concise tone. I am strongest in written support, web/product troubleshooting, and structured task handling. Before accepting a role, I verify whether pay is based on clock time, talk time, productive minutes, commission, or completed tasks.
```

Reject support roles if unpaid training, equipment requirements, business registration, or idle-time rules make the likely hourly net too low.

## Platform Prep Notes

- DataAnnotation: start with careful writing and reasoning. Complete assessments slowly. Do not use AI assistance unless the instructions explicitly allow it.
- Outlier: choose the strongest truthful domain. Do not select expert categories just because they pay more.
- Mindrift: apply only to projects that match real knowledge or writing ability.
- Appen, TELUS Digital AI Community, OneForma, RWS TrainAI, Welo Data: expect qualification tests and project-specific rules. Track every application and follow-up date.
- User Interviews and Respondent: submit several high-fit screeners daily, but do not depend on same-day acceptance.
- UserTesting: protect passwords, payment details, and private accounts during tests.

## Assessment Guardrails

- Read the task instructions twice before answering.
- Follow the platform's tool policy. If AI use is prohibited or unclear, do the assessment without AI.
- Do not paste confidential employer, client, school, or private materials.
- Do not invent credentials, degrees, work history, language fluency, country eligibility, or professional licenses.
- Prefer concrete judgments: cite the exact instruction, missing fact, unclear wording, or unsupported claim.
- Keep quality higher than speed during screening. Acceptance is more valuable than rushing.
- Stop any application that asks for upfront payment, crypto, fake-check handling, remote desktop access, or off-platform identity documents.

## Logging

After submitting an application, log it:

```bash
python3 action_logger.py mark-application --row ROW_NUMBER --status submitted --note "ACCOUNT_OR_APPLICATION_NOTE" --add-tracker-row
```

The goal is not complete until `progress_dashboard.md` shows verified net income of at least $100 for a real day.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate reusable remote application answers.")
    parser.add_argument("--input", default="profile_assets_input.csv")
    parser.add_argument("--output", default="application_answer_pack.md")
    args = parser.parse_args()

    profile = load_profile(Path(args.input))
    Path(args.output).write_text(generate(profile), encoding="utf-8")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
