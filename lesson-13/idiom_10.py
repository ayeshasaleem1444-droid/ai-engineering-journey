import dis

def dot(a, b):
    total = 0.0
    for x, y in zip(a, b):
        total += x * y
    return total

dis.dis(dot)
print("dot =", dot([1.0, 2.0, 3.0], [4.0, 5.0, 6.0]))
