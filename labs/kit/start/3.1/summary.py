import csv
import json
from pathlib import Path

from rules import parse_litres


def load_readings(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def summarise(rows):
    # Count accepted and rejected rows, and total accepted litres.
    return {}


def main():
    rows = load_readings(Path("data/readings.csv"))
    report = Path("out/summary.json")
    report.parent.mkdir(exist_ok=True)
    with report.open("w", encoding="utf-8") as output:
        json.dump(summarise(rows), output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    main()
