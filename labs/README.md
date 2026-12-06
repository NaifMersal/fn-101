# Labs

The sixteen 25-minute labs use synthetic Manahil Water Services data. Each starts from its own supplied files. Start with the [installation and readiness guide](prework/start.html).

## Run and check a lab

From the course folder, enter the workspace built during readiness and run these commands.

```text
cd manahil-labs
uv run lab.py list
uv run lab.py check 1.1
```

From inside a lab folder, the script is one level up. For example, in folder `4.2`, run `uv run ../lab.py check 4.2`. To start a missing lab, run `uv run lab.py start 1.1` from the workspace. To replace your work for that lab with a fresh copy, add `--discard`.

Day 4 uses the standard library, including `unittest`. In lab 4.4, run `uv run python -m unittest test_regression.py` from the lab folder. The optional recorded tutor runs with `uv run ../tutor.py --recorded`. It works offline. A hosted model is optional and uses `TUTOR_API_KEY` or `OPENROUTER_API_KEY`. The tutor sends the question and any allowed source files named with `--file`. The workspace instructions describe when AI is off and when hint-only help is available.

The [Week 1 coverage map](reference/README.md) links to further Python examples. Environment and project tooling are covered in FN-102.

## For trainers

- Run `uv run --python 3.11 labs/solutions/run_all.py` from the course folder. The runner builds a fresh workspace and uses the same interpreter for all sixteen labs.
- Rehearse the commands with each supported system, including the browser fallback.
- Test the capstone with a sample project folder, the supplied entry point and the [public sample checks](capstone/README.md).
