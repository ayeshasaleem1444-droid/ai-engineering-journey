from collections import Counter, defaultdict, deque
from itertools import chain, islice, product

labels = [1, 0, 1, 1, 0, 1, 0, 0, 1]
counts = Counter(labels)
print(counts, counts.most_common(1))

by_label = defaultdict(list)
for text, label in [("great", 1), ("bad", 0), ("good", 1)]:
    by_label[label].append(text)
print(dict(by_label))

recent = deque(maxlen=3)
for loss in [2.3, 1.9, 1.5, 1.2, 1.0]:
    recent.append(loss)
print(list(recent))

for i, word in enumerate(["a", "b"], start=1):
    print(i, word)

grid = list(product([0.01, 0.1], [16, 32]))
print(grid)
print(list(chain([1, 2], [3, 4])))
print(list(islice(range(100), 3)))
