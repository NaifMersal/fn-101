# Labs

The sixteen 25-minute labs use synthetic Manahil Water Services data. Each starts from its own supplied files. Start with the [installation and readiness guide](prework/README.md).

## Run and check a lab

Open the workspace you built during readiness. Use the same interpreter command to list and check labs.

```text
cd manahil-labs
python lab.py list
python lab.py check 1.1
```

Use `py` or `python3` in place of `python` if that was your verified command. From inside a lab folder the script is one level up, for example `python ../lab.py check 4.2`. To start a missing lab, run `python lab.py start 1.1` from the workspace. To replace your work for that lab with a fresh copy, add `--discard`.

Day 4 uses the standard library, including `unittest`. In lab 4.4, run `python -m unittest test_regression.py` from the lab folder. The optional recorded tutor runs with `python ../tutor.py --recorded`. It works offline. A hosted model is optional and uses `TUTOR_API_KEY` or `OPENROUTER_API_KEY`. The tutor sends the question and any allowed source files named with `--file`. The workspace instructions describe when AI is off and when hint-only help is available.

The [Week 1 coverage map](reference/README.md) links to further Python examples. Environment and project tooling are covered in FN-102.

## For trainers

- Run `python labs/solutions/run_all.py` from the course folder. The runner builds a fresh workspace and uses the same interpreter for all sixteen labs.
- Rehearse the commands with each supported system, including the browser fallback.
- Test the capstone with a sample project folder, the supplied entry point and the [public sample checks](capstone/README.md).
