#!/usr/bin/env python3
"""Exact coefficient matrix and identity-minor checks for HP_v."""

import argparse
from fractions import Fraction
import itertools
import platform
import time


def construction(v):
    if v < 2:
        raise ValueError("v must be at least 2")
    m = (v - 2) // 2
    pairs = tuple((2 * i + 1, 2 * i + 2) for i in range(m))
    a = frozenset(edge for x, y in pairs for edge in ((x, y), (y, x)))
    edges = frozenset((i, j) for i in range(v) for j in range(v) if i != j)
    paths = []
    for bits in itertools.product((0, 1), repeat=m):
        order = [0]
        for pair, bit in zip(pairs, bits):
            order.extend(pair if bit == 0 else pair[::-1])
        order.extend(range(2 * m + 1, v))
        path = frozenset(zip(order, order[1:]))
        paths.append((path & a, path - a))
    return a, edges - a, paths


def coefficients(v, a):
    """Sparse full matrix indexed by frozensets of A and B edges."""
    matrix = {}
    for permutation in itertools.permutations(range(v)):
        path = frozenset(zip(permutation, permutation[1:]))
        key = (path & a, path - a)
        matrix[key] = matrix.get(key, 0) + 1
    return matrix


def rational_rank(matrix):
    rows = {}
    for (row, column), value in matrix.items():
        rows.setdefault(row, {})[column] = Fraction(value)
    pivots = {}
    for row in rows.values():
        while row:
            pivot = min(row, key=lambda edges: tuple(sorted(edges)))
            if pivot not in pivots:
                scale = row[pivot]
                pivots[pivot] = {key: value / scale for key, value in row.items()}
                break
            multiplier = row[pivot]
            for key, value in pivots[pivot].items():
                new_value = row.get(key, Fraction(0)) - multiplier * value
                if new_value:
                    row[key] = new_value
                else:
                    row.pop(key, None)
    return len(pivots)


def verify(v):
    a, b, paths = construction(v)
    matrix = coefficients(v, a)
    minor = [[matrix.get((row, col), 0) for _, col in paths] for row, _ in paths]
    identity = all(value == int(i == j) for i, row in enumerate(minor)
                   for j, value in enumerate(row))
    return a, b, paths, matrix, identity, rational_rank(matrix)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-v", type=int, default=6,
                        help="largest vertex count (default: 6; factorial work)")
    args = parser.parse_args()
    if args.max_v < 2:
        parser.error("--max-v must be at least 2")
    print(f"Python {platform.python_version()}; exact sparse Fraction elimination")
    ok = True
    for v in range(2, args.max_v + 1):
        start = time.perf_counter()
        a, b, paths, matrix, identity, rank = verify(v)
        expected = 1 << ((v - 2) // 2)
        passed = identity and rank >= expected
        ok &= passed
        print(f"v={v}; |A|={len(a)}; |B|={len(b)}; "
              f"nonzero entries={len(matrix)}; minor={len(paths)}; "
              f"identity={identity}; exact rank={rank}; expected rank >= {expected}; "
              f"{'PASS' if passed else 'FAIL'}; runtime={time.perf_counter()-start:.3f}s")
    print("Finite checks do not imply a circuit lower bound.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
