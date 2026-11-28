
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Example:
    text: str
    label: int

@dataclass
class TrainConfig:
    lr: float = 0.01
    hidden: list[int] = field(default_factory=lambda: [64, 32])

a = Example("great", 1)
b = Example("great", 1)
print(a == b, len({a, b}))
print(TrainConfig(), TrainConfig(lr=0.1))
first = TrainConfig()
first.hidden.append(16)
print(first.hidden, TrainConfig().hidden)
class SquaresDataset:
    def __init__(self, n):
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, index):
        if not 0 <= index < self.n:
            raise IndexError(index)
        return index, index * index

ds = SquaresDataset(4)
print(len(ds), ds[2])
print(list(ds))
class SquaresDataset:
    def __init__(self, n):
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, index):
        if not 0 <= index < self.n:
            raise IndexError(index)
        return index, index * index

ds = SquaresDataset(4)
print(len(ds), ds[2])
print(list(ds))
class SquaresDataset:
    def __init__(self, n):
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, index):
        if not 0 <= index < self.n:
            raise IndexError(index)
        return index, index * index

ds = SquaresDataset(4)
print(len(ds), ds[2])
print(list(ds))
