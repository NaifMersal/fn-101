class WorkOrder:
    def __init__(self, order_id: str) -> None:
        self.order_id = order_id
        self.updates: list[str] = []

    def add_update(self, text: str) -> None:
        self.updates.append(text)


if __name__ == "__main__":
    first = WorkOrder("WO-1")
    second = WorkOrder("WO-2")
    first.add_update("Crew assigned")
    print(first.order_id, first.updates)
    print(second.order_id, second.updates)
