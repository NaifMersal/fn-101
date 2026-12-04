"""Checks for the object-oriented programming labs."""

from pathlib import Path
from tempfile import TemporaryDirectory
import shutil

import checks as C
from checks3 import log_complete
from labtool import KIT


def expect(folder: Path, r: C.Report, code: str, wanted: object, label: str) -> None:
    actual, error = C.probe(folder, code, timeout=10)
    r.need(actual == wanted, label, error or f"{label}: expected {wanted!r}, got {actual!r}")


def check_4_1(folder: Path, r: C.Report) -> None:
    expect(folder, r, """
from datetime import date
from work_order import WorkOrder
a = WorkOrder("WO-A", date(2026, 9, 17))
b = WorkOrder("WO-B", date(2026, 9, 19))
print(json.dumps([a.order_id, b.order_id, a.opened.isoformat(), b.opened.isoformat(),
                  a.is_open(), b.is_open()]))
""", ["WO-A", "WO-B", "2026-09-17", "2026-09-19", True, True],
           "two new orders have the fields passed in and start open")
    expect(folder, r, """
from datetime import date
from work_order import WorkOrder
a = WorkOrder("WO-A", date(2026, 9, 17))
b = WorkOrder("WO-B", date(2026, 9, 19))
a.close(date(2026, 9, 20))
print(json.dumps([a.closed.isoformat(), a.is_open(), b.closed, b.is_open()]))
""", ["2026-09-20", False, None, True], "closing one order affects only that order")


def check_4_2(folder: Path, r: C.Report) -> None:
    expect(folder, r, """
from datetime import date
from work_order import Crew, WorkOrder
crew = Crew("Crews East", "Al-Malaz")
opened = date(2026, 9, 15)
a = WorkOrder("WO-A", opened, crew)
b = WorkOrder("WO-B", opened, crew)
print(json.dumps([a.crew is crew, b.crew is crew, a.closed_on, b.closed_on]))
""", [True, True, None, None], "orders refer to the supplied crew and start open")
    expect(folder, r, """
from datetime import date
from work_order import Crew, WorkOrder
opened = date(2026, 9, 15)
order = WorkOrder("WO-A", opened, Crew("East", "Al-Malaz"))
try:
    order.close(date(2026, 9, 14))
except ValueError:
    kept_open = order.closed_on is None
else:
    kept_open = False
order.close(opened)
try:
    order.close(date(2026, 9, 16))
except ValueError:
    kept_first_date = order.closed_on == opened
else:
    kept_first_date = False
try:
    order.closed_on = None
except AttributeError:
    read_only = True
else:
    read_only = False
print(json.dumps([kept_open, kept_first_date, read_only]))
""", [True, True, True], "a valid close stores the date and rejected changes preserve state")


def check_4_3(folder: Path, r: C.Report) -> None:
    expect(folder, r, """
from datetime import date
from deadlines import EmergencyWorkOrder, WorkOrder, deadlines
opened = date(2026, 9, 17)
standard = WorkOrder("WO-S", opened)
emergency = EmergencyWorkOrder("WO-E", opened, "dispatch")
result = deadlines([emergency, standard])
print(json.dumps([isinstance(emergency, WorkOrder), emergency.opened == opened,
                  emergency.contact, [(key, day.isoformat()) for key, day in result], deadlines([])]))
""", [True, True, "dispatch", [["WO-E", "2026-09-18"], ["WO-S", "2026-09-21"]], []],
           "one report calls the correct rule for both types and handles empty input")


def check_4_4(folder: Path, r: C.Report) -> None:
    log_complete(r, folder, ["Defect C"])
    explanation = C.text_of(folder / "explanation.md").split("\n\n", 1)
    prompt = C.text_of(KIT / "start" / "4.4" / "explanation.md").strip()
    r.need(C.words(explanation[-1]) >= 40 and C.text_of(folder / "explanation.md").strip() != prompt,
           "the explanation is in your own words (at least 40 words)")
    expect(folder, r, """
from work_order import WorkOrder
one, two = WorkOrder("ONE"), WorkOrder("TWO")
one.add_update("Ready")
two.add_update("Assigned")
print(json.dumps([one.updates, two.updates]))
""", [["Ready"], ["Assigned"]], "updates belong to their own order")

    test = folder / "test_regression.py"
    if not r.need(test.is_file(), "test_regression.py is there"):
        return
    command = ("-m", "unittest", "test_regression.py")
    status, output = C.py(folder, *command)
    r.need(status == 0 and "Ran 0 tests" not in output, "a regression test passes on the repair", output)
    with TemporaryDirectory() as scratch:
        trial = Path(scratch)
        shutil.copy2(test, trial / test.name)
        shutil.copy2(KIT / "start" / "4.4" / "work_order.py", trial / "work_order.py")
        status, output = C.py(trial, *command)
    r.need(status == 1 and "FAIL:" in output, "the regression test detects the original defect",
           "the test must fail an assertion when run on the original program")


C.CHECKS.update({"4.1": check_4_1, "4.2": check_4_2, "4.3": check_4_3, "4.4": check_4_4})
