"""Explore files, encodings, exceptions and standard-library modules."""

import base64
import csv
import io
import json
import math
import os
import pickle
import random
import shutil
import sys
import time
import timeit
from functools import partial
from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Iterable


def usable_reading(text: str) -> int | None:
    try:
        reading = int(text)
    except ValueError as error:
        raise ValueError(f"invalid reading {text!r}") from error
    else:
        return reading if reading >= 0 else None
    finally:
        print("Finished checking the field")


def load_csv(path: Path) -> Iterable[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as source:
        yield from csv.DictReader(source)


def files(folder: Path) -> None:
    report_dir = folder / "reports"
    report_dir.mkdir()
    csv_path = report_dir / "readings.csv"
    with csv_path.open("x", encoding="utf-8", newline="") as source:
        writer = csv.writer(source)
        writer.writerow(["district", "litres"])
        writer.writerow(["الملز", 7])
    with csv_path.open("a", encoding="utf-8", newline="") as source:
        csv.writer(source).writerow(["الملز", 20])
    rows = list(load_csv(csv_path))
    assert len(rows) == 2, "the example writes two rows"
    print(rows)
    print(csv_path.parent.name, csv_path.name, csv_path.stem, csv_path.suffix, csv_path.parts[-2:])
    print(report_dir.exists(), report_dir.is_dir(), csv_path.is_file(), sorted(p.name for p in report_dir.iterdir()))

    summary = {"district": rows[0]["district"], "litres": 27}
    text = json.dumps(summary, ensure_ascii=False)
    print(json.loads(text))
    json_path = report_dir / "summary.json"
    with json_path.open("wt", encoding="utf-8") as source:
        json.dump(summary, source, ensure_ascii=False)
    with json_path.open("r+", encoding="utf-8") as source:
        print(json.load(source))

    binary = base64.b64encode(text.encode("utf-8"))
    payload = report_dir / "encoded.bin"
    payload.write_bytes(binary)
    with payload.open("rb+") as source:
        print(base64.b64decode(source.read()).decode("utf-8"))

    # Only read back the exact pickle created in this example.
    snapshot = report_dir / "snapshot.pkl"
    with snapshot.open("wb") as source:
        pickle.dump(summary, source)
    with snapshot.open("rb") as source:
        print(pickle.load(source))

    copy = io.StringIO()
    with csv_path.open(encoding="utf-8") as source:
        shutil.copyfileobj(source, copy)
    print(copy.getvalue().splitlines()[0])
    touch = report_dir / "done.txt"
    touch.touch()
    moved = report_dir / "moved.txt"
    shutil.move(touch, moved)
    renamed = report_dir / "renamed.txt"
    os.rename(moved, renamed)
    os.remove(renamed)
    print(sorted(path.name for path in folder.glob("reports/*.csv")))


def system_and_utilities() -> None:
    print("practice" if os.environ.get("FN101_MODE") == "practice" else "default")
    print(bool(os.getcwd()), bool(sys.path), len(sys.argv))
    print(bool(Path.home()), Path("~").expanduser() == Path.home(), bool(shutil.which("python")))
    print(sys.stdin.readable(), sys.stdout.writable(), sys.stderr.writable())
    original = Path.cwd()
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        os.mkdir(folder / "scratch")
        try:
            os.chdir(folder)
            print(Path("scratch").is_dir())
        finally:
            os.chdir(original)
        files(folder)
    print(math.isqrt(81), random.Random(42).choice([7, 20]), list(islice(range(5), 2)))
    round_litres = partial(round, ndigits=1)
    print(round_litres(7.25), timeit.timeit(lambda: sum((7, 20)), number=10) >= 0)
    start = time.perf_counter_ns()
    time.sleep(0.001)
    print(time.perf_counter_ns() >= start, time.strftime("%Y-%m-%d")[:4].isdigit())


if __name__ == "__main__":
    print(usable_reading("7"))
    try:
        usable_reading("broken")
    except ValueError as error:
        print(type(error.__cause__).__name__, str(error))
    system_and_utilities()
