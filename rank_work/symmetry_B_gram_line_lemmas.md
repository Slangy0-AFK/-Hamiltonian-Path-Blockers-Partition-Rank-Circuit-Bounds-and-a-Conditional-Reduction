# Statement (B) via b0+chord Gram — line lemmas, exact kernel decomposition, and the remaining obstruction

## Result: NO PROOF of (B). Two line lemmas proved in general, exact kernel
## decomposition at v=5,6 for b0+2c, and a narrowed obstruction.

(B) remains open for all v>=5. This session proved two lemmas about the
b0+chord orbit matrix (the out-line and in-line binomial-transform
lemmas), computed the exact rational kernel of the b0+2c orbit matrix at
v=5 and v=6, and characterised exactly which columns kill each extra
kernel direction. The Gram positive-definiteness proof is still not done.
Proved / tested / open are kept separate. No proof is fabricated.

## Setup
v vertices, directed HAMPATH, P_e = H_v AND NOT H_{v,neg e}, e=(0,1).
A = edges incident to 0, B = other edges, F[a,b]=P_e(a union b).
G=S_{v-2} permutes 2..v-1. Row orbit invariants (alpha,o,i,s), n=v-2.
O[R,b] = sum_{a in R} F[a,b] is the orbit matrix (rows = orbits).
A G-invariant tilde-y is in the left kernel of O iff tilde-y^T O = 0.
(B) is: the only such tilde-y are supported on {a*, A_all}, where
a* = orbit (1,n,0,0), A_all = orbit (1,n,n,n) (both zero rows of F).

For a b0+chord column b, let
- S_b = starts of Ham paths on vertices 1..v-1 whose B-part is contained in b,
- E_b = ends of such paths,
- X_e = {x : b contains an e-pair path with A-part {(x,0),(0,1)}},
- P_n, singletons as in symmetry_B_gram_b0chords.md section 4.

## 1. PROVED IN GENERAL: out-line lemma

Let tilde-y be supported on the out-only line, orbits (0,o,0,0), o=1..n,
with values y_o. Then for every b0+chord column b,
  (tilde-y^T O)_b = [1 in S_b] * sum_{o>=1} y_o * C(n - |S_b| + 1, o).
Proof. For a with I=empty, alpha=0: pair Ham paths in a union b have
A-part {(x,0),(0,1)} (e) or {(x,0),(0,y)} (non-e), both needing an
I-edge, so none occur. Singleton paths have A-part {e}, {(x,0)} or
{(0,y)}; only {e} and {(0,y)} are possible. Hence F[a,b]=1 iff b
contains a Ham path on 1..v-1 starting at 1 (i.e. 1 in S_b) and no such
path starting at y in O(a) (i.e. O(a) cap (S_b \ {1}) = empty).
For fixed b with 1 in S_b, the number of a in orbit (0,o,0,0) with
F=1 is the number of o-subsets O of {2..v-1} disjoint from the fixed
set S_b \ {1} of size |S_b|-1, i.e. C(n-|S_b|+1, o). If 1 not in S_b,
the count is 0. Summing over o gives the formula. QED

Corollary (binomial transform). Let w_o = (-1)^{o+1} * o. Then
  sum_o w_o * C(m, o) = 0 for m != 1, = 1 for m = 1
(for m>=0; sum is m*(1-1)^{m-1} since o*C(m,o)=m*C(m-1,o-1)).
Hence the out-line vector y_o = (-1)^{o+1} * o (in orbit coordinates)
satisfies tilde-y^T O = 0 for a family of columns iff NO column in the
family has |S_b| = n with 1 in S_b (m = n-|S_b|+1 = 1 is the only
non-vanishing case). More generally, for the out-line the equations
are the binomial transforms at the attained values m = n-|S_b|+1
(1 in S_b); the vectors (C(m,1),...,C(m,n)) for distinct m>=1 are
linearly independent, so the out-line kernel dimension is
n - #{distinct m>=1 attained}.

Verified exactly (integer arithmetic, y^T O = 0 / !=0):
- v=5, b0+2c: out vector (1,-2,3) [i.e. (-1)^{o+1}o] is in the kernel;
  it is killed at k=3, by exactly the 24 columns with |S_b|=3.
