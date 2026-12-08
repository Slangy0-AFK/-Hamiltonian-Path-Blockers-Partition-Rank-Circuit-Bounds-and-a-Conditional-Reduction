# Statement (B) of the symmetry split — report

## Statement
(B): the trivial (G=S_{v-2}) orbit matrix has rank exactly #row-orbits − 2,
kernel spanned by y0, y1. #row-orbits = 2·C(n+3,3), n=v−2.
Row orbit invariants are (α, o, i, s) = (1[(1,0)∈a], |O|, |I|, |O∩I|),
with the feasibility constraint o+i−s ≤ n (this constraint was missed in
one early enumeration, which gave 60 instead of 40 orbits at v=5).

## What is PROVED (in this work)
1. **Orbit matrix at v=5, exact.** Built from c_v5.npy: 40×752, rank 38,
   left kernel exactly span{|R|·y0, |R|·y1}. File: orbit_M_v5.npy.
   (The |R| factor is because the orbit entry sums over b∈Q with a
   representative row; a G-invariant y lifts to z_R = |R|·y_R.)
2. **Per-k orbit blocks are full rank at v=5** (all columns): for each
   |a|=k, the orbit rows of that size are independent. Hence any
   G-invariant kernel vector must mix k's — exactly what y0,y1 do.
   At total degree d=11,12,13 the per-k block ranks sum to 39/40,
   the single deficit being the k=1 row (a={e}); no single d gives 40.
3. **Support lemma (proved by construction).** For a row a, let U_a be
   the B-edges lying on some Ham path whose A-part ⊆ a. Then
   c_{a∪b} ≠ 0 only if b ⊆ U_a. Computed at v=5,6: U_a = B for every
   row orbit except two:
   - a={e}: U_a = B ∖ {(j,1): j≥2}, |U_a| = (v−2)² (9 at v=5, 16 at v=6).
   - a={e,(j0,0)} (α=0,o=0,i=1): U_a = B ∖ {(j0,1)}.
   Proof sketch: an edge (j,1) needs 0 placed after 1 (needs an I-edge
   ≠ j) or before j (needs an O-edge); a={e} has neither, a={e,(j0,0)}
   has only the first for j≠j0. All other B-edges are usable via e
   (0 at the start) or via any extra A-edge. Consequence: the a={e}
   row has c_{ {e}∪b } = 0 for |b| > (v−2)² — verified by exact DP
   over B-masks at v=6 (nonzero up to |b|=16, zero at ≥17; at v=5
   nonzero up to 9, zero at ≥10).
4. **Type-averaging loses nothing (v=5,6).** Averaging c over b of a
   given B-type (t1,t2,t3) = (#(1→j), #(j→1), #(j→k)) gives N_C:
   40×112 at v=5, rank 38, kernel exactly |R|·y0,|R|·y1.
   The same for the subfunction matrix N_F (rank(N_F)=rank(N_C) by
   unitriangular type-averaged zeta matrices — verified numerically
   at v=5): rank 38 at v=5, **rank 68 at v=6** (70 rows, 325 types),
   computed in C by enumerating all 2^20 B-sets. Files:
   typeavg_f.c, typeavg_f_v5.txt, typeavg_f_v6.txt, typeavg_N_v5.npy.
   This is an independent exact verification of (B) at v=6 (previously
   only via a 10000-column sample).
5. **Möbius transforms of the kernel — proved closed form.**
   Let ỹ be the Möbius transform of y over the A-lattice,
   ỹ[a] = Σ_{a'⊇a} (−1)^{|a'|−|a|} y[a']. Then
   - ỹ0[a] = 1 iff a = a* := {(0,j): all j} ∪ {(1,0)} (orbit
     (1,n,0,0)), else 0. Proof: supersets of a with I=∅ form a
     Boolean cube of size 2^{#addable O/α edges}; the alternating sum
     is 0 unless no edge can be added, i.e. O=N, α=1, I=∅.
   - ỹ1[a] = [a = A] − [a = a*], i.e. +1 on orbit (1,n,n,n), −1 on
     (1,n,0,0), else 0. Proof: ỹ1 = (total alternating sum over all
     supersets) − ỹ0, and the total sum is 1 iff a=A else 0.
   Verified numerically: ỹ0, ỹ1 are in the left kernel of N_F at
   v=5 and v=6, and the kernel there is 2-dimensional.
   **Corollary (reformulation of (B)):** (B) is equivalent to:
   the only G-invariant ỹ with ỹ^T F = 0 are those supported on
   the two orbits {a*, A}. That is a cleaner target than the
   original statement.

## What is NOT proved — the precise obstruction
- No general proof of (B) for all v≥5. The remaining gap is exactly:
  prove the type-averaged F-matrix N_F (O(n³) rows × O(n³) types)
  has rank #orbits−2, i.e. prove that a G-invariant ỹ with
  ỹ^T F = 0 is supported on {a*, A}. Its entries are averages of
  the Boolean function P_e(a∪b) over random b of given type; no
  closed form for those entries in terms of (α,o,i,s,t1,t2,t3) was
  found. Inclusion–exclusion over the Ham paths in a∪b is the
  obstruction: it is the path-collection formula again, with no
  simplification for the averaged case.
- Routes that are DEAD (with the exact failing point):
  * Triangular pivots in the d=2v+2 blocks: dead at v=5 (no column
    with 1 nonzero in the k=4,5 blocks); see d14_formula_search.md.
  * Closed form for c_S at d=2v+2 in (r, r_e, degree seq, N(b)):
    dead (explicit same-feature pairs with different c).
  * Insertion-path (pathlike) column orbits alone: rank 13/40 at
    v=5, for both C and F orbit matrices (orbit_MF_v5.npy).
  * Fixed-|b| or fixed-|D| column families: only O(1) column orbits
    as n grows, while #row-orbits is Θ(n³) — dimensionally
    impossible for large v. (At v=5, |b|≤6 already gives rank 38;
    this is a small-n coincidence.)
  * Support restriction U_a: only the two orbits above are
    restricted; too weak to give triangularity.
  * v=4 is a genuine counterexample to Lemma M (deficit 3 in the
    trivial component, deficit 2 in the sign component), so any
    proof of (B) must use v≥5 essentially — e.g. it must use that
    n≥3, so that two distinct I-edges / O-edges exist (the U_a
    argument above already needs |I|≥2 or |O|≥1 to make (j,1) usable).

## What remains open
(B) for all v≥5 (general proof); (A) non-trivial components;
transfer (b); (H); P≠NP. Lemma M at v=5,6 is already proved by the
rank=510/126 + kernel argument and does not need (B).
