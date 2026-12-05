# Day 4 capstone rehearsal

Spend about 12 minutes tracing three work orders and practising a change you can explain. Work in pairs and take turns at the keyboard.

## Trace the report · 5 min

1. Open [the three work orders](work_orders.csv) and the [crew list](../data/crews.jsonl). Use the capstone's [rejection rules](../README.md#the-rules) in order. Explain which rule rejects a row and where its line number comes from.
2. Use 2026-10-31 as the report date. Predict the accepted and rejected counts, how many closed hours Al-Rabwa records, and which open order is more than 14 days old.
3. Compare with [the rejection log](expected/rejections.csv), [the JSON summary](expected/summary.json), and [the report](expected/report.md). Point to where you would verify the same count in two outputs.

## Change one rule with a test · 7 min

Open a terminal in `labs/capstone/rehearsal`. Run the supplied tests for the deadline rule.

```text
uv run --python 3.11 python -m unittest test_overdue
```

Imagine the supervisor changes the rule to **more than 16 days**. Predict how this affects WO-10001. Update its expectation in [the test](test_overdue.py) and run it. Explain the failure, then update [the method](overdue.py) and run the tests again. Tell your partner which values the method uses and which parts of the example report would change. The full capstone uses the 14-day rule in its brief.
