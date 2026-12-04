"""The evidence each lab asks for, checked by running your code.

Every check runs your files in a separate Python process, so a crash in your code is a
message here and not a crash of the check. The expected values are computed from the data
generator, never typed in.
"""

from __future__ import annotations

import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import labtool

KIT = Path(__file__).resolve().parent


class Report:
    def __init__(self) -> None:
        self.lines: list[tuple[bool, str]] = []

    def need(self, ok: object, good: str, bad: str = "") -> bool:
        self.lines.append((bool(ok), good if ok else (bad or "missing: " + good)))
        return bool(ok)

    @property
    def failed(self) -> int:
        return sum(1 for ok, _ in self.lines if not ok)


def py(folder: Path, *args: str, timeout: int = 300, stdin: str | None = None) -> tuple[int, str]:
    """Run Python in the lab folder; return the exit code and everything it printed."""
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    try:
        done = subprocess.run([sys.executable, *args], cwd=folder, env=env, input=stdin, capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, f"stopped after {timeout} seconds"
    return done.returncode, (done.stdout + done.stderr).strip()


def probe(folder: Path, code: str, timeout: int = 300) -> tuple[object, str]:
    """Run a short script in the lab folder; it prints one JSON value on its last line."""
    status, output = py(folder, "-c", "import json, sys\nsys.path.insert(0, '')\n" + code, timeout=timeout)
    if status != 0:
        return None, output.splitlines()[-1] if output else f"exit code {status}"
    try:
        return json.loads(output.splitlines()[-1]), ""
    except (ValueError, IndexError):
        return None, "your code printed something the check could not read"


def last(output: str) -> str:
    return output.splitlines()[-1] if output else ""


def text_of(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def unchanged(r: Report, folder: Path, lab: str, name: str) -> bool:
    """A supplied file (tests, usually) must be the one the kit wrote."""
    kit = (KIT / "start" / lab / name).read_bytes().replace(b"\r\n", b"\n")
    mine = (folder / name).read_bytes().replace(b"\r\n", b"\n") if (folder / name).is_file() else b""
    return r.need(kit == mine, f"{name} is the supplied file",
                  f"{name} was changed or is missing: restore it (it is in the kit) and change your code instead")


def tests(r: Report, folder: Path, what: str, label: str = "") -> bool:
    status, output = py(folder, "-m", "pytest", "-q", "-p", "no:cacheprovider", *what.split())
    return r.need(status == 0, f"{label or what}: the tests pass ({last(output)})",
                  f"{label or what}: the tests do not pass: {last(output)}")


def typed(r: Report, folder: Path, what: str) -> bool:
    status, output = py(folder, "-m", "mypy", "--strict", "--no-incremental", *what.split())
    return r.need(status == 0, f"{what}: the type checker is satisfied in strict mode",
                  f"{what}: the type checker reports: {last(output)} (run: uv run mypy --strict {what})")


def words(text: str) -> int:
    return len(re.findall(r"\w+", text))


def section_filled(text: str, heading: str, least: int = 4) -> bool:
    """Is there something written under a Markdown heading that starts with these words?"""
    match = re.search(rf"^#+\s*{re.escape(heading)}.*?\n(.*?)(?=^#+\s|\Z)", text, re.I | re.M | re.S)
    body = re.sub(r"<!--.*?-->", "", match.group(1), flags=re.S) if match else ""
    return words(body) >= least


def run_case(folder: Path, r: Report, script: str, want: str, stdin: str | None = None) -> None:
    status, output = py(folder, script, stdin=stdin, timeout=8)
    label = f"input {stdin.splitlines()}" if stdin is not None else script
    if r.need(status == 0, f"{label} runs", f"{label} stopped: {last(output)}"):
        matches = output == want or output.endswith(("\n" + want, " " + want))
        r.need(matches, f"{label} produces {want!r}",
               f"{label}: expected output ending with {want!r}, got {output!r}")


def check_1_1(folder: Path, r: Report) -> None:
    run_case(folder, r, "first_reading.py", "Water used: 7 L")


def check_1_2(folder: Path, r: Report) -> None:
    run_case(folder, r, "bill.py", "M-0042\n7\n3.5")


def check_1_3(folder: Path, r: Report) -> None:
    run_case(folder, r, "reading.py", "Water used: 7 L", "120\n127\n")
    run_case(folder, r, "reading.py", "Water used: 0 L", "95\n95\n")


def check_1_4(folder: Path, r: Report) -> None:
    for stdin, expected in (("8\n2\n", (10, 6, 16, 4)), ("1.5\n3\n", (4.5, -1.5, 4.5, 0.5))):
        status, output = py(folder, "calculator.py", stdin=stdin, timeout=8)
        results = re.findall(r"(Sum|Difference|Product|Quotient):\s*([-+0-9.eE]+)", output)
        labels, values = zip(*results) if results else ((), ())
        try:
            numeric = [float(value) for value in values]
        except ValueError:
            numeric = []
        r.need(status == 0 and labels == ("Sum", "Difference", "Product", "Quotient")
               and len(numeric) == 4 and all(math.isclose(a, b) for a, b in zip(numeric, expected)),
               f"{stdin.splitlines()} gives the four correct results",
               f"{stdin.splitlines()}: expected labelled results {expected}, got {output!r}")


def check_2_1(folder: Path, r: Report) -> None:
    for value, category in ((-1, "invalid"), (0, "normal"), (19, "normal"), (20, "high"), (42, "high")):
        run_case(folder, r, "classify.py", category, f"{value}\n")


def alternate_rows(folder: Path, r: Report, script: str, rows: str, want: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        case = Path(tmp)
        if not (folder / script).is_file():
            r.need(False, f"{script} exists")
            return
        shutil.copyfile(folder / script, case / script)
        (case / "readings.py").write_text(rows, encoding="utf-8")
        status, output = py(case, script, timeout=8)
        r.need(status == 0 and output == want, f"{script} also works with changed records",
               f"{script} with changed records: expected {want!r}, got {output!r}")


def check_2_2(folder: Path, r: Report) -> None:
    run_case(folder, r, "total.py", "3\n27")
    alternate_rows(folder, r, "total.py", "readings = []\n", "0\n0")


def check_2_3(folder: Path, r: Report) -> None:
    run_case(folder, r, "counts.py", "M-01 2\nM-03 1\nMissing: M-02")
    alternate_rows(folder, r, "counts.py", "known = {'A', 'B', 'C'}\nreadings = [('B', 2), ('X', 1)]\n",
                   "B 1\nMissing: A, C")


def check_2_4(folder: Path, r: Report) -> None:
    run_case(folder, r, "processor.py", "Al-Malaz 2 27\nAl-Murabba 1 0")
    alternate_rows(folder, r, "processor.py",
                   "readings = [{'district': 'A', 'litres': -1}, {'district': 'B', 'litres': 0}]\n", "B 1 0")


CHECKS = {"1.1": check_1_1, "1.2": check_1_2, "1.3": check_1_3, "1.4": check_1_4,
          "2.1": check_2_1, "2.2": check_2_2, "2.3": check_2_3, "2.4": check_2_4}


def run(lab: str, folder: Path) -> int:
    if lab not in CHECKS:
        print(f"lab {lab} has no check")
        return 2
    report = Report()
    CHECKS[lab](folder, report)
    for ok, line in report.lines:
        print(("  ok   " if ok else "  TODO ") + line)
    if report.failed:
        print(f"lab {lab}: {report.failed} to do")
        return 1
    print(f"PASS lab {lab}")
    return 0


import checks3  # noqa: E402,F401  (registers the checks of Day 3)
import checks4  # noqa: E402,F401  (registers the checks of Day 4)
