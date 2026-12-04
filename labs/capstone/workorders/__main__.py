"""Supplied command-line entry point for the work-order report."""

import argparse
from datetime import date
from pathlib import Path
import sys

from .report import write_report


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the Manahil work-order report.")
    parser.add_argument("command", choices=("report",))
    parser.add_argument("--orders", required=True, type=Path)
    parser.add_argument("--crews", required=True, type=Path)
    parser.add_argument("--as-of", required=True, type=date.fromisoformat)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()

    for source in (args.orders, args.crews):
        if not source.is_file():
            print(f"Input file is missing: {source}", file=sys.stderr)
            return 2

    write_report(args.orders, args.crews, args.as_of, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
