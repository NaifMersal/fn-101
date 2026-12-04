from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Crew:
    name: str
    district: str


class WorkOrder:
    def __init__(self, order_id: str, opened: date, crew: Crew) -> None:
        self.order_id = order_id
        self.opened = opened
        self.crew = crew
        self._closed_on: date | None = None

    @property
    def closed_on(self) -> date | None:
        return self._closed_on

    def close(self, on: date) -> None:
        if self._closed_on is not None:
            raise ValueError("the order is already closed")
        if on < self.opened:
            raise ValueError("the closing date precedes the opening date")
        self._closed_on = on
