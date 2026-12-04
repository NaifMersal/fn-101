# FN-102 handoff from FN-101

FN-101 ends with a runnable Python project. Its capstone starter supplies the command-line entry point and the learners implement the loading, validation, object model, reporting and tests. The handoff into FN-102 is a Python program, synthetic or open input files, a short run guide and local tests. A learner can bring their FN-101 project or start with Sanabel's supplied library report. [Current FN-102 course outline](https://sdaiaacademy.github.io/fn-102/)

## Topics to transfer

| Topic | Material to adapt from FN-101 2027.2.0 | Destination in FN-102 |
|---|---|---|
| Project environments | Former Day 4 session 1 environment slides, workspace project file and lockfile. Shell activation and package installation from the Week 1 reference map. | Extend the existing environments and lockfiles session. Declare dependencies in a project file, lock them, and verify a locked install in a clean copy. |
| Notebook state and moving analysis into a program | Former labs 4.1 and 4.2, including the stale-kernel exercise and supplied analysis notebook. | Use a short notebook with one hidden-state problem. Restart and run all, identify the stable operations, and move them into testable functions and an importable module. |
| Command-line entry points and arguments | Former Day 4 session 2, including its `__main__`, `argparse`, defaults, exit codes and logging. | Provide a thin CLI for an existing Python program. Teach required arguments, a deliberate failure status, readable diagnostics, and privacy-safe logging. |
| Shell scripting and automation | The Python command from former lab 4.2 and existing FN-102 shell lessons. | Reuse paths, environment variables, quoting and redirection to write a small shell wrapper. Run it from a fresh copy and show how it reports success and failure. |
| Repository delivery and test automation | Former public-repository submission and fresh-clone rehearsal. The old anomaly-test exercise is an optional source of test cases. | Keep Git, review, CI, and peer reproduction in FN-102. Run the same tests locally and in CI, then reproduce the report using only the README and the declared inputs. |

For the original examples, use revision `d0b74ee` of FN-101. The main sources are `slides/day4.html`, `labs/D4_1_run_notebook_out.html`, `labs/D4_2_move_supplied_notebook.html`, `labs/kit/start/4.1/`, `labs/kit/start/4.2/` and `labs/kit/workspace/`.

## Proposed additional day

Run this integration day after FN-102's existing shell, Git, locking and testing lessons. Learners use one program throughout. Adapt the same tasks to Sanabel when a capstone submission is unavailable.

| Session | What learners produce |
|---|---|
| 1. Establish the baseline | A successful report run from supplied inputs, recorded output, and evidence that a notebook can run from a fresh kernel if the project uses one. |
| 2. Make the entry point predictable | A thin, tested Python CLI with explicit input and output arguments and a readable failure path. |
| 3. Make the command repeatable | A shell script that invokes the Python program, propagates failures, and captures useful logs. The project installs from its declared environment and lock file. |
| 4. Hand it to a peer | A README with one command, passing tests in CI, and the same reported results reproduced by a peer from a fresh clone. |

FN-101 teaches Python scripts and functions, classes and design, validation, unit tests, and debugging. FN-102 starts from that programming foundation and teaches delivery. Keep short, supplied run commands usable in FN-101 so learners can enter FN-102 able to run a Python program with arguments.
