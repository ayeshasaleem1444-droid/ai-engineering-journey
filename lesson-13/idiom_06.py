import time
from contextlib import contextmanager

@contextmanager
def timer(name):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{name}: {time.perf_counter() - start:.4f}s")

def parse_label(text):
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"label must be an integer, got {text!r}") from None

with timer("work"):
    total = sum(range(1_000_000))
print(total)
print(parse_label("3"))
try:
    parse_label("cat")
except ValueError as error:
    print("caught:", error)
