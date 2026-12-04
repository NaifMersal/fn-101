"""Explore calls, scope, iterators, decorators and selected built-in functions."""

import asyncio
from functools import wraps
from types import SimpleNamespace


def rate(litres, /, multiplier=0.5, *, fee=0):
    return litres * multiplier + fee


def total(*values):
    return sum(values)


def double(**values):
    return {key: value * 2 for key, value in values.items()}


def countdown(n):
    if n <= 0:
        return []
    return [n, *countdown(n - 1)]


def numbered_report(prefix):
    line = 0

    def label(text):
        nonlocal line
        line += 1
        return f"{prefix} {line}: {text}"

    return label


calls = 0


def record_call(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        global calls
        calls += 1
        print(f"Call {calls}: {function.__name__}")
        return function(*args, **kwargs)

    return wrapper


@record_call
def accepted(values):
    for value in values:
        if value >= 0:
            yield value


async def arrivals():
    for value in (7, 20):
        yield value


async def read_one_arrival():
    items = aiter(arrivals())
    print(await anext(items))


def builtins():
    values = [7, 0, 20]
    print(abs(-7), pow(2, 3), round(2.45, 1), divmod(20, 3))
    print(len(values), sum(values), max(values), min(values), all(v >= 0 for v in values), any(values))
    print(sorted(values), list(reversed(values)), list(enumerate(values)), list(zip("ABC", values)))
    print(values[slice(1, 3)], list(range(2)), list(map(lambda x: x * 2, values)))
    print(list(filter(lambda x: x > 0, values)))
    print(type(values).__name__, id(values) == id(values), hash((7, 20)), callable(total))
    print(isinstance(values, list), issubclass(bool, int), frozenset(values))
    data = bytearray(b"AB")
    view = memoryview(data)
    view[1] = ord("Z")
    print(bytes(data), repr(data), ascii("قراءة"), format(7, "04d"), chr(90), bin(7), oct(7), hex(7))
    meter = SimpleNamespace(id="M-01")
    setattr(meter, "active", True)
    print("active" in dir(meter), hasattr(meter, "active"), getattr(meter, "active"), vars(meter))
    delattr(meter, "active")
    print("meter" in locals(), "record_call" in globals())

    # Only fixed course expressions are evaluated here.
    print(eval("7 + 20"))
    namespace = {}
    report = compile("total = 7 + 20", "<course example>", "exec")
    exec(report, namespace)
    print(namespace["total"])


if __name__ == "__main__":
    print(rate(7), rate(7, multiplier=2, fee=1), total(7, 20), double(north=7, south=20))
    print(countdown(3))
    report_line = numbered_report("Reading")
    print(report_line("arrived"), report_line("accepted"))
    rows = iter(accepted([7, -1, 0, 20]))
    print(next(rows), list(rows))
    asyncio.run(read_one_arrival())
    builtins()
