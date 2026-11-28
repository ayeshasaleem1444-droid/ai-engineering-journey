import math

def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))

def mean(values):
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)

def std(values):
    m = mean(values)
    return math.sqrt(sum((v - m) ** 2 for v in values) / len(values))

def make_standardizer(rows):
    columns = list(zip(*rows))
    means = [mean(col) for col in columns]
    scales = []
    for col in columns:
        s = std(col)
        scales.append(s if s > 0 else 1.0)
    def standardize(row):
        return [(value - m) / s for value, m, s in zip(row, means, scales, strict=True)]
    return standardize

print(dot([1.0, 2.0, 3.0], [4.0, 5.0, 6.0]))
values = [2, 4, 4, 4, 5, 5, 7, 9]
print(mean(values), std(values))
train_rows = [[1.0, 100.0], [2.0, 200.0], [3.0, 300.0]]
standardize = make_standardizer(train_rows)
print([[round(v, 3) for v in standardize(row)] for row in train_rows])
print([round(v, 3) for v in standardize((4.0, 400.0))])
