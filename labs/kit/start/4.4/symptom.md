# A status update appears on two orders

A dispatcher records “Crew assigned” on WO-1. Running `uv run work_order.py` also shows that update on WO-2. Every order should start with an empty list of updates. Adding an update to one order should affect only that order.
