# Hamiltonian-Path Blockers: Partition Rank, Circuit Bounds, and a Conditional Reduction

## Main result: a conditional route to P ≠ NP

**Theorem (conditional).** If the hypothesis below is true, then **P ≠ NP**.

Let `H_v` be the Boolean function that is 1 exactly when a directed graph on `v` vertices contains a Hamiltonian path. For a vertex set `U`, define

```
P_U(x) = NOT H_(R_v\U)(x) AND AND_(i in U) H_(R_v\(U\{i}))(x).
```

This tests whether deleting `U` destroys every Hamiltonian path, while restoring any one deleted vertex brings a Hamiltonian path back.

**Open hypothesis (H).** There are constants epsilon,k > 0 and vertex sets `U_v`, with `|U_v| <= v^k`, such that

```
C_Bool(P_(U_v)) >= 2^(v^epsilon)
```

for infinitely many values of `v`.

**Proof of the conditional implication.** Each of the `|U|+1` Hamiltonian-path tests in `P_U` can be implemented using a copy of an `H_v` circuit, with deleted-vertex inputs fixed or padded. Therefore

```
C_Bool(P_U) <= (|U|+1) C_Bool(H_v) + O(|U|+1).
```

Under (H), this gives `C_Bool(H_v) >= 2^(Omega(v^epsilon))` for infinitely many `v`. Thus HAMPATH has no polynomial-size circuit family, so `NP is not a subset of P/poly`. Since `P is a subset of P/poly`, it follows that **P ≠ NP**.

**Status:** The implication above is proved under hypothesis (H); establishing (H) remains the open problem. Because `U = empty set` is allowed and `P_empty = NOT H_v`, (H) is equivalent, up to the exponent, to a stretched-exponential lower bound for HAMPATH itself. The blocker formulation gives a structured way to study that lower-bound question.

**Full definitions, construction details, and proof:** [The Conditional Theorem](THE_CONDITIONAL_THEOREM.md).

## General barrier: representation transfer

**Barrier principle.** A lower bound in one computational representation does
not automatically become a lower bound in another. Such a transfer requires
a separate theorem that connects the representations and accounts for the
cost of conversion.

This matters throughout circuit-complexity research. In this project:

- The coefficient-matrix rank bound for the counting polynomial (HP_v)
  applies to that polynomial and the fixed incident-to-0 partition. The
  multilinear representative of the Boolean function (H_v) requires a separate
  matrix analysis.
- The Fermat-power construction gives an arithmetic circuit whose values
  agree with (H_v) on Boolean inputs. The resulting polynomial need not
  be the unique multilinear representative of (H_v).
- The rank of a communication matrix gives a communication lower bound
  for the chosen partition. Strong unrestricted Boolean-circuit bounds require
  a separate conversion argument.
- Transferring an arithmetic-circuit lower bound to unrestricted Boolean
  circuits requires an explicit conversion theorem.

**What is established here:** these are specific representation gaps in
the proposed transfers, and the cited rank and circuit statements have
the scopes described in the linked proofs.

**Scope of the barrier:** A valid conversion theorem remains a possible
route. The barrier identifies the exact conversion step that must be proved
rather than assumed. The conditional route to P ≠ NP and the separate circuit
lower-bound questions are stated in their respective sections.

