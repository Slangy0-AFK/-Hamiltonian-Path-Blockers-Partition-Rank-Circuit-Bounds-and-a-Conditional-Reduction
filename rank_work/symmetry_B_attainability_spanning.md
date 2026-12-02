# Statement (B) via b0+chord line lemmas: attainability and spanning

## Result: TWO CONSTRUCTIONS PROVED (out-line and in-line, K(v)=v-2),
## top-vector killing condition derived, and a COUNTEREXAMPLE to narrow
## spanning at v=7, k=2. (B) itself remains open for all v>=5.
## No proof is fabricated. Proved / tested / open are kept separate.

Setup as in symmetry_B_gram_line_lemmas.md: v vertices, P_e, A = edges
incident to 0, B = other edges, F[a,b]=P_e(a union b), G=S_{v-2},
row orbits (alpha,o,i,s), n=v-2. b0 = B-part of an e-path (including
the degenerate pi-type, size v-2, and the two-segment type, size v-3);
b0+kc = b0 plus k extra B-edges. For a b0+chord column b:
S_b, E_b = starts / ends of Ham paths on 1..v-1 contained in b;
X_e = {x : b contains a two-segment B-part ending at x, other segment
starting at 1}; P_n = {(x,y) : b contains a two-segment B-part with
segments ending at x / starting at y}; R1 = {y : (1,y) in P_n}.

## 1. PROVED IN GENERAL: out-line attainability, K(v)=v-2
##    (this resolves the v=8, k=6 "failure" — it was rarity, not impossibility)

Construction (cycle + sink). Let z=v-1, core C={1..v-2} in cycle order
1 -> 2 -> ... -> (v-2) -> 1. Let
  b = {cycle edges on C} union {(c,z) : c in C}.
Then |b| = 2v-4. z has outdegree 0 and every core vertex has outdegree
2 (cycle-next, z), so every Ham path on 1..v-1 in b ends at z and its
core part uses only cycle edges, i.e. is a rotation of the cycle.
Hence the Ham paths are exactly the n=v-2 rotations, S_b = C,
|S_b| = n, 1 in S_b. So by the out-line lemma (line_lemmas.md §1)
this column kills the out-line vector (m = n-|S_b|+1 = 1).
b contains the pi-type b0 1 -> 2 -> ... -> (v-2) -> z (v-2 edges),
so b is a b0+(v-2)c column. K(v)=v-2.

Verified by direct computation of S_b, E_b, X_e and b0 containment
at v=5,6,7,8 (all kill, min k = v-2 in each case).

Why random search missed v=8, k=6: under the prior sampling method
(random b0, then random chords), the number of (b0,chord) pairs is
sum_b0 C(42-|b0|,6) = 11,445,477,120 at v=8 (5040 b0's), while the
cycle+sink b's are 720 in number (6 choices of z x (6-1)! = 120
cycles), each with at most 12 bases, i.e. at most 8640 favourable
pairs. So P(hit per try) <= 7.6e-7, expected hits in 20000 tries
<= 0.015. Zero hits is expected. (Cycle+sink is only a subfamily of
killers: at v=6 there are 360 killing columns but only 30 cycle+sink
ones, which is why random search did find hits at v=6,7.)
Minimality of K(v)=v-2 is NOT proved in general: it is verified
exactly at v=5 (k=2: 0 hits) and v=6 (k=2,3: 0 hits), sampled at
v=7; a general lower-bound proof is open.

## 2. PROVED IN GENERAL: in-line attainability, K(v)=v-2

Construction (source cycle minus one spoke). Let w=v-1, core
C={1..v-2} in cycle order 1 -> 2 -> ... -> (v-2) -> 1. Let
  b = {cycle edges on C} union {(w,c) : c in C, c != 3}.
