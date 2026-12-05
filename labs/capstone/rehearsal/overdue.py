"""The overdue rule used in the Day 4 rehearsal."""

from dataclasses import dataclass
from datetime import date


@dataclass
class WorkOrder:
    opened: date
    closed: date | None = None

    def is_overdue(self, as_of: date) -> bool:
        return self.closed is None and (as_of - self.opened).days > 14
