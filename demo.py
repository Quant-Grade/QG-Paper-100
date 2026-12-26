"""Quant-Grade / Paper 100 | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(now, received, skipped, missing):
    if now < 0 or received < 27:
        raise ValueError("invalid clocks")
    accounts = {(p, s): {"cash": 10000, "updates": 0, "fill": False}
                for p in range(10) for s in range(10)}
    for (policy, symbol), state in accounts.items():
        if symbol in missing or now < 20:
            continue
        state["fill"] = policy not in skipped and now >= 21
        if now >= received:
            state["updates"] += 1
            if state["fill"]:
                change = (policy + symbol) % 5 - 2
                state["cash"] += change - 1
    fills = sum(s["fill"] for s in accounts.values())
    updates = sum(s["updates"] for s in accounts.values())
    net = sum(s["cash"] - 10000 for s in accounts.values())
    rows = [
        ("Clock", f"Minute {now}", now >= 20),
        ("Simulated fills", f"{fills} / 100", now >= 21),
        ("Outcome received", f"Minute {received}", now >= received),
        ("Eligible updates", str(updates), updates > 0),
        ("Booked net", f"{net} cents", now >= received),
    ]
    return f"{fills} fills / {updates} updates", rows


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
