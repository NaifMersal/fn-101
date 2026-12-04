"""Check the runnable standard-library examples and the public capstone data."""

import importlib.util
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

LABS = Path(__file__).resolve().parents[1]


def main() -> None:
    reference = LABS / "reference"
    for filename in ("language.py", "functions.py", "records.py", "standard_library.py"):
        subprocess.run([sys.executable, filename], cwd=reference, check=True)
    subprocess.run([sys.executable, "-m", "district_tools"], cwd=reference, check=True)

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
    print("Reference examples and capstone data pass")


if __name__ == "__main__":
    main()
