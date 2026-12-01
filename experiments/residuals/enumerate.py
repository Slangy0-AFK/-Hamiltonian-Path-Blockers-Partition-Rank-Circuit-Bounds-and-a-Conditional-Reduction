#!/usr/bin/env python3
"""Exact residual enumeration for the directed Hamiltonian path functions."""

import argparse
import functools
import itertools
import platform
import time


EXPECTED = (
    (1, 1, 1), (22, 22, 22), (220, 220, 169), (1298, 1291, 503),
    (4735, 4506, 754), (9038, 7586, 638), (6549, 4463, 279),
    (1243, 777, 85), (119, 82, 29), (14, 12, 12), (3, 3, 5),
    (1, 1, 2),
)


@functools.lru_cache(maxsize=None)
def packing_masks(n, i):
    """Masks for deleting coordinate i from an n-variable truth table."""
    total = 1 << n
    step = 1 << i
    keep = sum(((1 << step) - 1) << pos for pos in range(0, total, 2 * step))
    stages = []
    block = step
    while 2 * block < total:
        low = sum(((1 << block) - 1) << pos
                  for pos in range(0, total, 4 * block))
        stages.append((low, low << (2 * block), block))
        block *= 2
    return keep, stages


def compact_restriction(table, n, i, value):
    keep, stages = packing_masks(n, i)
    table = (table >> ((1 << i) if value else 0)) & keep
    for low, high, shift in stages:
        table = (table & low) | ((table & high) >> shift)
    return table


def compact_essential(table, n, i):
    keep, _ = packing_masks(n, i)
    return bool((table ^ (table >> (1 << i))) & keep)


class TruthTables:
    """Truth-table bit a is the function value on assignment integer a."""

    def __init__(self, vertices=4):
        if vertices < 2:
            raise ValueError("at least two vertices are required")
        self.vertices = vertices
        self.edges = tuple((i, j) for i in range(vertices)
                           for j in range(vertices) if i != j)
        self.n = len(self.edges)
        self.paths = tuple(itertools.permutations(range(vertices)))
        self.path_masks = tuple(sum(1 << self.edges.index(e)
                                    for e in zip(p, p[1:]))
                                for p in self.paths)
        self.bits = 1 << self.n
        self.full = (1 << self.bits) - 1
        self.high = tuple(sum(1 << a for a in range(self.bits) if a & (1 << i))
                          for i in range(self.n))
        self.low = tuple(self.full ^ m for m in self.high)
        self.hamiltonian = sum(1 << a for a in range(self.bits)
                               if any(a & p == p for p in self.path_masks))
        self.slice = sum(1 << p for p in self.path_masks)

    def restrict(self, table, i, value):
        shift = 1 << i
        if value:
            part = table & self.high[i]
            return part | (part >> shift)
        part = table & self.low[i]
        return part | (part << shift)

    def essential(self, table, i):
        return bool((table ^ (table >> (1 << i))) & self.low[i])

    def critical(self, edge):
        i = self.edges.index(edge)
        return self.hamiltonian & (self.full ^ self.restrict(self.hamiltonian, i, 0))

    def counts(self, distinguished, ks=None, labeled=False, critical_edge=None):
        """Return (H, P_e, slice) counts; critical_edge defaults to distinguished."""
        i = self.edges.index(distinguished)
        if critical_edge is None:
            critical_edge = distinguished
        targets = set(range(self.n) if ks is None else ks)
        if any(k < 0 or k >= self.n for k in targets):
            raise ValueError("k must be between 0 and n-1")
        seen = {k: (set(), set(), set()) for k in targets}
        variables = tuple(j for j in range(self.n) if j != i)

        def walk(start, depth, tables, current_i):
            if depth in seen:
                for values, table in zip(seen[depth], tables):
                    essential = (self.essential(table, i) if labeled else
                                 compact_essential(table, self.n - depth, current_i))
                    if essential:
                        values.add(table)
            if depth == max(targets, default=0):
                return
            for position in range(start, len(variables)):
                j = variables[position]
                for value in (0, 1):
                    if labeled:
                        restricted = tuple(self.restrict(table, j, value) for table in tables)
                    else:
                        restricted = tuple(compact_restriction(table, self.n - depth,
                                                               j - depth, value)
                                           for table in tables)
                    walk(position + 1, depth + 1,
                         restricted, current_i - int(j < i))

        if targets:
            walk(0, 0, (self.hamiltonian, self.critical(critical_edge), self.slice), i)
        return {k: tuple(map(len, seen[k])) for k in sorted(targets)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-all-k", action="store_true",
                        help="compute maximum over edges for every k (slower)")
    parser.add_argument("--labeled", action="store_true",
                        help="also report labeled-variable semantics for fixed edge")
    args = parser.parse_args()
    start = time.perf_counter()
    data = TruthTables()
    fixed = data.counts((0, 1))
    print(f"Python {platform.python_version()}, v=4, variables={data.n}, "
          f"paths={len(data.paths)}, fixed edge=(0, 1)")
    print("k  H4  P_e  f4  expected  status")
    ok = True
    for k, expected in enumerate(EXPECTED):
        actual = fixed[k]
        passed = actual == expected
        ok &= passed
        print(f"{k:2} {actual[0]:4} {actual[1]:4} {actual[2]:4} "
              f"{expected!s:18} {'PASS' if passed else 'FAIL'}")
    ks = range(data.n) if args.max_all_k else (3,)
    results = [data.counts(edge, ks, critical_edge=(0, 1)) for edge in data.edges]
    for k in ks:
        maximum = tuple(max(result[k][j] for result in results) for j in range(3))
        expected = (1298, 1291, 525) if k == 3 else None
        passed = expected is None or maximum == expected
        ok &= passed
        status = "NOT CHECKED" if expected is None else ("PASS" if passed else "FAIL")
        print(f"maximum k={k}: {maximum}; expected={expected}; {status}")
    if args.labeled:
        print("Labeled residuals (same original input variables):")
        for k, values in data.counts((0, 1), labeled=True).items():
            print(f"k={k}: {values}")
        labeled_results = [data.counts(edge, ks, labeled=True, critical_edge=(0, 1))
                           for edge in data.edges]
        for k in ks:
            maximum = tuple(max(result[k][j] for result in labeled_results)
                            for j in range(3))
            expected = (1298, 1298, 912) if k == 3 else None
            passed = expected is None or maximum == expected
            ok &= passed
            status = "NOT CHECKED" if expected is None else ("PASS" if passed else "FAIL")
            print(f"labeled maximum k={k}: {maximum}; expected={expected}; {status}")
    print(f"Exact truth-table integers; runtime={time.perf_counter()-start:.3f}s")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
