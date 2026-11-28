import random

def train_test_split(items, test_fraction=0.2, seed=0):
    if not 0 < test_fraction < 1:
        raise ValueError("test_fraction must be between 0 and 1")
    if len(items) < 2:
        raise ValueError("need at least 2 items to split")
    n_test = max(1, min(len(items) - 1, round(len(items) * test_fraction)))
    indexes = list(range(len(items)))
    random.Random(seed).shuffle(indexes)
    test = [items[i] for i in indexes[:n_test]]
    train = [items[i] for i in indexes[n_test:]]
    return train, test

items = list(range(10))
train, test = train_test_split(items, test_fraction=0.2, seed=1)
print(train, test)
train2, test2 = train_test_split(items, test_fraction=0.2, seed=1)
print(train == train2 and test == test2)
_, test3 = train_test_split(items, test_fraction=0.2, seed=2)
print(test3)
print(items)