- v=6, b0+2c: out-line kernel is 2-dimensional (attained m in {3,4},
  from |S_b| in {1,2,5}); the full out vector is in it. At k=3 the
  out-line kernel is 1-dimensional (m=2 attained, |S_b|=3 occurs);
  at k=4 it is 0 (|S_b|=4 occurs, 360 columns).
- v=7, sampled b0+5c (3000 cols): out vector still in the kernel of
  the sample; |S_b| values in the sample are {0,1,2,3,4,6}, never 5.
  |S_b|=5 does occur at k=5 (random search: 3 hits in 6796 tries,
  rate ~0.04%), so the sample simply missed the killing columns.

## 2. PROVED IN GENERAL: in-line lemma

Let a have O empty. Then, with E' = E_b \ {1} and u = |E' union X_e|:
  alpha=0: F[a,b]=1 iff (1 in S_b or I(a) hits X_e) and I(a) cap E_b = empty.
  alpha=1: F[a,b]=1 iff the same and 1 not in E_b.
Proof (alpha=0, verified 0 bad in 1,288,192 (a,b) checks at v=6, k=3,
and 0 bad at v=5,6, k=2). Pair non-e paths need an O-edge, absent.
Pair e-paths need (x,0) in a, i.e. x in I. Singleton e-path needs a
Ham path on 1..v-1 starting at 1. Singleton non-e paths have A-part
{(x,0)} (needs x in I, x an end of a Ham path on 1..v-1) or {(0,y)}
(needs y in O, absent). This gives the formula.
(alpha=1) The only extra path is the singleton non-e path with
A-part {(1,0)}: a Ham path on 1..v-1 ending at 1, i.e. 1 in E_b.
A pair e-path with A-part {(1,0),(0,1)} would repeat vertex 1, and a
pair non-e path with x=1 needs (0,y) in a, absent. Hence the extra
factor [1 not in E_b]. (An earlier version of this session omitted
this factor and had 336 bad cases at v=5, k=2; with it, 0 bad.)

Corollary (binomial transform). For the combined vector
  y(alpha,0,i,0) = (1-2*alpha) * (-1)^{i+1} * i,
the product with a column is (cnt_0 - cnt_1) where cnt_alpha is the
alpha-orbit count; cnt_1 = cnt_0 if 1 not in E_b, else 0. Hence the
product is nonzero only if 1 in E_b, and then it equals
  [1 in S_b] * f(n-|E'|) + [1 not in S_b] * (f(n-|E'|) - f(n-u)),
