# Before Day 1

You need uv, a text editor, and a copy of the course files. Open your course checkout or download and extract the course ZIP. Open a terminal in the course folder, the one containing `labs/`. Use a plain-text editor such as VS Code or VSCodium.

## Install uv and check your setup

Follow the [official uv installation instructions](https://docs.astral.sh/uv/getting-started/installation/) for Windows, macOS or Linux. Open a new terminal in the course folder. Run each line in order.

```text
uv --version
uv python install 3.11
uv run --python 3.11 labs/prework/readiness.py
```

uv installs and selects Python 3.11. Look for `FN-101 ready` to confirm Python can run a course script and read and write UTF-8 data. Then build your lab workspace.

```text
uv run --python 3.11 labs/kit/setup.py --to manahil-labs
```

Open the generated `manahil-labs` folder in your editor. The workspace tells uv to use Python 3.11, so the lab commands start with `uv run`. If you used an older edition, choose a new workspace folder with `--to` to keep your previous work.

## Use the preconfigured fallback

If you cannot install uv or Python locally, open the FN-101 repository on GitHub and choose **Code → Codespaces → Create codespace** when Codespaces is available to you. The course dev container provides uv and Python and creates the workspace. Open a terminal in the browser editor and run `uv run --python 3.11 labs/prework/readiness.py`. Open `manahil-labs` in the file tree. If your account or network blocks Codespaces, send the trainer the failed command and its last error line and use a prepared Academy workstation.

## Predict, run and edit a first program

If you are new to programming, do this before Day 1. Work without an assistant.

1. Open the [first example on the values sheet](1_values.md). Predict what it prints.
2. Save just the three lines of Python as `first_values.py` in your course folder. Run `uv run --python 3.11 first_values.py` and compare the result with your prediction.
3. Change `1500` to `2300` and save the file. Predict the new output, then repeat the same command to check.

## Optional practice

Try more examples on the values sheet. Conditions and loops are taught on Day 2, and both practice sheets offer a preview or review. The entry quiz helps you identify which topics to practise.

- [Values and arithmetic](1_values.md)
- [Conditions](2_conditions.md)
- [Loops](3_loops.md)
- [Entry quiz](entry_quiz.md)

When an output differs from your prediction, mark the first line where your trace changed. Work without an assistant on the pre-work.
