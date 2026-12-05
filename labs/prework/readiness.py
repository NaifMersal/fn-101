"""Check that the learner's Python can run a file and read and write UTF-8."""

import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def main() -> int:
    print(f"Python {sys.version.split()[0]}")
    if sys.version_info < (3, 11):
        print("Run uv python install 3.11, then rerun the check with uv run --python 3.11.")
        return 1

    sample = "قراءة 7"
    try:
        with TemporaryDirectory() as folder:
            path = Path(folder) / "reading.txt"
            path.write_text(sample, encoding="utf-8")
            if path.read_text(encoding="utf-8") != sample:
                print("The UTF-8 file did not round-trip. Share this message with your trainer.")
                return 1
    except OSError as error:
        print(f"Python could not read or write the check file: {error}")
        return 1

    print("FN-101 ready")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
