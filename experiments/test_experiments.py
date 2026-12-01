"""Independent checks for the exact finite experiments; uses only stdlib."""

import importlib.util
import itertools
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


residuals = load("residuals", "residuals/enumerate.py")
rank = load("rank", "coefficient_rank/verify_rank.py")


def naive_restrict(table, n, i, value):
    result = 0
    for assignment in range(1 << (n - 1)):
        source = (assignment & ((1 << i) - 1)) | (value << i)
        source |= (assignment >> i) << (i + 1)
        result |= ((table >> source) & 1) << assignment
    return result


def naive_count_critical(data, edge, k, critical_edge=None):
    """Direct assignment-by-assignment truth tables; no bit-packing routine."""
    i = data.edges.index(edge)
    table = data.critical(edge if critical_edge is None else critical_edge)
    variables = [j for j in range(data.n) if j != i]
    seen = set()
    for fixed in itertools.combinations(variables, k):
        free = [j for j in range(data.n) if j not in fixed]
        free_i = free.index(i)
        sources = [sum(((assignment >> j) & 1) << pos
                       for j, pos in enumerate(free))
                   for assignment in range(1 << len(free))]
        for values in range(1 << k):
            offset = sum(((values >> j) & 1) << pos for j, pos in enumerate(fixed))
            result = sum(((table >> (offset | source)) & 1) << assignment
                         for assignment, source in enumerate(sources))
            if any(((result >> assignment) ^ (result >> (assignment | (1 << free_i)))) & 1
                   for assignment in range(1 << len(free))
                   if not assignment & (1 << free_i)):
                seen.add(result)
    return len(seen)


class ResidualTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = residuals.TruthTables()

    def test_packing_exhaustive(self):
        for n in range(1, 4):
            for table in range(1 << (1 << n)):
                for i in range(n):
                    for value in (0, 1):
                        self.assertEqual(residuals.compact_restriction(table, n, i, value),
                                         naive_restrict(table, n, i, value))
                    self.assertEqual(residuals.compact_essential(table, n, i),
                                     naive_restrict(table, n, i, 0) !=
                                     naive_restrict(table, n, i, 1))

    def test_definitions_on_all_graphs(self):
        data = self.data
        self.assertEqual((len(data.paths), data.n, data.edges[0]), (24, 12, (0, 1)))
        critical = data.critical((0, 1))
        for graph in range(1 << data.n):
            h = any(graph & path == path for path in data.path_masks)
            without_e = any((graph & ~1) & path == path for path in data.path_masks)
            self.assertEqual((data.hamiltonian >> graph) & 1, h)
            self.assertEqual((critical >> graph) & 1, h and not without_e)
            self.assertEqual((data.slice >> graph) & 1, h and graph.bit_count() == 3)

    def test_complete_table_and_labeled_discrepancy(self):
        self.assertEqual(tuple(self.data.counts((0, 1)).values()), residuals.EXPECTED)
        self.assertEqual(self.data.counts((0, 1), (2, 3), labeled=True),
                         {2: (220, 220, 195), 3: (1298, 1298, 912)})

    def test_maximum_and_independent_enumeration(self):
        results = [self.data.counts(edge, (3,), critical_edge=(0, 1))[3]
                   for edge in self.data.edges]
        maximum = tuple(max(row[i] for row in results) for i in range(3))
        self.assertEqual(maximum, (1298, 1291, 525))
        self.assertEqual(naive_count_critical(self.data, (0, 1), 3), 1291)
        self.assertEqual(naive_count_critical(self.data, (0, 2), 3, (0, 1)), 1120)
        labeled = [self.data.counts(edge, (3,), labeled=True, critical_edge=(0, 1))[3]
                   for edge in self.data.edges]
        self.assertEqual(tuple(max(row[i] for row in labeled) for i in range(3)),
                         (1298, 1298, 912))

    def test_claimed_unate_restriction_counterexample(self):
        data = self.data
        edges = ((0, 1), (2, 3), (1, 2), (0, 2), (2, 1), (1, 3))
        graph = sum(1 << data.edges.index(edge) for edge in edges)
        self.assertEqual((graph >> data.edges.index((3, 0))) & 1, 0)
        self.assertEqual((data.critical((1, 2)) >> graph) & 1, 0)
        self.assertTrue(graph & (1 << data.edges.index((1, 2))))


class RankTests(unittest.TestCase):
    def test_identity_and_exact_rank(self):
        for v, expected_rank in ((2, 1), (3, 1), (4, 3), (5, 3), (6, 9)):
            a, b, paths, matrix, identity, exact_rank = rank.verify(v)
            self.assertEqual(len(a | b), v * (v - 1))
            self.assertFalse(a & b)
            self.assertEqual(len(paths), 1 << ((v - 2) // 2))
            self.assertEqual(sum(matrix.values()), len(tuple(itertools.permutations(range(v)))))
            self.assertTrue(identity)
            self.assertEqual(exact_rank, expected_rank)

    def test_rational_elimination_with_cancellation(self):
        # Rank 2, despite three nonzero rows and nontrivial elimination.
        matrix = {("a", "x"): 2, ("a", "y"): 1,
                  ("b", "x"): 1, ("b", "y"): 1,
                  ("c", "x"): 3, ("c", "y"): 2}
        self.assertEqual(rank.rational_rank(matrix), 2)


if __name__ == "__main__":
    unittest.main()
