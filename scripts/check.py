"""Integer norms on the doubled grid and rational hook norms in the Gaussian model."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod


def grid_check(n):
    perms = []
    for p in permutations(range(n)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        perms.append((p, sign))
    total = 0
    for k in range(n):
        for l in range(n):
            circle = Counter()
            reflected = Counter()
            grid = Counter()
            pieces = Counter()
            for p, sp in perms:
                i = p.index(k)
                for r, sr in perms:
                    weight = sp * sr
                    power = tuple((n + l if a == k else a) + b for a, b in zip(p, r))
                    flip = tuple((2*n - 1 - l if a == k else n - 1 - a) + b
                                 for a, b in zip(p, r))
                    circle[power] += weight
                    reflected[flip] += weight
                    grid[tuple(t % (2*n) for t in power)] += weight
                    pieces[i, power] += weight
            g, c, f, p = (sum(x*x for x in data.values())
                          for data in (grid, circle, reflected, pieces))
            assert g == c + f - p, (n, k, l, g, c, f, p)
            if k == l == 0:
                assert g == factorial(2*n) // 2**n
            total += 1
    return total


def partitions(d, largest):
    if not d:
        yield ()
    for j in range(1, min(largest, d) + 1):
        for tail in partitions(d - j, j):
            yield (j,) + tail


def gaussian_check(d):
    # Hook characters by exterior powers of the standard representation.
    norms = [Fraction(0) for _ in range(d)]
    for parts in partitions(d, d):
        characteristic = [1] + [0] * d
        for length in parts:
            for j in range(d, length - 1, -1):
                characteristic[j] -= (-1)**length * characteristic[j - length]
        for j in range(1, d):
            characteristic[j] -= characteristic[j - 1]
        normalizer = prod((2*j)**m * factorial(m) for j, m in Counter(parts).items())
        for q in range(d):
            norms[q] += Fraction(characteristic[q]**2, normalizer)
    a = [Fraction(comb(2*j, j), 4**j) for j in range(d + 1)]
    b = [Fraction(1)] + [a[j] - a[j-1] for j in range(1, d + 1)]
    for q in range(d):
        grouped = Fraction(0)
        for k in range(q + 1):
            for u in range(q - k + 1):
                for v in range(min(q - k, d - k - u) + 1):
                    grouped += a[k] * a[d - k - u - v] * b[u] * b[v]
        assert grouped == norms[q] == norms[d - 1 - q], (d, q)
    return d


if __name__ == "__main__":
    print("Grid norm identities", sum(grid_check(n) for n in range(2, 6)))
    print("Gaussian hook norms", sum(gaussian_check(d) for d in range(1, 21)))
