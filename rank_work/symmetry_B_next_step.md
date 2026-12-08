# Statement (B) — next-step work, 2026-12-02

## Target (reformulated, proved in prior work)
Show: if ỹ is G=S_{v-2}-invariant and ỹ^T F = 0, then ỹ is supported on
{a*, A_all}, where a* = {(0,j) all j} ∪ {(1,0)}, A_all = all A edges.
Equivalently the type-averaged F-matrix N_F has rank #row-orbits − 2.

## NEW PROVED LEMMAS (this session)

### 1. π-columns in F, exact formula (corrected P1)
Let b_π be the Ham path on 1..v-1, π_1 = 1. Then for every e-row a,
  F[a, b_π] = 1  iff  (π_last,0) ∉ a and for every adjacent pair
  (π_i, π_{i+1}) in π, not both (π_i,0) ∈ a and (0,π_{i+1}) ∈ a.
Verified by brute force at v=5,6,7 (0 bad, 768 / 12288 / 245760 cases).
Proof: the Ham paths in a ∪ b_π are exactly the 2v−2 paths L/W;
L_0 is the e-path with A-part {e}, always present; the other L/W
A-parts are exactly the pairs/singleton above, all non-e.
(An earlier version of this statement with pairs shifted by one
was false: 54/768 bad at v=5.)

For general position p of 1 in π, the same L/W list gives:
F=1 iff (π_{p−1},0) ∈ a, (0,π_1) ∉ a, (π_last,0) ∉ a (with the
endpoint cases p=0, p=v−2 read accordingly), and no adjacent
pair other than the e-pair is contained in a.

### 2. Two-segment b_0 columns — new, exact (v=5,6 verified, 0 bad)
Let Q be an e-path with A-part {(x,0),(0,1)}, B-part b_0 = two
segments: S1: s → … → x, S2: 1 → … → q, covering 1..v−1.
Then for every a,
  F[a, b_0] = 1  iff  (x,0) ∈ a and NOT ((q,0) ∈ a and (0,s) ∈ a).
Proof: a Ham path with B-part ⊆ b_0 has B-part of size v−3 (pair)
or v−2 (singleton); the former must equal b_0, giving exactly
two possibilities — Q itself (e) and the reverse order (non-e,
A-part {(q,0),(0,s)}); singletons cannot fit (|b_0|=v−3).
Needs v ≥ 5 essentially: S2 must contain both 1 and q distinct,
S1 must contain s,x; at v=4 this is impossible, matching the
v=4 failure of Lemma M.
Two orbit types: s,x,q distinct (u=|S1|≥2) and s=x (u=1).
Orbit-averaged coefficients (N_R/|R|, n=v−2, (α,o,i,r) orbit):
  distinct: i/n − (i−1)[(i−2)r + i(o−r)] / [n(n−1)(n−2)]
  s=x:      i/n − r(i−1) / [n(n−1)]
  (α does not occur in either.)

### 3. a* and A_all are zero rows of F — proved in general
- a*: an e-path in a*∪b can only be the starting-at-0 type
  (pair e-paths need an I′-edge, absent in a*); its B-part is a
  1-starting Ham path π, and the non-e path with A-part
  {(1,0),(0,π_2)} ⊆ a* and B-part π minus its first edge is
  then also present. Hence F[a*,b]=0 ∀b.
- A_all: same starting-type argument, and for a pair e-path
  the reverse-order non-e path has A-part in A_all.
  Hence F[A_all,b]=0 ∀b. (Brute at v=5: exactly these two
  rows have F-support 0 over all 4096 b's.)

## NEW TEST RESULTS

### 4. Low-degree saturation at D = 2v−3
Type-averaged N_F, columns grouped by total |b| = t1+t2+t3:
  v=5: rank 0,0,2,7,15,27,38 at D≤0..6  → full 38 at D=6
  v=6: rank 0,0,0,2,7,15,28,47,67,68 at D≤0..9 → full 68 at D=9
  v=7: sampled 3000 random b with |b|≤11 → rank 110/112 (full);
       |b|≤9 → rank 107/112 (not full).
So (B) needs only b with |b| ≤ 2v−3. This is new evidence
beyond v=5,6 and it bounds the classification problem:
b is a base e-path B-part (v−3 or v−2 edges) plus ≤ v extra edges.

### 5. Minimal families give only O(v) equations — descent fails
Orbit-averaged π-matrix: rank v−1 (4 at v=5, 5 at v=6).
π + the two b_0 equations: rank 6 at v=5, 7 at v=6.
#orbits is Θ(n³), so π/b_0 alone are nowhere near enough.

### 6. No orbit-by-orbit descent (exact, mod 1000003)
Left kernel of N_F restricted to |b| ≤ D:
  v=5: kernel dim 38,33,25,13,2 at D=2,3,4,5,6
  v=6: kernel dim 68,63,55,42,23,3,2 at D=3,4,5,6,7,8,9
At every D below saturation, NO orbit is forced to zero
(SVD/mod-p kernel: every orbit coordinate is nonzero in
some kernel vector). The kernel collapses to span{δ_{a*},δ_{A}}
only at the final degree. In particular the k=2v−3 π-result
does not eliminate top orbits first in F: top rows have
F=0 on all π-columns, and are absent from those equations
rather than eliminated by them.
At v=5, D≤5, one kernel vector is simple: 1,−2,1 on
(α=0,i=0,o=1,2,3) — a second finite difference in o.
The remaining kernel vectors at D≤8 (v=6) are dense in
the RREF basis (no simple pattern found); that is a basis
artefact, not a canonical obstruction vector.

## PRECISE OBSTRUCTION (what is still missing)
No proof of (B). What remains is exactly:
prove the type-averaged matrix restricted to |b| ≤ 2v−3
has rank #orbits − 2, i.e. classify all b with |b| ≤ 2v−3
(base path + ≤ v chords) and show their orbit-averaged
equations span the dual space except for δ_{a*}, δ_{A}.
The obstruction is that this must be a *joint* rank argument
for the whole Θ(n³)×Θ(n³) low-degree matrix: no triangular /
leaf / per-orbit / per-k descent exists (see §6), and no
closed form for the N_F entries in (α,o,i,s) was found —
the entries are counts of b's of a given type whose
contained Ham paths include an e-path and no non-e path,
i.e. the path-collection formula again, now for sparse b.
The chord classification (which extra edges complete which
non-e paths, and how the resulting polynomial equations in
(o,i,s) separate orbits) is not completed here.

## DATA INTEGRITY NOTE
orbit_M_v5.npy and typeavg_N_v5.npy on disk have float rank 40,
contradicting the proved rank 38 for the C/N_C orbit matrices;
do not rely on those two .npy files. typeavg_f_v5.txt /
typeavg_f_v6.txt (from typeavg_f.c) do give rank 38 / 68,
and were re-verified here from scratch (F brute force at v=5).

## Status
Proved: §§1–3 above; low-degree saturation (exact v=5,6,
sampled v=7); π+b_0 rank; no-descent (§6).
Open: (B) for all v≥5; (A) non-trivial components;
transfer (b); (H); P≠NP. Lemma M at v=5,6 already proved
independently of (B).
