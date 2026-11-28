from itertools import islice

def batches(items, batch_size, drop_last=False):
    if batch_size < 1:
        raise ValueError("batch_size must be at least 1")
    def _batch_iter():
        iterator = iter(items)
        while True:
            batch = list(islice(iterator, batch_size))
            if not batch:
                return
            if drop_last and len(batch) < batch_size:
                return
            yield batch
    return _batch_iter()

print(list(batches(range(10), 4)))
print(list(batches(range(10), 4, drop_last=True)))
squares = (i * i for i in range(7))
print([len(batch) for batch in batches(squares, 3)])
for epoch in range(2):
    sizes = [len(batch) for batch in batches(range(10), 4)]
    print(epoch, sizes)
