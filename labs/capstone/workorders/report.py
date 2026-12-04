"""Load, validate and report on the supplied work orders."""

from datetime import date
from pathlib import Path


def write_report(orders: Path, crews: Path, as_of: date, out: Path) -> None:
    """Write the three specified report files using the given inputs and reporting date."""
    raise NotImplementedError("Implement the work-order report here")
