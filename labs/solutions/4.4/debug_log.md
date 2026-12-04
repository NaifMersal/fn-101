# Debugging log

## Defect C

### Reproduce

Run work_order.py. After adding one update to the first order, both print the update.

### Shrink

Create two orders in isolation. Add one update through the first object's method.

### Hypothesis

The first and second orders appear to share the same list.

### Test

Compare the two updates attributes with is. Both attributes refer to the same list.

### Fix

Create an empty list in the constructor, assigning it to the instance.

### Regression

The test adds one update to the first order and checks both lists. It fails before the repair and passes afterwards.
