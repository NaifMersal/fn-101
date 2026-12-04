from readings import known, readings

counts = {}
for meter_id, litres in readings:
    if meter_id in known and litres >= 0:
        counts[meter_id] = counts.get(meter_id, 0) + 1

for meter_id in sorted(counts):
    print(meter_id, counts[meter_id])
missing = ", ".join(sorted(known - set(counts)))
print(f"Missing: {missing}")
