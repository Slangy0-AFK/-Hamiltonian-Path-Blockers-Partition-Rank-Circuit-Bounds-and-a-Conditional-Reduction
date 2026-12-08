# HAMPATH coefficient-rank work — status as of 2026-12-02

Working notes for the rank programme around `P_e = H_v AND NOT H_{v,¬e}`,
`e = (0,1)`, directed incident-to-vertex-0 partition.
Rank is the coefficient-flattening / subfunction-matrix rank over GF(1000003)
unless another field is stated. `|A| = 2(v-1)`, `|B| = (v-1)(v-2)`.
Real Gram positivity in the structural notes does not itself imply
independence over this finite field. Some finite calculations in the notes
refer to scratch files not archived here; their claimed proofs require
independent verification.

**Nothing here proves P = NP or P ≠ NP. Both are open.**
Fixed-partition rank bounds the number of terms in a decomposition
Σ_i f_i(A)g_i(B). It does not by itself bound general multilinear formulas
or Boolean circuits; products can multiply rank. The arithmetic-to-Boolean
transfer (Theorem (T)) is open.

## Core facts

- `P_U(x) = NOT H_{R_v\U}(x) AND ∧_{i∈U} H_{R_v\(U\{i})}(x)` tests
  restoration of each single vertex, not all proper subsets.
- `C(P_U) ≤ (|U|+1)·C(H_v) + O(|U|+1)`, `C(P_e) ≤ 2·C(H_v) + O(1)`.
- `(H) => C(H_v) ≥ 2^{Ω(v^eps)} infinitely often => NP ⊄ P/poly => P ≠ NP`.
  `(H)` itself is open. Because `P_empty = NOT H_v`, it is equivalent
  to a stretched-exponential H_v lower bound infinitely often, possibly
  with a smaller exponent; not to an arbitrary superpolynomial bound.
- Edge identity `H_v = H_{v,¬e} ∨ P_e` is exact but circular (`C(H_v) ≤ v²·C(H_v)`).
- Vertex identity `H_v = H_{v-1} ∨ P_{0}` is FALSE (fails 7/64 edge-sets at v=3).
- Exact `P_e` ranks: **4, 27, 126, 510 at v=3,4,5,6**.
- [Reproduction and ceiling proof](../README.md#rank-framework): a new
  exact elimination program reaches the ceiling at v=5,6 and exhausts
  the columns at v=4.
- Proved ceiling: `rk_part(P_e) ≤ 2^{2v-3} − 2` for `v ≥ 4`
  (left-kernel vectors y0, y1; at v=5,6 the kernel restricted to e-rows
  is exactly span{y0, y1}).
- Path-collection formula (verified at v=5):
  `c_S(H_v) = Σ over collections C of Ham paths with union(C)=S of (-1)^{|C|+1}`;
  `c_S(P_e)` is that if `e ∈ S`, else 0.

## Lemma M — e-rows with `2 ≤ |a| ≤ 2v−3` independent, for all `v ≥ 5`

Proved in general, `v ≥ 6`:

- `k = 2v−3`, by π-columns (`large_k_pi_columns.md`).
- `k = 2v−4`, mixed rows by the adjacent-transposition lemma (Gram PD);
  diagonal+pure rows by thickened π-columns, endpoints (a)(b) proved,
  statement (c) proved (`thick_closed_form.md`, `thick_endpoints_proof.md`,
  `thick_c_proof.md`, `k2v4_thickened.md`).

Closed by computation, not proved in general:

- `k = 2v−5` pure rows: position rule proved for interior blocks, `v ≥ 9`
  (exactly 6 nonzero patterns); Gram PD for pure-in and pure-out separately,
  all `v ≥ 9`; **joint pure independence proved for all `v ≥ 9`**
  (`k2v5_position_rule_proof.md`, `k2v5_twoswap_proof.md`,
  `joint_pure_proof.md`). Endpoint blocks v=7,8 not covered.
- `k = 2v−5` non-pure rows: π-column closed form verified at v=6
  (rank 60/70, left kernel dim 10); one-swap core-pair no-split lemma
  verified at v=7,8,9; one-swap c determined by local pattern + ends;
  sampled ranks v=7: 135/135, v=8: 194/231, v=9: 200/364
  (`k2v5_nonpure.md`, `k2v5_twoswap.md`). No general proof.

Lemma M for all `v ≥ 5` in general is still open (fails at v=4).

## Symmetry split — statements (A) and (B)

`G = S_{v-2}` permuting vertices 2..v-1. Deficit is entirely in the trivial
component at v=5,6. (B): trivial orbit matrix rank = #row-orbits − 2,
#row-orbits = `2·C(n+3,3)`, `n = v−2`. (B) verified exactly at v=5 (rank 38)
and v=6 (rank 68), sampled at v=7. (B) in general is open; (A) is open.

Proved pieces: line lemmas in general; attainability `K(v) = v−2` for both
lines; chain-bound lemma in general (top-like vectors supported on
`o+i ≥ v−1` vanish when `S_b ≠ ∅`); exact v=7 kernel at k=2 is 16-dimensional
(decomposition ole1 2 + ile1 5 + oige2 8 + global 1). The determinant ansatz
for the top-like space is refuted; the parametric killer family spans only
4/6 Dbar functionals at v=8, so general-v top-killing is not proved.
Correction: the in-line vector is killed at `k = v−3` at v=6, so `K(v) = v−2`
is not minimal per-direction. See `symmetry_B_*.md`.

## Dead angles (do not retry as stated)

- No closed form for `c_S` at `d = 2v+2` in simple statistics
  (`d14_formula_search.md`).
- Triangular pivot route is dead at v=5; vertex-deletion induction fails
  identically (zero submatrix); π-witnesses do not isolate rows.
- Fixed-|b| families for (B) are dimensionally impossible for large v.

## Direction change, 2026-12-02

Work is now aimed at **P = NP**, not P ≠ NP. That needs a polynomial-time
algorithm for an NP-complete problem (e.g. HAMPATH) with proof of correctness
and runtime. Best known is Held–Karp `O(n²·2ⁿ)`. First check: no polynomial
algorithm found — tournaments and DAGs are polynomial only because they
exclude the hard structure; bounded degree stays hard; a 5-vertex
counterexample kills the tested greedy; backtracking and Held–Karp both grow
exponentially as measured. P = NP is still open. The Lemma M / rank work
above is the P ≠ NP direction and is stopped unless directed otherwise.


## Boolean–counting comparison

See [boolean_counting_transfer.md](boolean_counting_transfer.md) for the full statements and proofs. Under the incident-to-0 partition, the counting polynomial has at most v(v−1) potentially nonzero rows, so its coefficient-matrix rank is at most v(v−1) over every field. For a prime p>v!, Fermat's theorem gives H_v=HP_v^(p−1) on Boolean inputs; repeated squaring adds only O(log p) gates to an arithmetic circuit for HP_v.

Keep the objects separate:

- The rank ceiling 2^(2v−3)−2 is for the multilinear representative of P_e, not for H_v.
- The polynomial-rank upper bound is for HP_v under the incident-to-0 partition.
- The rank of ML(H_v) is not determined by these two results.
- The powered circuit need not be multilinear. A general theorem transferring its size to the coefficient rank of the unique multilinear representative remains open.

## What is still open

Lemma M in general, (A), (B), transfer (b) / Theorem (T), (H), and P vs NP.
