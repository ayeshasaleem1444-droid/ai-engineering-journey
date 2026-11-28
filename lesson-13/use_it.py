import itertools
import math
import statistics

values = [2, 4, 4, 4, 5, 5, 7, 9]
print(statistics.fmean(values), statistics.pstdev(values))
print(math.sumprod([1.0, 2.0, 3.0], [4.0, 5.0, 6.0]))
print(list(itertools.batched(range(10), 4)))
import random
import time

import numpy as np

def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))

rng = random.Random(0)
a = [rng.random() for _ in range(200_000)]
b = [rng.random() for _ in range(200_000)]

start = time.perf_counter()
py_result = dot(a, b)
py_ms = (time.perf_counter() - start) * 1000

x = np.array(a)
y = np.array(b)
start = time.perf_counter()
np_result = float(np.dot(x, y))
np_ms = (time.perf_counter() - start) * 1000

print(f"python {py_ms:.2f} ms  numpy {np_ms:.3f} ms")
print(py_result, np_result, py_result == np_result)

X = np.array([[1.0, 100.0], [2.0, 200.0], [3.0, 300.0]])
mu = X.mean(axis=0)
sigma = X.std(axis=0)
print((X - mu) / sigma)
norms = np.sqrt(((X - mu) ** 2).sum(axis=1, keepdims=True))
print(((X - mu) / norms).shape)
