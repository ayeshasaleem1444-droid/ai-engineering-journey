import statistics


def median(values):
    ordered = sorted(values)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


for values in ([3, 1, 2], [4, 1, 3, 2], [5, 1, 9, 3, 7]):
    print(values, median(values), statistics.median(values), median(values) == statistics.median(values))
