# Labs

The sixteen 25-minute labs use synthetic Manahil Water Services data. Each starts from its own supplied files. Start with the [installation and readiness guide](prework/README.md).

## Days 1 to 3

Open the workspace you built during readiness. Use the same interpreter command to list and check labs.

```text
cd manahil-labs
python lab.py list
python lab.py check 1.1
```

Use `py` or `python3` in place of `python` if that was your verified command. From inside a lab folder the script is one level up, for example `python ../lab.py check 1.1`. To start a missing lab, run `python lab.py start 1.1` from the workspace. To replace your work for a lab with a fresh copy, add `--discard`.

## Day 4 project tools

The notebook needs additional packages. The workspace isolates them from other projects and includes a lockfile so everyone can use the same dependency versions. Install [uv for your system](https://docs.astral.sh/uv/getting-started/installation/), open a new terminal, and run this from `manahil-labs`.

```text
uv --version
uv sync --locked
uv run python --version
cd 4.1
uv run jupyter lab analysis.ipynb
```

An editor that opens notebooks can use the Python interpreter in the workspace's `.venv` as its kernel. See [Week 1 reference coverage](reference/README.md) for activation commands, a scratch environment, and extension examples.

## For trainers

- Run `python labs/solutions/run_all.py` from the course folder. The runner builds a fresh workspace. Days 1 to 3 use the launching Python. Day 4 uses the locked environment, so the complete run requires uv.
- Rehearse the learner instructions on each supported system. Prepare the browser fallback or a lab workstation with the same edition, including the Day 4 packages.
- Test the capstone submission flow with a sample repository and its public tests. Use the [capstone brief](capstone/README.md).

Lab 4.4 can use recorded tutor hints with `uv run ../tutor.py --recorded` from the lab folder. A hosted model is optional. It uses `TUTOR_API_KEY` or `OPENROUTER_API_KEY`, with `TUTOR_MODEL` to choose the model. The tutor sends the question and any allowed source files named with `--file`. The workspace's assistant instructions describe when AI is off and when hint-only help is available.
