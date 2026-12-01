# Exact finite experiments

These standard-library-only Python experiments are deterministic. They do not
establish asymptotic circuit lower bounds. Vertices are numbered `0,...,v-1`;
edges are ordered lexicographically.

## Run

From the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 experiments/residuals/enumerate.py --labeled
PYTHONDONTWRITEBYTECODE=1 python3 experiments/residuals/enumerate.py --max-all-k --labeled
PYTHONDONTWRITEBYTECODE=1 python3 experiments/coefficient_rank/verify_rank.py --max-v 8
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s experiments -p 'test_*.py'
```

The second command computes all compact and labeled maximum-over-variable
counts; by default only `k=3` is computed. Rank computation enumerates `v!`
paths, so large `--max-v` values
are infeasible. Each script reports the Python version, parameters, results,
expectations, status, and elapsed wall time. Unexpected claimed values cause a
nonzero exit. Runtime depends on hardware and concurrent activity.

## Residual conventions and discrepancy

`H` is the OR of the 24 directed Hamiltonian path monomials, `P_e` is
`H(x) AND NOT H(x with e=0)`, and `f` is `H AND [number of present edges=3]`.
The fixed edge is `e=(0,1)`. For each set of `k` fixed variables excluding
the distinguished variable and each 0/1 assignment, the script tests
essentiality, and deduplicates **exact truth-table integers**, not hashes.
Bit `a` is the function value on assignment integer `a`.

The supplied table is reproduced exactly only under the following **compact**
convention: delete the fixed coordinates, retain the remaining variables in
their original order, and compare the resulting `2^(12-k)`-bit integers.
This identifies functions whose remaining coordinates have different original
names. For example, the residual `x_2` obtained by fixing `x_1` can be
identified with the residual `x_1` obtained by fixing `x_2` if both occupy
the same compact position. The compact count depends on variable ordering.
When maximizing over the distinguished variable, `P_(0,1)` stays fixed; only
the distinguished variable changes.

| k | H | P_(0,1) | f |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 22 | 22 | 22 |
| 2 | 220 | 220 | 169 |
| 3 | 1298 | 1291 | 503 |
| 4 | 4735 | 4506 | 754 |
| 5 | 9038 | 7586 | 638 |
| 6 | 6549 | 4463 | 279 |
| 7 | 1243 | 777 | 85 |
| 8 | 119 | 82 | 29 |
| 9 | 14 | 12 | 12 |
| 10 | 3 | 3 | 5 |
| 11 | 1 | 1 | 2 |

The compact maximum at `k=3` is `(1298,1291,525)`. By contrast, the usual
named-variable residual definition compares functions over the **same
original 12 coordinates**. It yields fixed-edge counts `(1298,1298,912)` at
`k=3`, and the same three maxima at `k=3`; at `k=2` the named fixed-edge
counts are `(220,220,195)`. Thus the supplied table and the named-variable
definition of `Psi_k` cannot both describe the same statistic. `--labeled`
prints the complete named fixed-edge table and the named `Psi_3` maxima;
combine it with `--max-all-k` for named maxima at every `k`. In particular, the compact
`1291` versus `503` comparison is not the claimed named-variable comparison.

For clarity, the following are the computed **standard named-variable
`Psi_k` maxima**, with `P_(0,1)` held fixed throughout:

| k | H | P_(0,1) | f |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 22 | 22 | 22 |
| 2 | 220 | 220 | 195 |
| 3 | 1298 | 1298 | 912 |
| 4 | 4906 | 4882 | 2582 |
| 5 | 11536 | 11134 | 4578 |
| 6 | 14330 | 12990 | 5038 |
| 7 | 7166 | 7897 | 3405 |
| 8 | 1542 | 2630 | 1411 |
| 9 | 198 | 441 | 349 |
| 10 | 18 | 41 | 45 |
| 11 | 1 | 2 | 2 |

These are finite computational results, not independently supplied reference
values. The test suite checks the `k=3` maxima.

The tests also check the claimed simplification of the critical-edge
restriction is false: on path `0->1->2->3` with critical edge `(1,2)`,
fix `(0,1)=(2,3)=1`, and let `(1,2)=(0,2)=(2,1)=(1,3)=1` and `(3,0)=0`.
The alternative path `0->2->1->3` survives deleting `(1,2)`, so `P_e=0`
even though `x_e AND NOT x_(3,0)=1`.

## Coefficient matrix and identity construction

This section concerns the formal polynomial
`HP_v = sum_paths product_edges x_edge`, not the Boolean truth table. Let
`m=floor((v-2)/2)`. Take `s=0`, pairs `(1,2),(3,4),...,(2m-1,2m)`,
and anchor `t=2m+1`; there may be one further vertex after `t`.
Put **both** directed internal edges of every pair in `A`; let `B` contain
all other directed edges.

For each bit vector `I` of length `m`, define a path starting at `s`, visiting
each pair in the order selected by its bit, then visiting `t` and the
remaining vertices in increasing order. `U_I` consists of its `m` internal
pair edges, and `W_I` of its remaining connector edges. The coefficient of
`U_I union W_J` is 1 if `I=J`: it is precisely that path. If `I!=J`, at
any differing pair the connectors in `W_J` enter the first vertex and leave
the second, whereas the internal edge in `U_I` points backwards. This
creates two incoming edges at one vertex and two outgoing edges at the other,
so no directed Hamiltonian path has that edge set and the coefficient is 0.
Thus these rows and columns form an identity of size `2^m`, including the
`m=0` case.

The script constructs the **full coefficient matrix in sparse form** by
enumerating all paths; omitted entries are zero. It checks every identity
entry and computes its rank by sparse Gaussian elimination using Python
`Fraction`, with no floating-point or probabilistic rank calculation.

## Example measured results

On this checkout with Python **3.12.3**:

* `--max-all-k --labeled` reproduced all 12 compact table rows and the
  `k=3` compact and named maxima; wall time **19.365 s**. Other maxima
  have no supplied reference values and are marked `NOT CHECKED`.
* `--max-v 8` gave rational ranks for `v=2,...,8` of
  `1,1,3,3,9,9,27`; all identity checks passed. The reported `v=8`
  iteration took **0.520 s**.
* Seven unit tests passed via discovery in **1.578 s**, including independent
  assignment-by-assignment enumeration, exhaustive small truth-table packing,
  all 4096 four-vertex graphs, the false restriction, the complete table,
  maximum counts, and exact rank checks.

These timings were observed in a shared environment, with the commands run
concurrently. They are illustrative, not performance guarantees.
