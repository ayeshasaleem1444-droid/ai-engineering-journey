import sys

import numpy as np

sys.path.insert(0, "code")
from main import best_time, dot


def matvec(matrix, vector):
    return [dot(row, vector) for row in matrix]


for size in (4, 64, 1024):
    matrix = [[(i + j) / size for j in range(size)] for i in range(size)]
    vector = [1.0] * size
    arr_matrix = np.array(matrix)
    arr_vector = np.array(vector)
    pure = matvec(matrix, vector)
    fast = arr_matrix @ arr_vector
    print(size, np.allclose(pure, fast),
          f"python {best_time(lambda: matvec(matrix, vector)) * 1000:.3f} ms",
          f"numpy {best_time(lambda: arr_matrix @ arr_vector) * 1000:.3f} ms")
