# d=2v+2 closed-form search — result: NO closed form in simple statistics; triangular route is dead at v=5

## Setup
- c_S(P_e) = c_S(H_v) if e=(0,1) in S else 0; c from ~/workspace/rank_work/c_v5.npy (exact, mod 1000003, converted to signed).
- d=|S|=2v+2: v=5 -> 12, v=6 -> 14.
- Path-collection formula (verified): c_S(H_v) = sum over collections C of Ham paths with union(C)=S of (-1)^{|C|+1}.

## 1. Exact distribution at v=5, d=12 (all S with e in S, n=75582)
c values: 0: 43839, 1: 11616, -1: 11097, -2: 4392, 2: 1272, -3: 1872, 3: 288,
-4: 864, 4: 144, -8: 72, -5: 18, -7: 72, -9: 18, -6: 18.
Mostly 0 / +-1 / +-2; tail to -9.

## 2. Candidate formulas killed (exact at v=5, sampled at v=6)
Let r = # Ham paths contained in S, r_e = # using e.
- c = f(r): NO. v=5: r=6 gives c in {-1,0,1,2}; r=16 gives {-4,-3,-2,-1,0,1,2}.
- c = f(r_e): NO. v=5: r_e=1 gives c in {-3,-2,-1,0,1}; r_e=4 gives {-8,-6,-5,-4,-3,-2,-1,0,1,2,3,4}.
- c = (-1)^? (r-1) or (r_e-1): NO, same tables.
- c = f(degree sequence, r, r_e, #2-cycles): NO. 553 of 5347 feature groups are mixed.
  Explicit pair, same (deg-seq, r=7, r_e=1, cycles=4), c=1 vs c=0:
  S1 = {(0,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(2,0),(2,1),(2,3),(3,0),(3,1)}
  S2 = {(0,1),(0,2),(0,3),(0,4),(1,0),(1,2),(1,3),(2,1),(2,3),(2,4),(3,0),(3,1)}
  Another pair, same features (r=8, r_e=2), c=-1 vs c=1:
  S1 = {(0,1),(0,2),(0,3),(0,4),(1,0),(1,2),(1,3),(1,4),(2,3),(2,4),(3,0),(3,1)}
  S2 = {(0,1),(0,2),(0,3),(0,4),(1,2),(1,4),(2,0),(2,1),(2,3),(2,4),(3,0),(3,1)}
- c = f(a, N(b)) where N(b) = # Ham paths on vertices 1..4 between each ordered pair using b:
  NO. 8645 of 33876 (a,N) groups are mixed. E.g. a={(0,1),(0,2),(0,3),(0,4),(1,0),(2,0)},
  N(b)=0 (b contains NO Ham path on 1..4), c takes values -1, 0, 1.
  So c depends on b's partial paths, not just its full Ham paths.
- N3 = # disjoint triples of Ham paths covering S: NO. N3=0 for most S, yet c != 0
  (sample of 200 S: N3=0 gave c in {-2,-1,0,1,2}); c comes from overlapping collections of size >=4.
- At v=6, d=14 (sample, r<=16): r=10 gives c=-1 and c=0, e.g.
  c=-1: {(0,1),(0,3),(0,4),(1,3),(1,5),(2,0),(2,3),(2,5),(3,1),(3,2),(3,5),(4,2),(5,1),(5,3)}
  c=0:  {(0,1),(0,2),(1,0),(1,2),(1,4),(1,5),(2,1),(2,5),(3,1),(3,5),(4,1),(4,3),(4,5),(5,4)}
  r_e=1 gives c in {-1,0,1}. Same failures.

## 3. Triangularity is impossible for the d=2v+2 blocks at v=5
A triangular ordering needs a pivot column with exactly one nonzero entry
(the first pivot column has only its diagonal entry nonzero).
- d=12: k=4 block (35x495): column-nonzero distribution starts at 2 (6 cols with 2, none with 0 or 1).
  k=5 block (35x792): starts at 3 (6 cols with 3, none with 0,1,2).
  Hence neither block is triangularizable in any ordering. (Also min row-nnz is 3 and 123.)
- Same obstruction at other full-rank degrees: d=11 k=5 has no column with 1 nonzero
  (dist 0:20, 2:30, ...), k=7 has none with 1 or 2 (min positive 3);
  d=13 k=2 has none with 1 (dist 2:9, 5:3), k=3,4,5 none with 1.
- Greedy single-nonzero-column elimination removes 0/35 rows for k=4,5 at d=12,
  but 7/7, 21/21, 21/21, 7/7, 1/1 for k=2,3,6,7,8. The obstruction is specific to k=4,5.
- Note: per-k full rank at a single d DOES imply Lemma M for that v, because the
  submatrix restricted to total degree d is block-diagonal by k. So the blocks are
  full rank, but not triangularly provable. A general proof of Lemma M must use
  the whole dense matrix, not a single pivot per row.

## 4. A v=5 zero-pattern that does NOT generalise
At v=5, for all S with e in S and |S|>=11: if the intersection of all Ham paths
contained in S is nonempty, then c_S=0 (9031 cases at |S|=11, 1656 at 12, 130 at 13).
At v=6, d=14, this is FALSE: 1 of 340 sampled S with a common edge has c=-1.
Explicit counterexample:
  S = {(0,1),(0,2),(0,3),(0,4),(2,0),(2,1),(2,3),(2,4),(3,0),(3,2),(3,4),(4,5),(5,0),(5,2)}
  common edge (4,5) lies on all 8 Ham paths in S (4 use e), c_S = -1.
So the pattern is a small-case coincidence, not a lemma.

## 5. What remains
- No closed form for c_S at d=2v+2 in terms of r, r_e, degrees, or N(b). The only
  exact formula is the path-collection formula itself, which depends on the full
  incidence structure of the Ham paths in S.
- Lemma M for all v>=5 remains open. The triangular-pivot route via d=2v+2 is
  dead (proved at v=5). Any general proof needs a different argument
  (e.g. a rank argument for the whole dense block, or a different degree/block choice).
- Transfer (b), (H), P!=NP remain open, unchanged.
