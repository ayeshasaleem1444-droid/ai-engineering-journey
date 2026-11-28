from __future__ import annotations

from collections.abc import Sequence

def mean(values: Sequence[float]) -> float:
    return sum(values) / len(values)

print(mean([2.0, 4.0, 6.0]))
print(mean.__annotations__)

def main() -> None:
    print("demo runs only when executed directly")

if __name__ == "__main__":
    main()
