# Submission Workbench - 2026-07-07

Use this while submitting the first 12 targets. Replace bracketed fields with true personal information. Do not invent credentials, work history, location, device ownership, income, or professional authority.

## Universal Short Bio

```text
I evaluate written and structured outputs for accuracy, clarity, instruction following, and usefulness. I am strongest in web research, QA testing, spreadsheet cleanup, AI content review, and small Python/JavaScript checks with Codex assistance when allowed. I work from a laptop with reliable internet, Chrome, Google Sheets, Google Docs, screenshots, Codex, and Claude, and I can commit focused remote work blocks.
```

## Universal Skills

```text
Web research, AI response evaluation, QA testing, spreadsheet cleanup, content fact-checking, instruction-following review, bug report writing, structured feedback, Google Sheets, Google Docs, Chrome, screenshots, small Python/JavaScript checks.
```

## Tool Policy Answer

```text
I follow each platform's tool policy. If external AI tools are not allowed during assessments or production tasks, I do the work without them. If tools are allowed, I still review the final answer myself for accuracy, instruction following, and clarity.
```

## First 12 Submissions

### 1. DataAnnotation

- URL: https://www.dataannotation.tech/
- Application queue row: 1
- Best positioning: careful writing, reasoning, comparison, factual review.

Short answer:

```text
I am interested in AI training because it rewards careful reading, accurate judgment, and clear explanations. I can compare responses against instructions, identify unsupported claims, and explain why one answer is more useful than another. I am most comfortable with web research, QA-style review, spreadsheet/data cleanup, and AI content evaluation.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 1 --status submitted --note "DataAnnotation submitted" --add-tracker-row
```

### 2. Outlier

- URL: https://app.outlier.ai/expert/jobs
- Application queue row: 2
- Best positioning: writing/generalist first; coding only if you can pass without misrepresenting skill.

Domain statement:

```text
My strongest fit is general AI response evaluation: checking whether answers follow instructions, are factually supported, and are clear to a user. I can also review web research, QA/testing scenarios, spreadsheets, and simple coding explanations when the task instructions allow those domains.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 2 --status submitted --note "Outlier submitted" --add-tracker-row
```

### 3. Mindrift

- URL: https://mindrift.ai/apply
- Application queue row: 13
- Best positioning: writing, research, QA, practical AI evaluation.

Short answer:

```text
I can help create and evaluate AI training data by checking whether responses are useful, grounded, complete, and aligned with the prompt. I work carefully from rubrics and can explain ratings with concrete observations instead of vague preferences.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 13 --status submitted --note "Mindrift submitted" --add-tracker-row
```

### 4. Handshake AI Generalist

- URL: https://joinhandshake.com/ai/opportunities/generalist-bachelor-s2
- Application queue row: 16
- Apply only if degree/work authorization criteria are true.

Generalist statement:

```text
I am applying for generalist AI training work because I can evaluate model outputs for clarity, logic, instruction following, and practical usefulness. I am comfortable writing structured feedback and working asynchronously from detailed guidelines.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 16 --status submitted --note "Handshake AI Generalist submitted" --add-tracker-row
```

### 5. Meridial AI Generalist

- URL: https://job-boards.eu.greenhouse.io/agency/jobs/4819324101
- Application queue row: 11 for the broader Meridial current roles source.

Generalist statement:

```text
I am a strong fit for generalist AI trainer work because I can follow detailed task guidelines, compare outputs, identify inconsistencies, and explain what makes an answer more accurate or useful. My practical strengths are web research, QA testing, spreadsheet cleanup, and AI content review.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 11 --status submitted --note "Meridial AI Generalist submitted" --add-tracker-row
```

### 6. Meridial English Language Specialist

- URL: https://job-boards.eu.greenhouse.io/agency/jobs/4738026101
- Application queue row: 11 for the broader Meridial current roles source.
- Apply only if US-only eligibility is true.

English evaluation statement:

```text
I can evaluate English-language model outputs for clarity, grammar, factual support, tone, and whether they answer the user request. I can write concise feedback that explains the specific issue and how to improve the response.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 11 --status submitted --note "Meridial English Language Specialist submitted" --add-tracker-row
```

### 7. Respondent Profile Plus Five Screeners

- URL: https://www.respondent.io/become-a-participant
- Application queue row: 29

Profile positioning:

```text
I use online productivity, AI, spreadsheet, research, and website tools regularly. I can give practical feedback about signup flows, dashboards, AI-assisted workflows, research tools, spreadsheets, browser-based software, and user experience issues that I genuinely encounter.
```

