"""Summarise elapsed times in seconds. No project execution or network access."""
import argparse
import json
import math
from statistics import mean, median


def seconds(value):
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("expected finite seconds above zero")
    return number


def summary(samples):
    return dict(n=len(samples), min_s=min(samples), median_s=median(samples),
                mean_s=mean(samples), max_s=max(samples))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for side in ("before", "after"):
        parser.add_argument("--" + side, nargs="+", required=True, type=seconds,
                            metavar="SECONDS", help="comparable successful runs")
    parser.add_argument("--runs-30d", type=int, help="frequency of this workload over 30 days")
    args = parser.parse_args()
    before, after = summary(args.before), summary(args.after)
    b, a = before["median_s"], after["median_s"]
    notes = []
    if min(before["n"], after["n"]) < 3:
        notes.append("Few samples. Repeat before drawing conclusions.")
    if max(before["min_s"], after["min_s"]) <= min(before["max_s"], after["max_s"]):
        notes.append("Ranges overlap. Check variance and repeat under controlled conditions.")
    result = dict(before=before, after=after, median_speedup=b/a,
                  median_reduction_pct=100*(b-a)/b, notes=notes)
    if args.runs_30d is not None:
        if args.runs_30d < 0:
            parser.error("--runs-30d must be non-negative")
        result["projection"] = {
            "runs_30d": args.runs_30d,
            "elapsed_hours_saved_30d": (before["mean_s"] - after["mean_s"]) * args.runs_30d / 3600,
            "basis": "Difference of sample means at constant volume. Excludes billing effects."
        }
        if (b-a) * (before["mean_s"] - after["mean_s"]) < 0:
            notes.append("Mean and median move in opposite directions. Investigate outliers.")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
