litres = int(input("Reading in litres: "))

if litres < 0:
    print("invalid")
elif litres >= 20:
    print("high")
else:
    print("normal")
