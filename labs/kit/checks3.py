"""The checks of Day 3: files, encodings, rejections and debugging."""

from __future__ import annotations

import csv
import io
import json
import re
import shutil
import tempfile
from pathlib import Path

import checks as C
import data
import labtool

def check_3_1(folder: Path, r: C.Report) -> None:
    hints, reason = C.probe(folder, "from rules import parse_litres\n"
                           "from typing import get_type_hints\n"
                           "hints = get_type_hints(parse_litres)\n"
                           "print(json.dumps(hints == {'text': str | None, 'return': int | None}))")
    r.need(hints is True, "parse_litres declares its input and return types",
           f"Add str | None for text and int | None for the return value. {reason}".strip())
    cases, reason = C.probe(folder, "from rules import parse_litres as parse\n"
                           "print(json.dumps([parse(x) for x in [' 9 ', '0', '-2', '', 'broken', None]]))")
    r.need(cases == [9, 0, None, None, None, None], "the rule handles valid, zero and invalid readings",
           f"parse_litres returned {cases!r}: {reason}")
    extra, reason = C.probe(folder, "from summary import summarise\n"
                           "print(json.dumps(summarise([{'litres': '11'}, {'litres': '0'}, {}])))")
    r.need(extra == {"accepted": 2, "rejected": 1, "total_litres": 11},
           "summarise handles new readings and a missing field", f"new readings produced {extra!r}: {reason}")
    status, output = C.py(folder, "summary.py")
    if not r.need(status == 0, "summary.py runs", f"summary.py stopped: {C.last(output)}"):
        return
    raw = C.text_of(folder / "out" / "summary.json")
    try:
        report = json.loads(raw)
    except ValueError:
        report = None
    r.need(report == {"accepted": 3, "rejected": 3, "total_litres": 27},
           "the JSON report accounts for all six input rows and totals accepted litres",
           f"the JSON report has {report!r}; check the totals and account for each input row")


def branch_failures() -> list[list[object]]:
    content, _ = data.tickets_branch()
    failures: list[list[object]] = []
    for n, raw in enumerate(content.splitlines(), start=1):
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError as problem:
            failures.append([n, problem.start, hex(raw[problem.start])])
    return failures


def check_3_2(folder: Path, r: C.Report) -> None:
    expected = branch_failures()
    found, why = C.probe(folder, "import decode as d\n"
                         "lines, failed = d.decode_lines(d.PATH, 'utf-8')\n"
                         "print(json.dumps([len(lines), [[f.line_no, f.position, str(f.byte).lower()] for f in failed]]))")
    if r.need(isinstance(found, list), "decode_lines runs", f"decode_lines does not run yet: {why}"):
        assert isinstance(found, list)
        r.need(found[0] == 120 - len(expected), f"{120 - len(expected)} lines decode as UTF-8",
               f"decode_lines returns {found[0]} decoded lines; expected {120 - len(expected)}")
        r.need([f[0] for f in found[1]] == [f[0] for f in expected],
               f"the {len(expected)} lines that still fail are found: {', '.join(str(f[0]) for f in expected)}",
               f"the failing lines are {[f[0] for f in found[1]]}; expected {[f[0] for f in expected]} (lines count from 1)")
        r.need(found[1] == expected, "each failure names the position and the byte where decoding stopped",
               f"position or byte differ: got {found[1][:1]}, expected {expected[:1]} (use the start of the UnicodeDecodeError)")
    status, output = C.py(folder, "decode.py")
    r.need(status == 0, "decode.py runs to the end", f"decode.py stops: {C.last(output)}")
    try:
        report = json.loads(C.text_of(folder / "out" / "decode_report.json"))
    except ValueError:
        report = {}
    r.need(report.get("encoding") == "utf-8" and report.get("lines") == 120 and report.get("decoded") == 120 - len(expected)
           and [f.get("line_no") for f in report.get("failed", [])] == [f[0] for f in expected],
           "out/decode_report.json accounts for all 120 lines",
           "out/decode_report.json is missing, or its encoding, lines, decoded or failed entries are not the expected ones")
    source = C.text_of(folder / "decode.py")
    r.need(not re.search(r"errors\s*=\s*[\"'](ignore|replace)", source), "no line is decoded with errors ignored or replaced",
           "decode.py uses errors='ignore' or 'replace': that hides the failing lines instead of listing them")


