# Before Day 1

You need Python 3.11 or newer, a text editor, and a copy of the course files. Download and extract the course ZIP, or open your course checkout. Open a terminal in the extracted folder, the one containing `labs/`. Use a plain-text editor such as VS Code, VSCodium, or IDLE.

## Install and verify Python

| System | Install | Check and run |
|---|---|---|
| Windows | Install Python from the [official downloads page](https://www.python.org/downloads/), then open a new PowerShell window. | Run `py --version`, then `py labs/prework/readiness.py`. Use `python` in both commands if that is the command your installation provides. |
| macOS | Check what is installed first. Install Python from the [official downloads page](https://www.python.org/downloads/) if needed and reopen Terminal. | Run `python3 --version`, then `python3 labs/prework/readiness.py`. |
| Linux | Run the version check first. If you need a newer version, use your distribution's supported Python package or ask the trainer for the fallback. | Run `python3 --version`, then `python3 labs/prework/readiness.py`. |

The last line should be `FN-101 ready`. This verifies that Python can run a course script and read and write UTF-8 data. Build your workspace once using the same command that passed the check.

```text
python labs/kit/setup.py --to manahil-labs
```

Replace `python` with `py` or `python3` if you used one of those above. Open the generated `manahil-labs` folder in your editor. If you used an older edition, choose a new workspace folder to keep your previous work.

## Use the preconfigured fallback

If you cannot install Python locally, open the FN-101 repository on GitHub and choose **Code → Codespaces → Create codespace** when Codespaces is available to you. Open a terminal in the browser editor and run `python labs/prework/readiness.py`. The course dev container prepares Python, the workspace, and the later notebook and test tools. Open `manahil-labs` in the file tree and follow the same exercises as the local installation. If your account or network blocks Codespaces, send the trainer the failed command and its last error line and use a prepared Academy workstation.

## Optional practice

Start with the values sheet before Day 1. Conditions and loops are taught on Day 2, and both practice sheets are available if you want a preview or review. The entry quiz helps you identify which topics to practise.

- [Values and arithmetic](1_values.md)
- [Conditions](2_conditions.md)
- [Loops](3_loops.md)
- [Entry quiz](entry_quiz.md)

Predict what a snippet prints, then save it in a file and run it with your Python command. When the result differs, mark the first line where your prediction changed. Work without an assistant on the pre-work.

Install project tools when you meet them on [Day 4](../README.md#day-4-project-tools).
