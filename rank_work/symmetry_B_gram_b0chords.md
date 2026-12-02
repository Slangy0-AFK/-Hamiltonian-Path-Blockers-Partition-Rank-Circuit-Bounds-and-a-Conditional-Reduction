# Statement (B) via a Gram-matrix / joint rank argument — b0+chord family

## Result: NO PROOF. New strongest family found, with a precise narrowed obstruction.

(B) remains open for all v>=5. This session found the strongest column
family yet for (B) — two-segment (b0) columns plus chords — which closes
(B) exactly at v=6 and sampled at v=7, and showed its Gram matrix has a
closed-form structure (depends only on overlap invariants) with kernel
exactly span{delta_{a*}, delta_{A_all}} at v=6. The Gram positive-definiteness
proof from that structure is NOT done. Proved / tested / open are kept
separate. No proof is fabricated.

## Setup (as in the task)
v vertices, directed HAMPATH, P_e = H_v AND NOT H_{v,neg e}, e=(0,1).
A = edges incident to 0, B = other edges, F[a,b]=P_e(a union b).
G=S_{v-2} permutes 2..v-1. Row orbit invariants (alpha,o,i,s).
(B): trivial orbit matrix rank = #row-orbits - 2 = 2*C(n+3,3) - 2, n=v-2.
a* = {(0,j) all j} union {(1,0)} is orbit (1,n,0,0);
A_all = all A edges is orbit (1,n,n,n). Both are zero rows of F (proved
in prior work). The F-kernel vectors are delta_{a*} and delta_{A_all}
(single orbits) — NOT the C-kernel vectors y0,y1. (An earlier draft of
this session tested the wrong span; the delta test below is the correct one.)

## 1. NEW: the b0+chord column family (tested, v=5,6,7)

