#!/usr/bin/env python3
"""Score $100/day income sources against a simple local user profile."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


NUMERIC_DEFAULTS = {
    "professional_expertise": 0,
    "can_teach": 0,
    "can_do_local_service": 0,
    "has_vehicle": 0,
    "remote_only": 1,
    "urgent_cash": 5,
    "phone_support_ok": 0,
    "bilingual_or_language_skill": 0,
    "owns_rentable_asset": 0,
    "medical_plasma_ok": 0,
    "physical_labor_ok": 0,
    "startup_budget_usd": 0,
    "hours_available_per_day": 4,
}


def load_profile(path: Path) -> dict[str, float]:
    profile = {key: float(value) for key, value in NUMERIC_DEFAULTS.items()}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            key = row.get("key", "").strip()
            value = row.get("value", "").strip()
            if not key or value == "":
                continue
            try:
                profile[key] = float(value)
            except ValueError:
                raise SystemExit(f"Invalid numeric value for {key}: {value}") from None
    return profile


def score_row(row: dict[str, str], profile: dict[str, float]) -> tuple[float, list[str]]:
    source_type = row["source_type"].lower()
    source = row["source"].lower()
    constraints = row["main_constraints"].lower()
    risk = row["scam_or_loss_risk"].lower()

    score = 0.0
    reasons: list[str] = []

    priority = float(row.get("priority") or 8)
    score += max(0, 9 - priority) * 2

    hours = profile["hours_available_per_day"]
    urgent = profile["urgent_cash"]
    remote_only = profile["remote_only"] >= 1
    budget = profile["startup_budget_usd"]

    if source_type == "ai training":
        score += profile["professional_expertise"] * 4
        score += profile["bilingual_or_language_skill"] * 1.5
        score += 4 if remote_only else 2
        score -= urgent * 0.8
        reasons.append("high upside if accepted; slower approval risk")

    if source_type in {"freelance service"}:
        score += profile["professional_expertise"] * 2
        score += profile["can_teach"]
        score += 3 if remote_only else 2
        score += urgent * 0.4
        reasons.append("can be sold as fixed $99 package")

    if source_type == "local service":
        score += profile["can_do_local_service"] * 4
        score += profile["physical_labor_ok"] * 2
        score += urgent * 1.5
        if remote_only:
            score -= 12
            reasons.append("penalized because profile is remote-only")
        else:
            reasons.append("fastest path to one $99-$149 booking")
        if "thumbtack" in source and budget < 50:
            score -= 8
            reasons.append("lead-cost risk with low startup budget")

    if source_type == "shift work":
        score += profile["physical_labor_ok"] * 2
        score += urgent
        if remote_only:
            score -= 10
            reasons.append("penalized because profile is remote-only")
        else:
            reasons.append("bridge cash if local shifts are available")

    if source_type == "moving/delivery":
        score += profile["has_vehicle"] * 4
        score += profile["physical_labor_ok"] * 1.5
        score += urgent
        if remote_only:
            score -= 12
            reasons.append("penalized because profile is remote-only")
        else:
            reasons.append("requires net-pay tracking after expenses")

    if source_type == "tutoring":
        score += profile["can_teach"] * 5
        score += profile["professional_expertise"] * 1.5
        score += profile["bilingual_or_language_skill"] * 1.5
        score -= urgent * 0.3
        reasons.append("repeatable if student acquisition works")

    if source_type in {"paid research", "paid testing"}:
        score += 5
        score += profile["professional_expertise"] * 0.8
        score += urgent * 0.2
        reasons.append("good supplement; acceptance not predictable")

    if source_type == "care work":
        score += profile["can_do_local_service"] * 2
        score += urgent * 0.4
        if remote_only:
            score -= 10
            reasons.append("penalized because profile is remote-only")

    if source_type == "pet care":
        score += profile["can_do_local_service"] * 1.5
        if remote_only:
            score -= 10
            reasons.append("penalized because profile is remote-only")

    if source_type == "medical-adjacent":
        score += profile["medical_plasma_ok"] * 2
        score += urgent
        score -= 6
        reasons.append("limited bridge only; not daily income")

    if source_type == "asset rental":
        score += profile["owns_rentable_asset"] * 4
        score -= urgent * 0.4
        reasons.append("asset-dependent and slower to stabilize")

    if source_type == "remote customer support":
        score += profile["phone_support_ok"] * 4
        score += 4 if remote_only else 1
        score += urgent * 0.2
        if profile["phone_support_ok"] < 2:
            score -= 8
            reasons.append("penalized because phone/chat support is not a fit")
        reasons.append("possible bridge; verify productive-minute pay")

    if source_type == "transcription/captioning":
        score += profile["bilingual_or_language_skill"] * 2
        score += profile["professional_expertise"]
        score += 3 if remote_only else 1
        score -= 7
        reasons.append("usually too low for $100/day unless specialized")

    if source_type == "microtask":
        score += 3 if remote_only else 1
        score += profile["bilingual_or_language_skill"]
        score += profile["professional_expertise"] * 0.5
        score -= 8
        reasons.append("filler only; task volume and hourly rate are inconsistent")

    if source_type == "field task":
        score += profile["has_vehicle"] * 1.5
        score += profile["can_do_local_service"]
        score += urgent * 0.5
        if remote_only:
            score -= 10
            reasons.append("penalized because profile is remote-only")
        score -= 4
        reasons.append("stack only when tasks are nearby; travel can erase pay")

    if source_type == "reselling":
        score += profile["can_do_local_service"] * 1.5
        score += profile["has_vehicle"] * 1.5
        score += urgent * 0.8
        score += min(profile["startup_budget_usd"] / 50, 4)
        if remote_only:
            score -= 6
            reasons.append("penalized because profile is remote-only")
        reasons.append("calculate net profit before buying or listing")

    if hours < 4:
        score -= 4
        reasons.append("limited hours make $100/day harder")
    elif hours >= 6:
        score += 3

    if "high" in risk:
        score -= 4
    elif "medium-high" in risk:
        score -= 3
    elif "medium" in risk:
        score -= 1

    if "registration fee" in constraints and budget < 25:
        score -= 3
        reasons.append("may require registration fee")

    return score, reasons


def main() -> None:
    parser = argparse.ArgumentParser(description="Rank income sources for a $100/day attempt.")
    parser.add_argument("--profile", default="user_profile_template.csv")
    parser.add_argument("--sources", default="source_database.csv")
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()

    profile = load_profile(Path(args.profile))

    with Path(args.sources).open(newline="") as handle:
        rows = list(csv.DictReader(handle))

    scored = []
    for row in rows:
        score, reasons = score_row(row, profile)
        scored.append((score, row, reasons))

    scored.sort(key=lambda item: item[0], reverse=True)

    print("Top routes for this profile")
    print("=" * 28)
    for index, (score, row, reasons) in enumerate(scored[: args.top], start=1):
        print(f"{index}. {row['source']} ({row['source_type']}) - score {score:.1f}")
        print(f"   $100/day path: {row['realistic_100_day_path']}")
        print(f"   action: {row['action']}")
        print(f"   url: {row['signup_or_info_url']}")
        print(f"   notes: {'; '.join(dict.fromkeys(reasons))}")


if __name__ == "__main__":
    main()
