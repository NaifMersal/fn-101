from datetime import date


class WorkOrder:
    def __init__(self, order_id: str, opened: date) -> None:
        self.order_id = order_id
        self.opened = opened
        self.closed: date | None = None

    def close(self, on: date) -> None:
        self.closed = on

    def is_open(self) -> bool:
        return self.closed is None
