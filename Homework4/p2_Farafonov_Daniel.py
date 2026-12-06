"""Homework 4, Problem 2: functional programming.

Daniel Farafonov
"""

import functools
import itertools
from typing import Iterator, Tuple

from p1_Farafonov_Daniel import rnd_gen


def gen_rndtup(m: int) -> Iterator[Tuple[int, int]]:
    """Yields an infinite sequence of random tuples (a, b) with 0 <= a <= b < m."""
    numbers = rnd_gen(1, -1)
    while True:
        a = next(numbers) % m
        b = next(numbers) % m
        yield min(a, b), max(a, b)


def main() -> None:
    """Runs and prints the results for parts a) to e)."""
    print('a)', list(itertools.islice(gen_rndtup(10), 8)))

    pairs = itertools.filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10))
    print('b)', list(itertools.islice(pairs, 8)))

    firsts = (x % 101 for x in rnd_gen(1, -1))
    seconds = (x % 101 for x in rnd_gen(2, -1))
    ordered = ((a, b) for a, b in zip(firsts, seconds) if a <= b)
    for a, b in itertools.islice(ordered, 8):
        print('c)', (a, b))

    numbers = map(lambda x: x % 101, rnd_gen(1, -1))
    multiples = filter(lambda x: x % 13 == 0, numbers)
    print('d)', list(itertools.islice(multiples, 10)))

    big_sums = filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(10))
    first_ten = list(itertools.islice(big_sums, 10))
    total = functools.reduce(
        lambda acc, t: tuple(map(lambda x, y: x + y, acc, t)), first_ten)
    print('e)', first_ten)
    print('e) sum:', total)


if __name__ == '__main__':
    main()
