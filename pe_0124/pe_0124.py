"""
Implementation of the solutions for the problem 124 of Project Euler

See the README file for the explanation of the solutions
"""

import sys
from pathlib import Path

# Allow running this file directly while still importing from the repo root.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from utils import timer, sieve_of_eratosthenes


def radical_sieve(n: int) -> int:
    """
    Find the radical of integers up to a number. It works in a similar
    way as a sieve of eratosthenes
    """
    primes = sieve_of_eratosthenes(n)

    # Edge cases
    if n <= 1:
        return [0, 1]
    
    if n == 2:
        return [0, 1, 2]

    # Initialize sieve
    sieve = [0, 1] + [1] * (n-1)
    
    for p in primes:
        # Every p-th number, multiply its radical by p
        for idx in range(p, n+1, p):
            sieve[idx] *= p

    return sieve


@timer
def solution_1(limit: int, k: int) -> int:

    # Get radicals
    radicals = radical_sieve(limit)

    # Make table with (radical, n) for each row.
    table = list(zip(radicals, [*range(limit+1)]))
    table.sort()

    # Return radical of k-th element
    return table[k][1]


if __name__ == "__main__":
    limit = 100_000
    k = 10_000

    solution_1(limit, k)