# Drills: answers

For the trainer. Every output below was produced by running the snippet.

## Drill 1: predict the meter calculation

**1.** `7`. Subtract the starting reading from the ending reading.

**2.** `7`. Each name points to a number used in the subtraction.

**3.** `16
36`. Parentheses make the sum happen first in the second expression.

**4.** `7
9`. Each print uses the value that litres names on that line.

## Drill 2: trace numbers and text

**1.** `19`. Convert the strings before adding.

**2.** `14
7 L`. The multiplication prints its result. The f-string uses the original value of n.

**3.** `7
4`. Rebinding start changes the second difference.

## Drill 3: read a traceback

**1.** ValueError: could not convert string to float: 'N/A'.

**2.** In to_number, on the line `return float(text)`: the last frame of the traceback.

**3.** total called to_number (the `result += ...` line); the module's last line called total.

**4.** One: the first row (0.742) was added, the second holds N/A.

**5.** Catch ValueError inside the loop and count the row as skipped; or validate before converting and collect the row with a reason. Neither lets the row vanish without a trace.

## Drill 4: order the lines, then find the bug

**1.** The distractor is `groups[meter_id] = m3`: it replaces the list by a single number.

```python
def by_meter(readings):
    groups = {}
    for meter_id, m3 in readings:
        if meter_id not in groups:
            groups[meter_id] = []
        groups[meter_id].append(m3)
    return groups
```

**2.** It prints `2.0`: the sum of the two numbers divided by three, because `len(values)` counts the skipped row too. Count the values that were added and divide by that count; the repaired function prints `3.0`. A list that holds only None must then be handled: decide what the mean of nothing is before dividing.
