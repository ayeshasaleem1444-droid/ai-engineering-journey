import time

import numpy as np

x = np.random.random(200_000)
y = np.random.random(200_000)
for i in range(5):
    start = time.perf_counter()
    np.dot(x, y)
    print(i, round((time.perf_counter() - start) * 1000, 3), "ms")