A b0 column is the B-part of an e-path with A-part {(x,0),(0,1)}:
two vertex-disjoint directed paths covering vertices 1..v-1, S1: s->...->x,
S2: 1->...->q. A b0+kc column is a b0 plus k extra B-edges (chords).
Orbit-averaged rank (target = #orbits - 2):

  v=5 (exact, all columns):
    b0 alone            4/40      (target 38)
    b0+1 chord          24/40
    b0+2 chords         37/40   (including b0 itself; exactly-2-chords alone: 36)
    pi + b0 + chords    38/40   FULL (pi+chords alone: 20; b0+chords alone: 37)
  v=6 (exact, all columns):
    pi+chords (k<=3)    34/70
    b0 alone             4/70
    b0+1 chord          31/70
    b0+2 chords         64/70
    b0+3 chords         67/70
    b0+4 chords         68/70   FULL, alone (103922 columns, |b|=7)
    seg3+2c / +3c       24 / 60 (not needed)
  v=7 (sampled, 1500 random columns per k):
    b0+2c 94, b0+3c 107, b0+4c 109, b0+5c 110/112 FULL (target 110),
    b0+6c 109. Cumulative over k: 110.

Chords needed k(v): v=5: 2 (plus pi), v=6: 4, v=7: 5 (sampled).
Total |b| = (v-3)+k is 4, 7, 9 at v=5,6,7 (roughly 2v-5, no proved formula).
No single |b| closes (B): at v=5, all |b|=4 gives 34, |b|=5 gives 32,
|b|=6 gives 26 — the b0 structure, not the size, is what matters.

## 2. PROVED (by computation): Gram kernel at v=6 is exactly the two deltas

For the b0+4c orbit count matrix O (70 x 103922) at v=6, Gram G = O O^T:
smallest eigenvalues -1.6e-10, 0, 3.44, 8.14. The two zero eigenvectors
lie in span{delta_{a*}, delta_{A_all}} with residual 0.0000 (exact to
float precision). The a* and A_all rows of O are identically zero.
So at v=6 this family is a genuine Gram witness for (B): G is positive
definite on the complement of the two known kernel directions.
At v=5, b0+<=2c has a 3-dimensional kernel (one extra direction beyond
the deltas) — b0 alone does NOT close v=5; the pi columns kill the extra
direction. At v=6, b0+2c has a 4-dimensional kernel.

## 3. PROVED (by computation): raw Gram depends only on overlap invariants

For b0+2c at v=5, the raw Gram G_{a,a'} = sum_b F[a,b] F[a',b] over
individual a-rows is constant on all 3264 classes determined by
(alpha, alpha', |O|, |I|, s, |O'|, |I'|, s', |O cap O'|, |I cap I'|,
|O cap I'|, |I cap O'|) — within-group spread exactly 0.
Dropping alpha from the key breaks this (only 116/816 coarse groups
constant). This is the same kind of closed-form structure that made
the adjacent-transposition Gram provable in the k=2v-4 case (there
G depended only on compatibility). It is a concrete foothold for a
Gram proof of (B), but the tensor decomposition / positivity argument
for this Gram is NOT done (see §5).

## 4. Structure of F on b0+chord columns (tested)

For a b0+chord column b, the Ham paths in a union b have A-parts of a
restricted form (checked at v=5,6,7):
- e-paths: pair {(x,0),(0,1)} for x in a set X_e, plus possibly the
  singleton {e}.
- non-e paths: pair {(x,0),(0,y)} for (x,y) in a pair-set P_n (up to
  16 pairs at v=6, k=4), plus singleton {(x,0)} or {(0,y)}.
Hence F[a,b]=1 iff (singleton e-path or I(a) hits X_e) AND NOT
(singleton non-e present or (I(a) x O(a)) hits P_n).
Simple subfamilies are WEAK (v=6, b0+4c columns):
  |P_n| <= 2: rank 22; single y: rank 15; singleton e-path: rank 30.
The power is joint: P_n varies over many pairs/y's as chords vary.
Chord derivatives are large: adding one chord to a b0 at v=5 changes
F on up to 75 rows / 34 orbits (72/288 chord additions change nothing).
No leaf descent in the chord direction.

## 5. Re-checked dead routes (with a bug fix)

- M (containment) matrix: an earlier computation in this session gave
  5353 orbit-inconsistent S_u entries; that was a bug in MY python
  B-edge list (B edges were not in E order: (3,1) was listed before
  (2,3)). After fixing B to E order
  [(1,2),(1,3),(1,4),(2,1),(2,3),(2,4),(3,1),(3,2),(3,4),(4,1),(4,2),(4,3)],
  S_u is orbit-invariant (0 bad entries), S rank 38, M rank 38,
  M is dense (8-96 nonzero u per X-orbit, min |u| 2-4, no unique pivot).
  The containment / triangular route stays dead, as in prior work.
- pi+chord family alone: rank 17-20 at v=5, 34 at v=6 — too weak.
- Leaf elimination in S: fails at first step (prior work, unchanged).

## 6. PRECISE OBSTRUCTION (what is still missing)

No proof of (B). The gap is now narrowed to exactly this:
prove, for all v>=5, that the b0+chord orbit matrix (equivalently its
Gram matrix) has rank #orbits - 2 — i.e. that the Gram in §3 is
positive definite on the complement of span{delta_{a*}, delta_{A_all}}.
What is missing for that:
(a) a closed form for the Gram entries as a function of the overlap
    invariants (§3, proved as a function at v=5 for b0+2c, not proved
    in general), or a direct proof that the b0+chord equations span
    the dual space except the two deltas;
(b) a formula for how many chords k(v) are needed (2 at v=5 with pi,
    4 at v=6, 5 sampled at v=7) — in particular a proof must explain
    why b0+2c has an extra kernel direction at v=5 and v=6 but
    b0+4c does not at v=6;
(c) the F formula of §4 in general v (the pair-set P_n description
    for b0+chords, with chords classified by their endpoints relative
    to the two segments).
Until (a)-(c) are proved, §§1-3 are evidence, not a proof.

## What remains open
(B) for all v>=5 (general proof); (A) non-trivial components;
transfer (b); (H); P!=NP. Lemma M at v=5,6 is already proved
independently of (B) and is not affected. (B) is verified exactly at
v=5 (rank 38) and v=6 (rank 68), sampled at v=7 (rank 110/112);
there is no counterexample.

## Files / data
- ~/workspace/rank_work/symmetry_B_lowdegree_obstruction.md (prior work,
  read first; its §§1-5 still stand)
- /tmp/bwork/F_v5.bin (F at v=5, verified against direct brute force
  and G-equivariance after the B-order fix)
- /tmp/bwork/b0_v6_k{0,1,2,3,4}.bin, fam_v6_k{0,1,2,3}.bin,
  seg3_v6_k{2,3}.bin, b0samp_v7_k{2,3,4,5,6}_s0.bin (F bitsets)
- /tmp/bwork/S_v5.npy, /tmp/bwork/M_v5.npy (S and containment M at v=5,
  corrected B order; S rank 38, M rank 38)
- Do NOT use orbit_M_v5.npy / typeavg_N_v5.npy (float rank 40,
  contradicts proved 38).
