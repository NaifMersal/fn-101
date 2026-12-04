from datetime import date, timedelta


class WorkOrder:
    def __init__(self, order_id: str, opened: date) -> None:
        self.order_id = order_id
        self.opened = opened

    def due_on(self) -> date:
        day = self.opened
        working_days = 0
        while working_days < 2:
            day += timedelta(days=1)
            if day.weekday() not in (4, 5):  # Friday and Saturday
                working_days += 1
        return day


class EmergencyWorkOrder(WorkOrder):
    def __init__(self, order_id: str, opened: date, contact: str) -> None:
        super().__init__(order_id, opened)
        self.contact = contact

    def due_on(self) -> date:
        return self.opened + timedelta(days=1)


def deadlines(orders: list[WorkOrder]) -> list[tuple[str, date]]:
    return [(order.order_id, order.due_on()) for order in orders]
