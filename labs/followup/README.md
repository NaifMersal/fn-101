# Follow-up task: add a work-order validation rule and test it

Two weeks after the course, extend a copy of your capstone project. Plan for about two hours of work and half an hour of peer review.

Add a rejection reason `FUTURE_OPENED`. Reject an order with a valid opening date after the reporting date supplied to the program. The reporting date itself is allowed. Choose where the new rule belongs among the existing reasons, and explain which reason wins when two rules apply.

## What to hand in

1. The changed Python files and a short note explaining which function or object owns the new rule.
2. Tests for an order opened on the reporting date, one opened a day after it, and a row that breaks the new rule and another one. Use your own small synthetic inputs or extend the public sample. Show the new test fail before the change and pass afterwards.
3. A report rerun on the original inputs. Explain any change in counts with the new rule and check that the same run produces the same bytes twice.
4. A peer review in `REVIEW.md`. Each reviewer names one choice that works, one case still worth testing, and one question about a line. The author answers the question in the same file.

## For the trainer

Record the program change, the test output from `uv run --python 3.11 python -m unittest discover -s tests` or the participant's documented test command, and the completed peer review.
