from readings import readings

count = 0
total = 0
for meter_id, litres in readings:
    if litres < 0:
        continue
    count += 1
    total += litres
print(count)
print(total)
