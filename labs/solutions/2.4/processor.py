from readings import readings

accepted = [row for row in readings if row["litres"] >= 0]
counts = {}
totals = {}
for row in accepted:
    district = row["district"]
    counts[district] = counts.get(district, 0) + 1
    totals[district] = totals.get(district, 0) + row["litres"]

for district in sorted(totals):
    print(district, counts[district], totals[district])