def check_3_3(folder: Path, r: C.Report) -> None:
    lines, reasons = data.tickets_raw()
    found, why = C.probe(folder, "import intake as i\n"
                         "accepted, rejected = i.intake(i.PATH)\n"
                         "print(json.dumps([len(accepted), [[n, reason, bool(str(detail).strip())] for n, reason, detail in rejected]]))")
    if r.need(isinstance(found, list), "intake runs without crashing on any line", f"intake does not get through the file: {why}"):
        assert isinstance(found, list)
        got = {n: reason for n, reason, _ in found[1]}
        r.need(found[0] + len(found[1]) == len(lines), f"every one of the {len(lines)} lines is accounted for",
               f"{found[0]} accepted + {len(found[1])} rejected is not {len(lines)} lines")
        r.need(found[0] == len(lines) - len(reasons), f"{len(lines) - len(reasons)} lines are accepted",
               f"{found[0]} lines are accepted; expected {len(lines) - len(reasons)}")
        differ = sorted(n for n in set(got) | set(reasons) if got.get(n) != reasons.get(n))
        r.need(not differ, f"the {len(reasons)} rejected lines each carry the expected reason code",
               "reason differs at line " + ", ".join(f"{n} (got {got.get(n)}, expected {reasons.get(n)})" for n in differ[:3]))
        r.need(all(has for _, _, has in found[1]), "every rejection has a detail", "a rejection has an empty detail")
    status, output = C.py(folder, "intake.py")
    r.need(status == 0, "intake.py runs to the end", f"intake.py stops: {C.last(output)}")
    rows = list(csv.reader(io.StringIO(C.text_of(folder / "out" / "rejections.csv"))))
    r.need(rows[:1] == [["line_no", "reason", "detail"]] and {int(x[0]): x[1] for x in rows[1:] if x and x[0].isdigit()} == reasons,
           f"out/rejections.csv lists the {len(reasons)} lines with their reasons",
           "out/rejections.csv is missing, has another header, or does not list the expected lines")
    source = C.text_of(folder / "intake.py")
    r.need(not re.search(r"except\s*:|except\s+(Exception|BaseException)\b", source),
           "no bare except, and no except Exception",
           "intake.py catches everything (a bare except or except Exception): name the exception you expect")


LOG_STEPS = ["Reproduce", "Shrink", "Hypothesis", "Test", "Fix", "Regression"]


def log_complete(r: C.Report, folder: Path, defects: list[str]) -> None:
    text = re.sub(r"<!--.*?-->", "", C.text_of(folder / "debug_log.md"), flags=re.S)
    parts = re.split(r"^## +", text, flags=re.M)
    for name in defects:
        part = next((p for p in parts if p.lower().startswith(name.lower())), "")
        empty = [step for step in LOG_STEPS if not C.section_filled(part, step)]
        r.need(not empty, f"debug_log.md: all six steps are written for {name}",
               f"debug_log.md, {name}: nothing (or too little) under {', '.join(empty)}")


def fails_on(folder: Path, test_file: str, defects: list[str]) -> bool:
    """Do the participant's tests pass on the sound package and fail when it carries these defects?"""
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(folder / test_file, Path(tmp) / test_file)
        if (folder / "data").is_dir():
            shutil.copytree(folder / "data", Path(tmp) / "data")
        labtool.package(Path(tmp))
        command = ("-m", "unittest", test_file)
        sound, _ = C.py(Path(tmp), *command)
        labtool.package(Path(tmp), defects)
        seeded, _ = C.py(Path(tmp), *command)
    return sound == 0 and seeded == 1


MONTH_RUNS = ("from pathlib import Path\n"
              "from miqyas.readings import load_meters, load_readings\n"
              "meters = load_meters(Path('data/meters.csv'))\n"
              "a1, r1 = load_readings(Path('data/readings_2026_09.csv'), set(meters))\n"
              "a2, r2 = load_readings(Path('data/readings_2026_09.csv'), set(meters))\n"
              "counts = [len(a1), len(a2)]\n")


def month_numbers(r: C.Report, folder: Path, *, first: bool) -> list[object] | None:
    source = MONTH_RUNS
    if not first:
        source += ("from miqyas.anomalies import find_anomalies\n"
                   "counts.append(len(find_anomalies(a1)))\n")
    found, why = C.probe(folder, source + "print(json.dumps(counts))")
    if not r.need(isinstance(found, list), "the package loads the month", f"the package does not run: {why}"):
        return None
    assert isinstance(found, list)
    return found


def check_3_4(folder: Path, r: C.Report, *, first: bool = False) -> None:
    log_complete(r, folder, ["Defect A"] if first else ["Defect A", "Defect B"])
    if not r.need((folder / "test_regression.py").is_file(), "test_regression.py is there"):
        return
    status, output = C.py(folder, "-m", "unittest", "test_regression.py")
    r.need(status == 0, "the regression tests pass on your fixed package", C.last(output))
    r.need(fails_on(folder, "test_regression.py", ["D1", "D1b"]), "a regression test fails when defect A is put back",
           "no test fails when defect A is put back: the test does not guard against it")
    if not first:
        r.need(fails_on(folder, "test_regression.py", ["D2"]), "a regression test fails when defect B is put back",
               "no test fails when defect B is put back: the test does not guard against it")
    numbers = month_numbers(r, folder, first=first)
    if numbers:
        r.need(numbers[0] == numbers[1] == 17561, "two runs over the month both accept 17561 rows",
               f"two runs accept {numbers[0]} and {numbers[1]} rows; both should be 17561")
        if not first:
            r.need(numbers[2] == 18, "the month has 18 anomalies", f"the month has {numbers[2]} anomalies; expected 18")


C.CHECKS.update({"3.1": check_3_1, "3.2": check_3_2, "3.3": check_3_3, "3.4": check_3_4})