where f(m) = sum_i (-1)^{i+1} i C(m,i) = 1 if m=1 else 0.
So this vector is killed exactly by columns with 1 in E_b and
(n - |E' union X_e| = 1, or [1 in S_b and n-|E'| = 1]).
Verified exactly: v=5 k=2: killed by 12 columns, all with
(e',u,s,t)=(0,2,0,1); v=6 k=2: killed by 0 columns (vector in kernel);
v=6 k=3: killed by 240 columns, parameters (0,3,0,1) and (1,3,0,1);
v=6 k=4: killed by 2124 columns.

## 3. EXACT RATIONAL KERNEL of b0+2c (mod-p RREF + rational reconstruction)

v=5, k=2 (rank 36/40, kernel dim 4):
  - out-line: (0,1,0,0)=1/3, (0,2,0,0)=-2/3, (0,3,0,0)=1
    (i.e. (-1)^{o+1} o / 3)
  - delta (1,3,0,0) = a*
  - delta (1,3,2,2) — this orbit's row is identically zero on b0+2c
    (a zero row of this subfamily only; it is killed by pi columns,
    and at k=3 the zero rows are (1,3,0,0),(1,3,1,1),(1,3,2,2),(1,3,3,3))
  - delta (1,3,3,3) = A_all

v=6, k=2 (rank 64/70, kernel dim 6):
  - out-line, 2-dim, basis (1,-4/3,1,0) and (1/2,-1/2,0,1) on o=1..4;
    their span contains the full out vector (1/4,-1/2,3/4,-1).
  - in-line: (1-2*alpha)*(-1)^{i+1} i/4 on (alpha,0,i,0), i=1..4.
  - top vector: (1-2*alpha) * g(o,i,s) with g independent of s,
    values (x3): (2,3,*)=+1, (2,4,2)=-3, (3,2,*)=-1, (3,4,3)=+3,
    (4,2,2)=+3, (4,3,3)=-3, where * means both feasible s values
    occur with the same coefficient. g is antisymmetric in (o,i).
  - delta (1,4,0,0) = a*, delta (1,4,4,4) = A_all.
  At k=3 (rank 67/70, kernel dim 3): only deltas + full out vector
  survive (in-line killed by 240 cols, top killed by 1368 cols).
  At k=4 (rank 68/70): only the two deltas survive.

Leaf peeling on the b0+chord orbit matrix: the only support-1
columns are on orbit (0,0,0,0) (a={e}): 54 at v=5 k=2, 384 at v=6
k=2, 13320 at v=6 k=4. Peeling stops after that one orbit. So leaf
elimination does NOT prove (B) for this family either; the line
lemmas above are the replacement.

## 4. k(v): attainability of |S_b| = n — NEW CAUTION

The out-line is killed iff a column with |S_b| = n and 1 in S_b
occurs. Attained first at:
  v=5: k=3 (24 cols)   v=6: k=4 (360 cols)
  v=7: k=5 (random search: 3 in 6796 tries, rate ~4e-4)
  v=8: k=6 NOT found in 20000 random tries; k=7 found (2 in 1799).
So k(v) is not simply v-2: at v=8 it is at least 7 by sampling, and
k=6 is either impossible or rarer than 5e-5. The killing columns are
a tiny fraction of the family, and no general construction of a
b0+chord column with |S_b| = n is known. A greedy/union heuristic
that claims 1 chord suffices is WRONG: the union of Ham paths
starting at all y != x can itself contain a path starting at x
(e.g. closing the two segments into a cycle gives |S_b| = v-1, not
n), so attainability needs a construction that also excludes a
path starting at the missing vertex. This is an open combinatorial
sub-problem, not a proved step.

## 5. PRECISE OBSTRUCTION (what is still missing for (B) via this route)

No proof of (B). The gap is now narrowed to exactly these three items:
(a) Attainability: prove, for K = K(v) (conjectured to exist, with
    K(5)=3, K(6)=4, K(7)=5, K(8)>=7 by sampling), that the b0+chord
    family with k <= K attains |S_b| = n (killing the out-line),
    attains the in-line critical parameters of section 2 (killing
    the in-line), and attains the analogous critical parameters for
    the top vector. No general construction is known.
(b) Spanning / top vector: prove that every left-kernel vector of
    the b0+chord orbit matrix is a combination of line vectors
    (sections 1-2), top vectors (section 3), and the two deltas.
    The top vector at v=6 is the only non-line extra direction seen
    at v=5,6, but there is no proof that no other non-line direction
    appears at larger v, and no characterisation of which columns
    kill the top vector (its killing condition in terms of
    (X_e, P_n, S_b, E_b) is not derived here).
(c) Gram: the closed form for Gram entries as a function of overlap
    invariants (proved at v=5 for b0+2c in prior work) is still not
    proved in general, and Gram positive-definiteness on the
    complement of span{delta_{a*}, delta_{A_all}} is not proved.
    Sections 1-2 prove the corresponding statements for the two
    line subspaces only.

## What remains open
(B) for all v>=5 (general proof); (A) non-trivial components;
transfer (b); (H); P!=NP. Lemma M at v=5,6 is already proved
independently of (B) and is not affected. (B) is verified exactly
at v=5 (rank 38) and v=6 (rank 68), sampled at v=7 (rank 110/112
cumulative; exactly-k=5 sample here gave 109/110, the one missing
direction being the out-line vector, whose killing columns were
missed by the sample); there is no counterexample.

## Files / data
- ~/workspace/rank_work/symmetry_B_gram_b0chords.md (prior work; its
  sections 1-4 stand, its section 6 obstruction is narrowed by this file)
- /tmp/bwork2/O_v{v}_k{k}.npy (orbit matrices v=5 k=1,2,3,4; v=6 k=1,2,3,4),
  /tmp/bwork2/explore*.py (scripts for this session)