See [the Boolean–counting comparison](rank_work/boolean_counting_transfer.md)
and [the obstruction catalog](THE_CONDITIONAL_THEOREM.md#7-the-obstruction-catalog)
for the concrete HAMPATH examples.

---

This repository studies directed Hamiltonian paths, related blocker predicates,
and coefficient-matrix rank. **Neither P ≠ NP nor NP ⊄ P/poly is proved.**
The circuit lower-bound hypothesis below is open.

## Predicates and conditional reduction

Let H_v be the Hamiltonian-path predicate on directed graphs with vertex set
R_v = {0, …, v−1}; let H_{R_v\U} evaluate the induced graph on R_v\U.
For U ⊆ R_v and e = (0,1), define

```
P_U(x) = ¬H_{R_v\U}(x) ∧ ∧_{i∈U} H_{R_v\(U\{i})}(x)
P_e(x) = H_v(x) ∧ ¬H_v(x with e deleted).
```

P_U tests whether deleting U destroys Hamiltonian-path existence and restoring
any *one* vertex restores it. This is not necessarily minimality over all
proper subsets: Hamiltonian-path existence is not monotone under adding
vertices. P_e says that a path exists and every such path uses e; it is the
indicator that {e} is a minimal edge hitting set of the input graph's paths.
For example, with U = {0,1,2} and only arcs 3→i→4 for i ∈ U, P_U = 1,
but the original graph has no Hamiltonian path either, so ∅ also blocks.

For unrestricted Boolean circuits with constants and fan-out,

```
C(P_U) ≤ (|U|+1) C(H_v) + O(|U|+1)
C(P_e) ≤ 2 C(H_v) + O(1).
```

The first overhead is O(|U|) for nonempty U. Set

```
(H): ∃ ε,k > 0, ∃ U_v ⊆ R_v with |U_v| ≤ v^k,
     C(P_{U_v}) ≥ 2^{v^ε} for infinitely many v.
```

Then `(H) ⇒ C(H_v) ≥ 2^{Ω(v^ε)}` infinitely often, so
`HAMPATH ∉ P/poly ⇒ NP ⊄ P/poly ⇒ P ≠ NP`. See
[the conditional theorem](THE_CONDITIONAL_THEOREM.md) for the construction
and proof. This conclusion is **conditional on the open hypothesis (H)**.

The empty set is allowed: P_∅ = ¬H_v. Consequently (H) is equivalent to a
stretched-exponential lower bound for H_v on infinitely many sizes, after
possibly reducing ε. This is stronger than merely asserting an unspecified
superpolynomial circuit lower bound. The condition |U_v| ≤ v^k is automatic
for k = 1.

## Rank framework

Take A to be the 2(v−1) directed arcs incident to 0 and B the remaining
(v−1)(v−2) arcs. Over GF(1000003), form the matrix

```
M[a,b] = c_{a∪b}(P_e),   a ⊆ A, b ⊆ B,
```

where c_S is the multilinear Möbius coefficient. This uses one **fixed partition**; no optimization over partitions is involved.
The coefficient matrix and the truth-table matrix for the same partition
have equal rank, since the Boolean-lattice zeta transforms on A and B are
invertible. The path-collection identity is

```
c_S(H_v) = Σ_{nonempty collections C of Hamiltonian paths, ∪C=S} (−1)^{|C|+1}
c_S(P_e) = c_S(H_v) if e ∈ S, and 0 otherwise.
```

The second identity follows from `P_e = H_v − H_v|_{x_e=0}` on Boolean
inputs. Thus only the 2^{2v−3} rows containing e can be nonzero. Two
independent left-kernel vectors give, for v ≥ 4,

```
rank(M) ≤ 2^{2v−3} − 2.
```

For these vectors, y₀ is 1 on rows containing e and no incoming arc (j,0)
with j ≥ 2; y₁ is 1 on the remaining rows containing e. Other entries
are zero. To see the kernel identities, the sum of rows in y₀ is the
Möbius coefficient, in B, of P_e with all arcs (0,j) and (1,0) present
and all other incoming arcs absent. Any path using e in that graph begins
with 0→1, and replacing that prefix by 1→0 gives a path avoiding e.
Likewise, with all A arcs present, a path `Q → 0 → 1 → S` can be
reordered as `1 → S → 0 → Q`, omitting empty pieces. Thus both restricted
functions vanish, proving y₀ and y₀+y₁ are in the left kernel.

| v | A arcs | B arcs | Rank over GF(1000003) | Ceiling |
|---|---:|---:|---:|---:|
| 3 | 4 | 2 | 4 | 4 (column bound) |
| 4 | 6 | 6 | 27 | 30 |
| 5 | 8 | 12 | 126 | 126 |
| 6 | 10 | 20 | 510 | 510 |

The exact finite computations establish the stated ranks at v = 5,6; equality
for all v ≥ 5 remains open. At v = 5,6 the left kernel on the rows containing e is exactly
span{y₀,y₁}, by the rank and the ceiling. The full left kernel also
contains the coordinate vectors of rows not containing e.

The zeta-transform identity and the standard deterministic log-rank bound
give `D(P_e) ≥ log₂ rank(M)` for this two-party partition. The table gives
finite-size bounds only; an asymptotic Ω(v) communication lower bound
An asymptotic rank lower bound is the next requirement for a linear-in-v
communication bound. A separate theorem must connect matrix rank to unrestricted
Boolean-circuit size; for comparison, `∧ᵢ(xᵢ ∨ yᵢ)` has linear-size circuits and an
exponential truth-table rank across the x/y partition.


## Boolean–counting comparison

The [Boolean–counting comparison note](rank_work/boolean_counting_transfer.md) proves that the counting polynomial has coefficient-matrix rank at most v(v−1) under the incident-to-0 partition, over every field. It also records the Fermat identity H_v = HP_v^(p−1) on Boolean inputs and its O(log p)-gate repeated-squaring overhead. This is a Boolean-domain circuit transfer. The multilinear representative has a separate rank question, and a circuit lower bound requires an explicit transfer argument.

## Structural work and open questions

The [rank-work notes](rank_work/README.md) describe the position rule,
Gram matrices, symmetry reductions, and Lemma M. The interior position-rule
and separate Gram arguments are presented as proofs there; they depend on
finite calculations whose original scripts are not in this repository.
The later [joint pure-row note](rank_work/joint_pure_proof.md) presents a
determinant proof for v ≥ 9, superseding the earlier open status in
[the position-rule note](rank_work/k2v5_position_rule_proof.md). These
structural arguments need independent verification. Gram positivity is established over the reals; independence over GF(1000003)
requires a separate finite-field argument.

Still open in the rank program are the general non-pure case of
[Lemma M](rank_work/k2v5_nonpure.md), the remaining endpoint cases, and an
asymptotic lower bound for this fixed P_e matrix. Such a bound would not
automatically apply to P_U, a different function and matrix. A proposed
transfer that turns a sufficiently strong rank lower bound into a
superpolynomial lower bound for an NP function would also imply
NP ⊄ P/poly; no such transfer is established here.

For a fixed graph, minimal **edge** blockers are minimal transversals of
the clutter of Hamiltonian-path edge sets. Vertex deletion changes the underlying path family, so P_U is a distinct
function from a clutter blocker of edge sets. The operation
Hamiltonian-path problem to one on the remaining vertices.

## Reproduce the finite ranks

From the repository root, with a C11 compiler:

```sh
tmpdir=$(mktemp -d)
cc -std=c11 -O2 -Wall -Wextra -Werror experiments/incident_rank.c -o "$tmpdir/incident_rank"
"$tmpdir/incident_rank" 3
"$tmpdir/incident_rank" 4
"$tmpdir/incident_rank" 5
"$tmpdir/incident_rank" 6
rm "$tmpdir/incident_rank"
rmdir "$tmpdir"
```

The program constructs truth-table columns from all Hamiltonian paths,
then performs exact Gaussian elimination modulo 1000003. For v ≤ 5 it
visits B assignments in order, stopping if the proved ceiling is met;
otherwise it exhausts them. For v = 6 it uses deterministic sampled
columns and stops at the ceiling or after 50,000 samples. Attaining the
ceiling certifies the exact rank; an unsaturated sample is only a lower
bound. The output reports which case occurred.

## Repository guide

- [Conditional reduction and obstruction catalog](THE_CONDITIONAL_THEOREM.md)
- [Rank research notes](rank_work/README.md)
- [Definitions and notation](mathematics/definitions.md)
- [Proof and counterexample drafts](proofs/)
- [Experiments](experiments/)
- [Lean formalization](formalization/lean/)
- [Paper draft](paper/main.tex) — earlier exposition; current theorem status and
  assumptions are documented above

Contributions should distinguish proofs, finite computations, and
conjectures. See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under the
[MIT License](LICENSE).

## Integration with the AI Reliability & Operations Framework

**System role:** Mathematical analysis reference.

Provides documented graph, blocker, rank, and circuit-complexity definitions for mathematical analysis workflows coordinated by the framework.

**Connection contract:** A versioned research-data adapter exposes definitions and proof-status metadata for retrieval and analysis. Research claims retain their documented theorem and hypothesis status.

The central integration guide and module inventory are maintained in the [AI Reliability & Operations Framework](https://github.com/Slangy0-AFK/AI-Reliability-Operations-Framework). Each repository retains its own source, version history, and release process.

**Runtime handoff:** The coordinator consumes versioned mathematical definitions and proof-status metadata through a research-data adapter. The adapter preserves the distinction between proved results and open hypotheses.
