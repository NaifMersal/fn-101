"""Check the runnable standard-library examples and the public capstone data."""

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

LABS = Path(__file__).resolve().parents[1]


def main() -> None:
    reference = LABS / "reference"
    for filename in ("language.py", "functions.py", "records.py", "standard_library.py"):
        subprocess.run([sys.executable, "-X", "utf8", filename], cwd=reference, check=True)
    subprocess.run([sys.executable, "-X", "utf8", "-m", "district_tools"], cwd=reference, check=True)

    with TemporaryDirectory() as folder:
        target = Path(folder)
        subprocess.run([sys.executable, str(LABS / "_tools" / "make_capstone.py"), "--to", folder], check=True)
        for name in ("work_orders.csv", "crews.jsonl"):
            if (target / name).read_bytes() != (LABS / "capstone" / "data" / name).read_bytes():
                raise SystemExit(f"The capstone generator differs from the checked-in {name}")
    sample = LABS / "capstone" / "tests_public" / "test_sample.py"
    spec = importlib.util.spec_from_file_location("capstone_sample", sample)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not (module.ROOT / "data" / "work_orders.csv").is_file():
        raise SystemExit("The capstone test cannot find the public dataset")
    with TemporaryDirectory() as folder:
        smoke_entry_point(Path(folder))
    print("Reference examples, capstone data and the supplied entry point pass")


def smoke_entry_point(folder: Path) -> None:
    """Check the CLI dispatch without supplying the learners' report implementation."""
    shutil.copytree(LABS / "capstone" / "workorders", folder / "workorders")
    (folder / "workorders" / "report.py").write_text(
        "from datetime import date\n"
        "from pathlib import Path\n"
        "def write_report(orders, crews, as_of, out):\n"
        "    assert orders == Path('orders.csv') and crews == Path('crews.jsonl')\n"
        "    assert as_of == date(2026, 10, 31) and out == Path('out')\n"
        "    print('write_report called')\n",
        encoding="utf-8",
    )
    for source in ("orders.csv", "crews.jsonl"):
        (folder / source).touch()
    args = [sys.executable, "-m", "workorders", "report", "--orders", "orders.csv", "--crews", "crews.jsonl",
            "--as-of", "2026-10-31", "--out", "out"]
    result = subprocess.run(args, cwd=folder, capture_output=True, text=True)
    if result.returncode != 0 or result.stdout.strip() != "write_report called":
        raise SystemExit(f"Capstone entry point failed to call the report: {result.stderr}")
    (folder / "orders.csv").unlink()
    result = subprocess.run(args, cwd=folder, capture_output=True, text=True)
    if result.returncode != 2 or "Input file is missing" not in result.stderr or result.stdout:
        raise SystemExit("Capstone entry point failed to reject a missing input before calling the report")


if __name__ == "__main__":
    main()