Then |b| = 2v-5. w has indegree 0, so every Ham path starts at w;
from w it enters the cycle at some c' != 3 and then follows the
cycle deterministically, ending at the predecessor of c'. Hence
S_b = {w}, E_b = C \ {2} (predecessor of 3 is 2).
X_e: a two-segment B-part with a segment starting at 1 must have
that segment be a cycle arc 1 -> ... -> t, and the other segment
must start at w and be w -> (t+1) -> ... -> (v-2) (or just [w]),
so its end x is v-2 or w. Both occur, so X_e = {v-2, w}.
Hence E' = E_b \ {1} = {3,...,v-2}, |E' union X_e| = (v-4)+1 = n-1,
so n - |E' union X_e| = 1, and 1 in E_b. By the in-line lemma
(line_lemmas.md §2) this column kills the in-line vector
(first branch of its killing condition).
b contains the two-segment b0 with segments [w] and
1 -> 2 -> ... -> (v-2) (v-3 edges), so b is a b0+(v-2)c column.
K(v)=v-2. Requires v>=5 so that 2 and 3 are distinct core vertices.

Verified by direct computation at v=5,6,7,8 (all kill, min k=v-2;
e.g. v=8: S={7}, E={1,3,4,5,6}, X={6,7}, n-|E' union X|=1).

## 3. DERIVED: killing condition for the top vector (v=6 form)

Let y be a top vector, y(alpha,o,i,s) = (1-2*alpha) * h(o,i,s)
with h supported on o,i>=2. Write F0, F1 for F[a,b] at alpha=0,1
for fixed (O,I) subsets of {2..v-1}. Then, from the F formula
(F=1 iff (singleton e-path or I hits X_e) AND NOT (singleton
non-e or (I x O) hits P_n)):
  F1 = F0 AND NOT [1 in E_b or O cap R1 != empty],
because adding (1,0) can only create a non-e path with A-part
{(1,0)} (needs 1 in E_b) or {(1,0),(0,y)} (needs y in O,
(1,y) in P_n); it cannot create an e-path (x=1 would repeat
vertex 1) and cannot remove a path. Hence
  (y^T O)_b = sum_{O,I} h(o,i,s) * F0(O,I) * [1 in E_b or O cap R1 != empty],
  F0(O,I) = [1 in S_b or I cap X_e != empty]
            AND NOT [I cap E_b != empty or O cap S_b != empty
                     or (I x O) cap P_n != empty].
In particular, if S_b = E_b = empty, this simplifies to
  (y^T O)_b = sum_{O,I subset of {2..v-1}} h(o,i,s)
              * [I cap X_e != empty] * [(I x O) cap P_n = empty]
              * [O cap R1 != empty].
So the killing condition is this subset sum over (O,I) in terms
of (X_e, P_n, S_b, E_b) — it is not a simple predicate in sizes
alone. Tested exactly at v=6:
  - k=3: killers are exactly the S_b=E_b=empty columns (1368 of
    40256; all 1368 have S=E=empty, none of the other columns kill).
  - k=4: same (4800 of 103922, all with S=E=empty).
  - R1 != empty is necessary for a kill (kill rate 0 when R1 empty).
  - No simple (X,R1,P)-bit predicate: a greedy decision tree on
    the (X,R1,P') bits has gains <=0.04 and many (X,R1) cells are
    mixed; the kill depends on the whole bipartite graph P'.
A general proof that S_b != empty or E_b != empty forces the
product to be 0 is NOT completed: the binomial-transform step
gives, for the v=6 h, sums H_i(m) = sum_o h(o,i) C(m,o) equal to
(0,0,0,-1,-1), (0,0,1,3,3), (0,0,-3,-6,-6) for i=2,3,4, which
vanish for m<=2 but not for m=3,4, so the |S_b|=1 case is not
closed by that step alone. This is an open step.

Attainability for the top vector: at v=6, killing columns exist
at k=3 (1368 of them). At v=7 the top-like space is 3-dimensional
(see §4) and its basis vectors are killed by sampled k=3 columns
(79/2000, 79/2000, 80/2000 with exact rational basis; see below).
A general-v construction of a top-killing column is open, because
the general top-like space is not yet characterised (see §4).

## 4. SPANNING: counterexample to the narrow form at v=7, k=2;
##    no extra direction survives to K(v)

At v=6, b0+2c kernel (exact): dim 6 = out-line 2 + in-line 1 +
top 1 + deltas 2. That decomposition does NOT extend to v=7.
At v=7, sampled b0+2c (8000 columns, rank 96, stable under a
second independent 8000-column sample, combined rank 96):
kernel dim 16, while
  out-line submatrix kernel dim 3, in-line submatrix kernel dim 2,
  top-like (1-2*alpha) * g(o,i,s) space dim 3 (exact rational
  basis below), deltas 2,
span only 10 dimensions. The remaining 6 dimensions are real:
their basis vectors are in the kernel of a second independent
8000-column sample as well (max |product| ~1e-12), and their
supports are dense, including o=1 / i=1 patterns (e.g. values
proportional to (-1)^{i+1} i on (0,1,i,s) orbits) that are not
in the (0,o,0,0) / (alpha,0,i,0) lines as defined in
line_lemmas.md. So "every kernel vector is a combination of line
vectors, top vectors and the two deltas" is FALSE for the b0+2c
family at v=7 in that narrow sense.

Exact rational basis of the v=7 top-like space (g(o,i), constant
over feasible s; from sympy nullspace of the 29-row D_s matrix,
verified g^T D_s = 0 on all 8000 sampled columns):
  g1: (2,4)=-3/8, (2,5)=3/2, (3,4)=1/4, (3,5)=-1,
      (4,2)=3/8, (4,3)=-1/4, (5,2)=-3/2, (5,3)=1   [antisymmetric]
  g2: (2,4)=-1/4, (2,5)=1, (4,2)=1/4, (4,5)=-1,
      (5,2)=-1, (5,4)=1                            [antisymmetric]
  g3: (2,4)=-3/80, (2,5)=3/20, (3,4)=-3/40, (3,5)=3/10,
      (4,2)=1/16, (4,4)=3/20, (4,5)=-17/20,
      (5,2)=-1/4, (5,5)=1                          [NOT antisymmetric:
      diagonal (4,4),(5,5) nonzero, (5,4)=0 != -g(4,5)]
So the v=6 pattern (single antisymmetric top vector, diagonal 0)
does not generalise as a single vector: the top-like space is
3-dimensional at v=7 and contains a non-antisymmetric direction.
Its general-v description is open.

Caveat (important): the 6 extra directions do NOT survive to
K(v). Each of the 6 residual basis vectors is killed by sampled
b0+3c (257/3000 nonzero), b0+4c (694/3000) and b0+5c (957/3000)
columns at v=7, and at k=5 the sampled orbit matrix has full
rank 110/112 (only the deltas, plus the out-line vector missed
by 1/3000 sampling, survive in the sample). So they do not refute
(B) itself; they refute only the narrow spanning claim at the
k=2 stage. A spanning proof for (B) would have to track a larger
family of intermediate directions (including o=1/i=1 line-like
vectors and the 3-dim top-like space) through k=3,4,5.

## 5. PRECISE OBSTRUCTION (what is still missing)

No proof of (B). The gap is now:
(a) Minimality / general K(v): constructions above give K(v)=v-2
    for out- and in-line; minimality of v-2 and a general
    top-killing construction are open.
(b) Spanning: the intermediate kernel at fixed small k is larger
    than lines+top+deltas at v=7 (6 extra directions at k=2);
    a proof must characterise the full intermediate kernel
    (in particular the o=1/i=1 families and the 3-dim top-like
    space at v=7) and show each direction is killed by k<=K(v).
(c) Top killing: general proof that S_b/E_b nonempty forces the
    top product to vanish, and a closed form for the top-like
    space in general v, are open.
(d) Gram positive-definiteness on the complement of the deltas
    remains unproved (unchanged from prior work).

## What remains open
(B) for all v>=5 (general proof); (A) non-trivial components;
transfer (b); (H); P!=NP. Lemma M at v=5,6 is already proved
independently of (B) and is not affected.

## Files / data
- /tmp/bB/*.py (scripts for this session), /tmp/bB/O_v7_k2_samp*.npy,
  /tmp/bB/params_v6_k3.npz, /tmp/bB/params_v6_k4.npz
- Prior: ~/workspace/rank_work/symmetry_B_gram_line_lemmas.md
  (line lemmas, v=5,6 kernel decomposition, k(v) caution — its
  §4 "k=6 is either impossible or rarer than 5e-5" is now
  RESOLVED: k=6 is possible at v=8 by the cycle+sink construction
  in §1, and its rarity is quantified there)

## 6. UPDATE 2026-12-02 (this session): chain bound, exact v=7 kernel,
##    top-like closed-form attempt, killer family at v=8

### 6.1 Chain-bound lemma (PROVED, general v) — closes the |S_b|=1 gap

Lemma. Let b contain a Ham path pi on 1..v-1. Let (O,I) satisfy
O cap S_b = empty, I cap E_b = empty, (I x O) cap P_n = empty.
Then |O| + |I| <= v-2.

Proof. Write pi = p1..p_{v-1}, a_j = [p_j in I], b_j = [p_j in O].
Splitting pi after position j gives a two-segment partition of
1..v-1, so (p_j, p_{j+1}) in P_n; hence a_j * b_{j+1} = 0 for
j = 1..v-2. Also b_1 = 0 (p1 in S_b; if p1 = 1 the same holds
vacuously as 1 is not in O's universe) and a_{v-1} = 0
(p_{v-1} in E_b). Summing a_j + b_{j+1} <= 1 over j = 1..v-2
gives |O| + |I| <= v-2. The bound is sharp: brute-force max is
exactly v-2 for every position of vertex 1 in pi, at v = 5,6,7,8.

Corollary. Let y = (1-2alpha) h be a top-like vector with h
supported on o + i >= v-1 (all exact top-like bases below satisfy
this). If S_b != empty then (y^T O)_b = 0: indeed S_b != empty
iff E_b != empty iff b contains a Ham path, and F0(O,I) = 1
requires O cap S_b = I cap E_b = (I x O) cap P_n = empty, so
the chain bound forces |O| + |I| <= v-2, outside h's support.
This closes the |S_b| = 1 case that the binomial-transform
approach left open: the vanishing is a chain/cancellation fact,
not a binomial fact (at v=6, k=3 the T = empty term alone is
nonzero in 816+252 columns; the T != empty terms cancel it
exactly in every case). The A/B decomposition of the top product
(A = sum g F0, B = sum g F0 [O cap R1 != empty]; product = A if
1 in E_b else B) matches the orbit-matrix product on all 40256
columns at v=6, k=3 and all 103922 at k=4 (max diff 0); A != 0
and B != 0 occur only when S_b = empty (hence E_b = empty).

### 6.2 Exact v=7 kernel at k=2 (exact, not sampled)

Exact b0+2c family at v=7: 165250 distinct columns, orbit
matrix 112 x 165250, float rank 96, kernel dim 16 — confirming
the sampled kernel was the true one. Mod-p (p = 1000003) left
nullspace basis saved to /tmp/bB2/kernel_v7k2_modp.npy.

Subkernel decomposition (exact mod-p dims; support-restricted
kernel vectors): out-line 3, in-line 2, o,i>=2 piece 8, i<=1
piece 5, o<=1 piece 2, i=1 piece 1, o=1 piece 0, alpha=0-only 4,
alpha=1-only 4, s=0 piece 6, corner (o<=1,i<=1) 0. Span of all
piece-subkernels is 15 of 16: one genuinely global kernel
direction remains, not expressible as a sum of piece-supported
kernel vectors. (Float-SVD span ranks of 17-22 in this session
are float-noise artefacts; mod-p ranks are the reliable ones.)

Structure: kernel = ole1 (2) + ile1 (5) + oige2 (8) + global (1).
- ole1 = in-line (2) only; no shifted o=1 line exists.
- ile1 (exact rational basis, sympy on 32 x 27 pivots) =
  out-line (3) + one shifted i=1 line (1) + delta_{a*} (1).
  The shifted line has closed form
    y(0,o,1,s) = (-1)^{o+1} (o-s) / 4   (scale arbitrary),
  i.e. the out-line detector in the variable o' = o - s (size of
  O minus its overlap with the singleton I), with universe n-1
  after fixing x in I. It is alpha=0 only. General-v family:
  for each fixed i = t, the same detector in o - s should give
  a kernel direction iff the critical binomial value is not
  attained at that stage (verified at v=7, t=1; general-v
  statement is a conjecture, not proved).
- oige2: with D = O0 - O1, S = O0 + O1 on (o,i,s), o,i>=2:
  S has full row rank at every v tested (nullS = 0 at v=5,6,7,8
  sampled), so the stacked kernel is the graph of a map from
  g's with g^T D in Row(D) cap Row(S) to h's (h uniquely
  determined by g). Stacked-kernel dims: v=5: 2, v=6: 2, v=7: 8,
  v=8: 24 (sampled). Row(D) cap Row(S) dims: v=5: 2, v=6: 1,
  v=7: 5 — no simple pattern yet.
- Global direction: exact rational form pending. The sympy
  nullspace job on the 112 x 96 pivot matrix was interrupted by
  the 2026-12-02 runtime restart after ~7 min with no output,
  and the mod-p basis file (/tmp/bB2/kernel_v7k2_modp.npy) was
  lost with /tmp; the 15/16 span result is recorded above from
  the mod-p computation that did complete.

Top-like space (s-independent, Dbar-kernel): dim exactly
C(n-2,2): v=5: 0, v=6: 1, v=7: 3, v=8: 6 (v=8 sampled, stable
across two independent samples; exact rational basis computed
by sympy on 25 x 19 pivots, verified in both samples' kernels).
Full Ds-kernel nullity: v=5: 0, v=6: 1, v=7: 3, v=8: 10 —
stable across two independent 4000-column samples at v=8
(combined Ds rank 41, null 10). So the s-dependent part first
appears at v=8, dim 4, and is uncharacterised.
Exact Dbar bases at v=6,7,8 are all supported on o+i >= v-1,
so the chain-bound corollary of §6.1 applies to all of them.

### 6.3 Top-like closed form (OPEN — determinant ansatz REFUTED)

The ansatz g_{p,q}(o,i) = det [[a_p(o), a_p(i)],[a_q(o), a_q(i)]]
with a_p(o) = (-1)^o C(o,p) does NOT span the v=7 top-like
space (span rank 6 vs 3, residuals ~2-3); the no-sign version
also fails. At v=6, g_{2,3} vs the exact g has non-constant
ratios (-1, -4/3, -1, -2, -4/3, -2).

What IS established: the binomial transform
K(m,A) = sum_{o,i} g(o,i) C(m,o) C(A,i) of every exact top-like
basis vector is supported on "cross" pairs (one coordinate
small, the other large) and is constant in the large coordinate
for most basis vectors — e.g. at v=7, K is nonzero only at
(m,A) in {(2,4),(2,5),(3,4),(3,5)} and transposes, with
K(2,4) = K(2,5), K(3,4) = K(3,5); at v=8, two of three
checked basis vectors have K(m,A) = psi(m) for m in {2,3,4},
A in {5,6}. But the simple phi-form K(m,A) = phi(m) - phi(A)
on max(m,A) >= n-1 FAILS for one v=8 basis vector (K(3,4)
= -1/2 while K(2,4) = 0, incompatible with any phi). So the
closed form is not yet found; the K-pattern is the strongest
lead, and a two-function determinant form
K = psi(m) theta(A) - psi(A) theta(m) is the next thing to try.

### 6.4 Parametric killer family (PROVED at v=6,7; INSUFFICIENT at v=8)

Family (b0+3c, |b| = v): segments S1: 2 -> 3 and
S2: 1 -> 4 -> 5 -> ... -> (v-1), chords (2,1), (3,4), (4,1).
Verified S_b = E_b = empty at v=6,7. Top products: v=6: 1.0
(kills the single top vector); v=7: (-0.5, -0.5, -0.15) for
g1,g2,g3 (all nonzero). Variants at v=7 (extra chord (5,1):
(-0.875,-0.75,-0.188); (4,2): (-1,-1,-0.3); (5,2):
(-1.25,-1,-0.225); (3,5): (0,0,-0.025) — kills only g3):
the base, (5,1) and (3,5) functionals have rank 3, spanning
the dual of the 3-dim top-like space at v=7. A variant with
extra chord (6,1) creates a Ham path (S = [2]) and its products
become 0, consistent with the chain bound.

FAILING CASE at v=8: the family with all splits t = 3..6 and
one extra chord (75 killer columns) spans only a 4-dimensional
space of functionals on the 6-dim Dbar space (rank 4); a
greedy random search (400 tries) also finds only 4 independent
functionals. Sampled orbit-matrix ranks at v=8 (168 rows):
k=2: 131; k=3 alone 160, k2+k3 combined 160 (6 non-delta
directions survive); k=4 alone 163, k2+k3+k4 combined 164
(2 non-delta directions survive). So the family as constructed
cannot kill the Dbar space at v=8, and the general-v
top-killing construction is NOT proved. This does not refute
(B): sampled rank reaches 164/166 at k <= 4, and K(v) = v-2 = 6
may still suffice; the missing 2 functionals must come from
columns of a different structure or with more chords.

### 6.5 Minimality of K(v) = v-2 (OPEN in general; exact data at v=6)

Out-line: the killing condition is the single critical value
m = n - |S_b| + 1 = 1, i.e. |S_b| = n with 1 in S_b. At v=6,
exact enumeration over all b0+kc columns: max |S_b| = 5
(m = 0) is already attained at k=1, but |S_b| = 4 with
1 in S_b (m = 1) is first attained at k=4 = v-2 (360 columns;
0 at k = 1,2,3). So minimality is about the single critical
value m = 1, not about max |S_b| — a general proof must explain
why m = 1 specifically is unattainable for k <= v-3.
Attained |S_b| with 1 in S_b at v=6 (exact): k=1: {1,5};
k=2: {1,2,5}; k=3: {1,2,3,5}; k=4: {1,2,3,4,5}. This suggests
the starts-dichotomy conjecture: for b = b0+kc with 1 in S_b,
either S_b = {1..v-1} (all vertices) or |S_b| <= k. If true,
minimality for the out-line follows at once (|S_b| = n = v-2
needs k >= v-2, since v-2 is neither <= k for k <= v-3 nor
v-1). Sampled test of the dichotomy at v=7,8: INTERRUPTED — the
job was still running (no output) when the runtime restarted
2026-12-02 and wiped /tmp; not re-run. The conjecture rests on
the v=6 exact data above.

CORRECTION to the in-line story (verified 2026-12-02): the
in-line vector y(alpha,0,i,0) = (1-2alpha)(-1)^{i+1} i is ONE
combined vector spanning both alpha rows (at v=6 the in-line
submatrix on rows (alpha,0,i,0), i=0..4, has rank 9, null dim 1;
the alpha=0-only or alpha=1-only parts are NOT kernel vectors).
It is killed at k=3 at v=6 (240 killers of 40256; 2124 at k=4),
so K(v) = v-2 is NOT minimal for the in-line: the in-line dies
at k = v-3 at v=6. The full matrix still needs k = 4 = v-2,
driven by the out-line. The "minimality of K(v) = v-2" in §5(a)
must therefore be restated per-direction: it holds for the
out-line and for the full matrix, not for the in-line.
The exact in-line killing condition (verified exactly at v=6,
k=3 and k=4, 240/240 and 2124/2124) is, with m1 = n - |E'|,
m2 = n - |E' cup X_e|, f(m) = [m = 1]:
  kill iff 1 in E_b AND [ (1 in S_b AND f(m1)) OR
                         (1 not in S_b AND (f(m1) XOR f(m2))) ].
The summary's earlier phrasing ("killed exactly by 1 in E_b
and (n-|E' cup X_e| = 1, or [1 in S_b and n-|E'| = 1])") missed
the XOR subtlety: when 1 not in S_b and m1 = m2 = 1, the two
binomial terms cancel and the product is 0 (24 such columns at
v=6, k=3).

### 6.6 Revised obstruction list (replaces §5)

(a) Minimality of K(v) = v-2 in general v: sufficiency is
    proved (constructions in §1); necessity is open for the
    out-line. The out-line case reduces to: no b0+kc column with
    k <= v-3 has |S_b| = n and 1 in S_b; the starts-dichotomy
    conjecture (§6.5) would prove it. NOTE: minimality of v-2
    is FALSE for the in-line (killed at k = v-3 at v=6, §6.5),
    so "K(v) = v-2" is minimal only for the out-line and for
    the full matrix, not per-direction.
(b) Top killing in general v: the chain bound (§6.1) proves
    S_b != empty forces the top product to vanish for every
    top-like vector supported on o+i >= v-1 (verified at
    v=6,7,8 for the s-independent bases). What is missing is
    (i) a closed form for the top-like space in general v
    (§6.3, determinant ansatz refuted), (ii) a proof that the
    support condition o+i >= v-1 holds in general v, and
    (iii) a killer family whose functionals span the Dbar dual
    in general v — the §6.4 family FAILS at v=8 (rank 4 of 6).
(c) Full intermediate kernel: exact at v=7, k=2 (16-dim,
    §6.2) with one global direction whose exact rational form
    is pending; the s-dependent Ds-kernel part first appears
    at v=8 (dim 4) and is uncharacterised; the oige2
    intersection Row(D) cap Row(S) has no general pattern yet.
(d) Gram positive-definiteness on the complement of the deltas
    remains unproved (unchanged).
(B) itself, (A), transfer (b), (H), P!=NP: all still open.
Lemma M at v=5,6 is proved independently of (B) and unaffected.

## Files / data (this session, /tmp/bB2/)
- common.py (setup/b0/orbit-matrix/params), O_v7_k2_exact.npy
  (112 x 165250), kernel_v7k2_modp.npy, modp_decomp.py,
  ds.py, dbar.py, dbar8_exact.py, topkill.py, topkill2.py,
  topkill3.py (A/B verification), topkill4.py, killers.py,
  killer_decode.py, famtest.py (parametric family), v8.py,
  v8check.py, v8fam.py, v8greedy.py, v8sys.py, v8k3rank.py,
  detansatz.py, ktrans.py, ktrans8.py, ile1_exact.py,
  maxS.py, distS.py (completed; results in §6.5), fullkernel7.py
  (INTERRUPTED by a runtime restart 2026-12-02 after ~7 min with
  no output; not re-run),
  O_v8_k2_samp.npy, O_v8_k2_samp2.npy, ukeys_v8.json
NOTE: all /tmp/bB2, /tmp/bB and /tmp/bwork2 scratch files were
lost in the 2026-12-02 runtime restart (/tmp was wiped). The
results recorded in this file are the surviving record; the
underlying .npy/.npz matrices would need to be recomputed to
re-verify them.
