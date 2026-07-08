#!/usr/bin/env python3
"""Generate proof and reply assets that help direct outreach convert to paid work."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def offer_rows(path: Path) -> list[dict[str, str]]:
    return [row for row in read_csv(path) if row.get("remote_ok", "").lower() == "yes"]


def write_portfolio(path: Path, rows: list[dict[str, str]]) -> None:
    lines = [
        "# Portfolio Proof Packet",
        "",
        "Use this when a buyer, platform, or research screener asks what you can do. It is not a claim of paid client history; it is a proof-of-work packet showing sample deliverable formats you can produce from a laptop.",
        "",
        "## Positioning",
        "",
        "```text",
        "I offer narrow, fixed-scope remote help: website/signup QA reports, spreadsheet cleanup, AI-content fact-checking, lead research, and small automation triage. I confirm scope before starting and deliver a clear file or report with notes on what changed.",
        "```",
        "",
        "## Proof Assets",
        "",
        "| Offer | Buyer | $149 deliverable | Sample/proof file |",
        "|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['offer']} | {row['audience']} | {row['deliverable']} | `{row['proof_asset']}` |"
        )

    lines.extend(
        [
            "",
            "## Short Proof Blurbs",
            "",
        ]
    )
    for row in rows:
        lines.extend(
            [
                f"### {row['offer']}",
                "",
                "```text",
                f"Sample deliverable: {row['proof_asset']}. The paid version is a fixed {row['price']} rush job delivered in {row['turnaround']}: {row['deliverable']}. I confirm scope first and do not start work that requires passwords, production access, regulated advice, or upfront spending.",
                "```",
                "",
            ]
        )

    lines.extend(
        [
            "## Where To Use This",
            "",
            "- Upwork/Contra/Fiverr profile portfolio section.",
            "- Direct replies when someone asks for examples.",
            "- AI-training applications when asked for writing, review, QA, or data-cleanup samples.",
            "- Paid-research screeners only when the sample is genuinely relevant.",
            "",
            "## Rules",
            "",
            "- Do not call these client case studies unless they become real paid client work.",
            "- Do not invent results, revenue impact, conversion lifts, or testimonials.",
            "- Replace sample rows and example URLs with real work only after permission or after anonymizing sensitive details.",
            "- Keep the pitch narrow: one deliverable, one price, one deadline, one revision.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path}")


def write_reply_playbook(path: Path, rows: list[dict[str, str]]) -> None:
    first_offer = rows[0]["offer"] if rows else "$149 rush job"
    lines = [
        "# Reply To Payment Playbook",
        "",
        "Use this after any prospect replies. The objective is to turn interest into a clear scope, payment path, and deliverable without accepting risky work.",
        "",
        "## Reply Triage",
        "",
        "| Reply type | Your next move |",
        "|---|---|",
        "| Interested / asks how it works | Confirm scope and quote the fixed $149 rush job. |",
        "| Asks for proof | Send one relevant sample from `portfolio_proof_packet.md`. |",
        "| Says price is high | Offer the $49 starter only if the scope is much smaller; do not discount the full rush package below the $100 net target. |",
        "| Wants unpaid test work | Offer the sample packet instead; do not perform custom unpaid work. |",
        "| Wants password, bank, customer, medical, legal, or production access | Decline or ask for safe public/exported data only. |",
        "| Mentions checks, crypto, equipment purchase, gift cards, payment forwarding, or task optimization | Stop and log as rejected scam/risk. |",
        "",
        "## Scope Confirmation Message",
        "",
        "```text",
        "Yes, I can help with that as a fixed $149 rush job if the scope fits. Please send the URL/file/draft/topic, the one outcome you care about most, any limits I should follow, and your preferred delivery format. I will confirm the exact scope before starting.",
        "```",
        "",
        "## Proof Message",
        "",
        "```text",
        "Here is the sample format I use: [paste the relevant sample file path from portfolio_proof_packet.md]. The sample shows the structure of the deliverable; your job would be customized to your URL/file/topic after scope is confirmed.",
        "```",
        "",
        "## Price Objection",
        "",
        "```text",
        "The $149 rush version is priced for a focused 24-hour deliverable with review notes and one revision. If you only need a smaller starter pass, I can quote a narrower $49 version, but it would include fewer findings/rows/edits and no broad cleanup.",
        "```",
        "",
        "## Payment / Milestone Message",
        "",
        "```text",
        "Before I start, let us use a traceable payment path or funded platform milestone. I can begin after scope is confirmed and payment/milestone is set. I do not accept checks, crypto, gift cards, or payment-forwarding arrangements.",
        "```",
        "",
        "## Delivery Message",
        "",
        "```text",
        "Delivered: [file/report link]. I included the main findings, what changed, and any limits or follow-up items. Please review and send any one revision request within the agreed scope.",
        "```",
        "",
        "## Decline Unsafe Work",
        "",
        "```text",
        "I cannot take this on because it requires access or payment handling that is outside my safe scope. I only work from public pages, exported files, non-sensitive drafts, or platform-approved tasks.",
        "```",
        "",
        "## Offer-Specific Close Lines",
        "",
    ]
    for row in rows:
        lines.extend(
            [
                f"### {row['offer']}",
                "",
                "```text",
                f"For {row['price']}, I can deliver {row['deliverable']} within {row['turnaround']} after scope is confirmed.",
                "```",
                "",
            ]
        )

    lines.extend(
        [
            "## Log Every Step",
            "",
            "```bash",
            "python3 action_logger.py mark-outbound --row ROW --status replied --note \"reply: asked for scope/proof\"",
            f"python3 action_logger.py log-action --channel \"Direct offer\" --platform Direct --action \"Confirmed scope\" --offer \"{first_offer}\" --expected-pay 149 --status scoped --next-follow-up 2026-07-08",
            "python3 action_logger.py log-income --channel \"Direct offer\" --platform Direct --offer \"$149 rush job\" --gross 149 --net 109.57 --hours 3 --paid",
            "python3 action_logger.py log-evidence --channel \"Direct offer\" --platform Direct --offer \"$149 rush job\" --evidence-type \"payment receipt\" --evidence-reference \"receipt-or-transaction-id\" --gross 149 --net 109.57 --hours 3",
            "python3 run_daily_system.py",
            "```",
            "",
            "The $100/day goal is not complete until `progress_dashboard.md` shows verified net income of at least $100 for a real day.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate portfolio proof and reply conversion assets.")
    parser.add_argument("--templates", default="direct_offer_templates.csv")
    parser.add_argument("--portfolio", default="portfolio_proof_packet.md")
    parser.add_argument("--reply-playbook", default="reply_to_payment_playbook.md")
    args = parser.parse_args()

    rows = offer_rows(Path(args.templates))
    write_portfolio(Path(args.portfolio), rows)
    write_reply_playbook(Path(args.reply_playbook), rows)


if __name__ == "__main__":
    main()
