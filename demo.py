"""Quant-Grade / Market Agents | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path
from decimal import Decimal


def evaluate(received, required, bars, cost):
    fee = Decimal(cost)
    if not fee.is_finite() or fee < 0:
        raise ValueError("invalid fee")
    timely = received <= 10
    complete = [t for t, _ in bars] == [11, 12, 13]
    rows = [
        ("Evidence cutoff", f"Received at {received} / 10", timely),
        ("Required feeds", "Complete" if required else "Missing", required),
        ("Forward window", f"{len(bars)} observations", complete),
    ]
    if not timely or not required:
        return "Rejected", rows
    if not complete:
        return "Unscored", rows
    gross = Decimal(bars[-1][1]) - Decimal(bars[0][1])
    net = gross - fee
    rows.extend([("Gross change", str(gross), gross >= 0), ("Total fees", str(fee), True)])
    return f"Net {net:.2f}", rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
