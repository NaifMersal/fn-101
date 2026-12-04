"""Compare fields, methods, validation, inheritance and polymorphism."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
    meter: str
    litres: int

    def label(self) -> str:
        return f"{self.meter} used {self.litres} L"


class Report:
    def __init__(self, district: str):
        self.district = district

    @property
    def district(self) -> str:
        return self._district

    @district.setter
    def district(self, value: str) -> None:
        if not value.strip():
            raise ValueError("a district is required")
        self._district = value.strip()

    @district.deleter
    def district(self) -> None:
        self._district = "Unassigned"

    def label(self) -> str:
        return f"Report for {self.district}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.district!r})"

    def __eq__(self, other):
        if type(other) is not type(self):
            return NotImplemented
        return self.district == other.district


class MeterReport(Report):
    def label(self) -> str:
        return f"{super().label()} meter records"


class TicketReport(Report):
    def label(self) -> str:
        return f"{super().label()} ticket records"


class Audited:
    def label(self) -> str:
        return f"{super().label()} (audited)"


class AuditedMeterReport(Audited, MeterReport):
    pass


if __name__ == "__main__":
    print(Reading("M-01", 7))
    report = MeterReport(" Al-Malaz ")
    print(repr(report), report == MeterReport("Al-Malaz"))
    for item in (report, TicketReport("Al-Malaz"), AuditedMeterReport("Al-Malaz"), Reading("M-01", 7)):
        print(item.label())
    del report.district
    print(report.label())
