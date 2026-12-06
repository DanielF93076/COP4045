"""Homework 4, Problem 1: random number generator.

Daniel Farafonov
"""

from typing import Iterator

MODULUS = 2 ** 32
MULTIPLIER = 22695477
INCREMENT = 1


class RndSeq:
    """Iterator over n pseudo-random numbers from seed x0 (infinite if n < 0)."""

    def __init__(self, x0: int, n: int) -> None:
        self.x = x0
        self.n = n
        self.count = 0

    def __iter__(self) -> 'RndSeq':
        return self

    def __next__(self) -> int:
        if 0 <= self.n <= self.count:
            raise StopIteration
        self.x = (MULTIPLIER * self.x + INCREMENT) % MODULUS
        self.count += 1
        return self.x


def rnd_gen(x0: int, n: int) -> Iterator[int]:
    """Yields n pseudo-random numbers from seed x0 (infinite if n < 0)."""
    x = x0
    count = 0
    while n < 0 or count < n:
        x = (MULTIPLIER * x + INCREMENT) % MODULUS
        count += 1
        yield x


def main() -> None:
    """Prints the first 10 numbers with seed 2 from the class and the generator."""
    print('RndSeq(2, 10):', [i for i in RndSeq(2, 10)])
    print('rnd_gen(2, 10):', [i for i in rnd_gen(2, 10)])


if __name__ == '__main__':
    main()
