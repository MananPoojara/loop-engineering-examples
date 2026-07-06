# Reselling and Flipping Packet

Use this only if you can source underpriced or free items and calculate profit before buying. Gross sales are not profit.

## Fastest Resale Sources

- Items you already own and can sell today.
- Free/cheap local pickup items.
- Small electronics with visible sold comps.
- Tools, bikes, furniture, monitors, phones, game consoles, and appliances only if you can test them.
- Clothing only if brand, condition, and sell-through are strong.

## Platforms

- Facebook Marketplace: best for local pickup and fast cash.
- Craigslist: useful for local cash sales, higher scam screening needed.
- eBay: good for searchable items with sold comps, but fees/shipping matter.
- Mercari: simple listing flow, fees and shipping matter.
- Poshmark: useful for clothing, but commission can be high.

## Rules

- Check sold comps before buying.
- Target at least $40 net profit per item.
- For local flips, prefer items you can sell within 48 hours.
- Do not buy large items unless you can transport and store them.
- Do not ship fragile or high-return-risk items until you understand platform rules.
- Meet locally in safe public places and avoid fake payment screenshots.

## $100/day Math

Possible structures:

- Sell one item you already own for $125+ net.
- Flip two items with $50 net profit each.
- Combine one $50 flip with one $49 fixed-service job.
- Use resale only as a bridge while applying to higher-repeatability sources.

## Net-Profit Calculator

Run:

```bash
python3 net_profit_calculator.py --input sample_profit_scenarios.csv --output profit_results.csv
```

Decision:

- `accept`: meets target math.
- `reject_or_stack`: profitable but does not reach $100 net alone.
- `reject_low_hourly`: hourly rate is too weak after costs.

