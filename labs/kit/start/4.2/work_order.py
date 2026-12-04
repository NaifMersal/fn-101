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
        raise NotImplementedError

    def close(self, on: date) -> None:
        self._closed_on = on
