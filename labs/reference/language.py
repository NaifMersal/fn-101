"""Explore values, operators, control flow and the built-in containers."""

from string import Template


class Row:
    """A tiny row vector to show what Python's @ operator calls."""

    def __init__(self, *items):
        self.items = items

    def __matmul__(self, other):
        return sum(a * b for a, b in zip(self.items, other.items, strict=True))

    def __imatmul__(self, other):
        product = self @ other
        self.items = (product,)
        return self


def values_and_operators():
    readings = (None, True, False, 1_000, 0b101, 0o17, 0x1F, 1e-3, 1 + 2j, """two words""")
    print(readings)
    print(int("-1_020"), int(1.5), float("2.5e-3"), complex("1+3j"), int("32", base=4))
    print([bool(value) for value in (None, 0, 0.0, 0j, "", [], (), set(), {}, "False", -3, [0])])
    print(7 + 2, 7 - 2, 7 * 2, 7 / 2, 7 // 2, 7 % 2, 7 ** 2, (7 + 2) * 3)
    total = 7
    total += 2
    total -= 1
    total *= 2
    total /= 2
    total //= 2
    total %= 3
    total **= 2
    print(total, 1 <= total < 10, total == 1, total != 5, total < 5, total > 0, total >= 0)
    print(total > 0 and total < 10, total < 0 or total == 1, not (total > 10))
    print(0b110 & 0b101, 0b110 | 0b101, 0b110 ^ 0b101, ~0b110)
    vector = Row(1, 2)
    print(vector @ Row(2, 3))
    vector @= Row(2, 3)
    print(vector.items)
    text = "M-42"
    print("42" in text, "Z" not in text, text is not None)
    if (size := len(text)) > 2:
        print(f"The ID has {size} characters")


def flow_examples(values):
    # Comments describe the code. pass and Ellipsis do nothing here.
    if not values:
        pass
    else:
        ...

    value = values[0] if values else 0
    if value < 0:
        category = "invalid"
    elif value >= 20:
        category = "high"
    else:
        category = "normal"
    match category:
        case "high":
            print("Inspect the meter")
        case "invalid":
            print("Reject the reading")
        case _:
            print("Keep the reading")

    for value in values:
        if value < 0:
            continue
        if value == 99:
            break
        print("accepted", value)
    else:
        print("The for loop reached the end of the list")

    index = 0
    while index < len(values):
        value = values[index]
        index += 1
        if value < 0:
            continue
        if value == 99:
            break
        print(index, value)
    else:
        print("The while condition became false")


def strings():
    raw = r"reports\readings"
    escaped = "\\ \" \' \n\t\b\r\x5a\u0623"
    continued = "two \
words"
    print(raw, repr(escaped), continued, b"\x5a", u"قراءة")
    text = "meter-reading"
    print(text[0], text[-7:], text + "s", "meter" "-id", "m" * 3, "reading" in text)
    print("".join(character for character in text if character.isalpha()))
    print(" AL-MALAZ ".strip().casefold(), text.partition("-"), text.rsplit("-", 1))
    print(text.startswith("meter"), text.find("reading"), text.replace("-", " "))
    print(text.removeprefix("meter-").translate(str.maketrans("ae", "AE")), text.encode("utf-8"))
    print("%s = %.2f" % ("total", 5 / 3), Template("$name").substitute(name="meter"))
    print(f"{5 / 3:*^+9.2f} {7:04d} {1_234_567:,d}", "42".rjust(5), "42".zfill(4))


def collections():
    values = [7, 2, 4]
    values.append(20)
    values.insert(1, 0)
    values.extend([2, -1])
    print(values[0], values[-1], values[1:4], values[slice(1, 5, 2)], values[::-1])
    values[1:3] = [8, 9]
    del values[0]
    values.remove(-1)
    print(values.pop(), values.count(2), values.index(4))
    values.reverse()
    values.sort()
    saved = values.copy()
    values.clear()
    print(saved, [part for row in [[1, -3], [2, 4]] for part in row if part > 0])

    first, *middle, last = (1, 2, 3, 4)
    pair = (first, last)
    print(middle, pair, (first,), pair.count(1), pair.index(4), pair[:1], [0, *pair])
    print(tuple(item for item in pair if item > 1))

    seen = {1, 1, 2}
    other = {2, 3}
    print(seen.union(other), seen.intersection(other), seen.difference(other), seen.symmetric_difference(other))
    trial = seen.copy()
    trial.add(7)
    trial.update(other)
    trial.intersection_update({1, 2, 7})
    trial.difference_update({1})
    trial.symmetric_difference_update({8})
    trial.discard(99)
    trial.remove(7)
    trial.pop()
    print(trial.isdisjoint({7}), trial.issubset({2, 8}), {1, 2, 8}.issuperset(trial))
    print(sorted({n for n in [1, 2, 2, 3]}), [*sorted(seen)])
    trial.clear()

    counts = dict.fromkeys(["north", "south"], 0)
    counts["north"] += 1
    counts.setdefault("central", 2)
    counts.update({"south": 3})
    print(counts["north"], counts.get("unknown", 0), list(counts.keys()), list(counts.values()))
    print({key: value * 2 for key, value in counts.items() if value > 0})
    print({**counts, "north": 9}, counts.copy())
    counts.pop("south")
    counts.popitem()
    del counts["north"]
    counts.clear()


if __name__ == "__main__":
    values_and_operators()
    flow_examples([7, -1, 20])
    flow_examples([20, 99, 8])
    strings()
    collections()
