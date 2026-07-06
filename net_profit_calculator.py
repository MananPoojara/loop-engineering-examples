#!/usr/bin/env python3
"""Estimate net profit and hourly rate for a $100/day opportunity."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


DEFAULT_MILEAGE_RATE = 0.725


def money(value: float) -> str:
    return f"${value:,.2f}"


def calculate(row: dict[str, str]) -> dict[str, float | str]:
    gross = float(row.get("gross_revenue", 0) or 0)
    item_cost = float(row.get("item_cost", 0) or 0)
    platform_fee_pct = float(row.get("platform_fee_pct", 0) or 0)
    fixed_fee = float(row.get("fixed_fee", 0) or 0)
    shipping_cost = float(row.get("shipping_cost", 0) or 0)
    supplies_cost = float(row.get("supplies_cost", 0) or 0)
    mileage = float(row.get("miles", 0) or 0)
    mileage_rate = float(row.get("mileage_rate", DEFAULT_MILEAGE_RATE) or DEFAULT_MILEAGE_RATE)
    other_costs = float(row.get("other_costs", 0) or 0)
    hours = float(row.get("hours", 0) or 0)
    tax_reserve_pct = float(row.get("tax_reserve_pct", 0) or 0)

    platform_fee = gross * platform_fee_pct / 100
    mileage_cost = mileage * mileage_rate
    pre_tax_net = gross - item_cost - platform_fee - fixed_fee - shipping_cost - supplies_cost - mileage_cost - other_costs
    tax_reserve = max(pre_tax_net, 0) * tax_reserve_pct / 100
    net_after_reserve = pre_tax_net - tax_reserve
    hourly_after_reserve = net_after_reserve / hours if hours > 0 else 0

    decision = "accept"
    if net_after_reserve < 100:
        decision = "reject_or_stack"
    if hours > 0 and hourly_after_reserve < 18:
        decision = "reject_low_hourly"
    if gross <= 0:
        decision = "missing_gross"

    result: dict[str, float | str] = dict(row)
    result.update(
        {
            "platform_fee": round(platform_fee, 2),
            "mileage_cost": round(mileage_cost, 2),
            "pre_tax_net": round(pre_tax_net, 2),
            "tax_reserve": round(tax_reserve, 2),
            "net_after_reserve": round(net_after_reserve, 2),
            "hourly_after_reserve": round(hourly_after_reserve, 2),
            "decision": decision,
        }
    )
    return result


def run_csv(input_path: Path, output_path: Path) -> None:
    with input_path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    results = [calculate(row) for row in rows]
    if not results:
        raise SystemExit("No rows found")

    fieldnames = list(results[0].keys())
    with output_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    print(f"wrote {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate net profit after platform fees, costs, mileage, and tax reserve.")
    parser.add_argument("--input", default="sample_profit_scenarios.csv")
    parser.add_argument("--output", default="profit_results.csv")
    args = parser.parse_args()
    run_csv(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
