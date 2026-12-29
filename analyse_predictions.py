"""Summarise evaluation predictions without external dependencies."""
import argparse
import csv
import json
import math
import statistics

def summarise(rows):
    errors = []
    for row in rows:
        actual, predicted = float(row["actual"]), float(row["predicted"])
        if not all(map(math.isfinite, (actual, predicted))):
            raise ValueError("Non-finite prediction")
        errors.append(actual-predicted)
    if not errors:
        raise ValueError("No evaluation rows")
    return {"count": len(errors), "mae": statistics.mean(map(abs, errors)), "rmse": math.sqrt(statistics.mean(e*e for e in errors)), "mean_residual": statistics.mean(errors), "underprediction_rate": sum(e>0 for e in errors)/len(errors)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    args = parser.parse_args()
    with open(args.csv, newline="", encoding="utf-8") as f:
        print(json.dumps(summarise(csv.DictReader(f)), indent=2))