Screener rule:

```text
Answer literally. Prioritize studies about software, AI tools, SaaS, productivity, websites, small business workflows, online research, and testing. Skip any study where the job title, purchase authority, device ownership, medical status, or professional background is not true.
```

Log after profile plus five screeners:

```bash
python3 action_logger.py mark-application --row 29 --status submitted --note "Respondent profile plus 5 screeners submitted" --add-tracker-row
```

### 8. User Interviews Cloud Backup Study

- URL: https://www.userinterviews.com/projects/chWSAQRwuQ/apply
- Apply only if you genuinely manage or influence cloud backup/data protection.

If true, short screener framing:

```text
I can discuss how cloud backup or data protection decisions are handled from the perspective of [your real role/context]. I can describe the tools, policies, pain points, and evaluation criteria I personally know without sharing confidential information.
```

Log after submitting:

```bash
python3 action_logger.py log-action --channel "Paid research" --platform "User Interviews" --action "Submitted screener: cloud backup policies" --status submitted --next-follow-up 2026-07-08
```

### 9. User Interviews Enterprise Tech Study

- URL: https://www.userinterviews.com/projects/MVA35YUrZw/apply
- Apply only if you influence business tech decisions or can truthfully discuss enterprise tech.

If true, short screener framing:

```text
I can discuss technology tools and business workflows I use or evaluate, including the problems they solve, how they are selected, and what makes them useful or frustrating in practice.
```

Log after submitting:

```bash
python3 action_logger.py log-action --channel "Paid research" --platform "User Interviews" --action "Submitted screener: enterprise tech research" --status submitted --next-follow-up 2026-07-08
```

### 10. User Interviews Website Testing / Business Feedback

- URL: https://www.userinterviews.com/projects/4k778TR7AQ/apply
- Apply if business-owner or financial-lead fit is true. If not, skip and pick another study from `apply_now_batch_2026-07-07.md`.

If true, short screener framing:

```text
I can evaluate website concepts from a practical user perspective: clarity, trust, navigation, conversion friction, and whether the page answers the questions a buyer would have before taking action.
```

Log after submitting:

```bash
python3 action_logger.py log-action --channel "Paid research" --platform "User Interviews" --action "Submitted screener: website testing business feedback" --status submitted --next-follow-up 2026-07-08
```

### 11. GLG Expert Profile

- URL: https://glg.com/for-experts
- Application queue row: 19
- Apply only with real expertise. Good profile domains can include tools used, workflows, buying decisions, operations, research, QA, AI workflow, software adoption, or industry experience.

Profile summary:

```text
I can provide practical, non-confidential perspective on [DOMAIN 1], [DOMAIN 2], and [DOMAIN 3]. My experience is strongest around the tools, workflows, selection criteria, pain points, and implementation realities I have personally used or evaluated. I do not share confidential employer, client, financial, or non-public information.
```

Rate guidance:

```text
Set a rate you can defend. If unsure, start at $100-$150/hr for narrow practical expertise, higher only if you have scarce professional credentials or senior industry experience.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 19 --status submitted --note "GLG expert profile created" --add-tracker-row
```

### 12. Guidepoint Advisor Profile

- URL: https://new.guidepointglobaladvisors.com/apply/becomeanadvisor
- Application queue row: 24
- Apply only with real professional/domain expertise.

Profile summary:

```text
I can speak about [DOMAIN 1], [DOMAIN 2], and [DOMAIN 3] from practical experience. I can discuss workflows, tools, market/product observations, implementation challenges, and user needs at a high level without revealing confidential or non-public information.
```

Log after submitting:

```bash
python3 action_logger.py mark-application --row 24 --status submitted --note "Guidepoint advisor profile created" --add-tracker-row
```

## If A Study Does Not Fit

Replace it with one of these:

1. User Interviews AI/developer tools: https://www.userinterviews.com/projects/JuTMyyneuQ/apply
2. User Interviews software dashboard: https://www.userinterviews.com/projects/d6Z85dHPLw/apply
3. User Interviews professional content creators: https://www.userinterviews.com/projects/NK2fAo9ZPA/apply
4. FocusGroup.com: https://www.focusgroup.com/
5. User Research International: https://www.uriux.com/participate/

## After The First 12

Run:

```bash
python3 run_daily_system.py
```

Then check:

```text
progress_dashboard.md
follow_up_queue.md
conversion_dashboard.md
```

The goal is not complete until `evidence_log.csv` contains verified proof totaling at least $100 net for a real day.
