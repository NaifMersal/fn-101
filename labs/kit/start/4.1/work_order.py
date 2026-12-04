from datetime import date


class WorkOrder:
    def __init__(self, order_id: str, opened: date) -> None:
        raise NotImplementedError

    def close(self, on: date) -> None:
        raise NotImplementedError

    def is_open(self) -> bool:
        raise NotImplementedError
