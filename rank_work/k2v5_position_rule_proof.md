# k = 2v-5 pure rows: position rule PROVED for interior blocks (v>=9); Gram PD proved for pure-in / pure-out separately for all v>=9

**Later development:** [joint_pure_proof.md](joint_pure_proof.md) presents
a general determinant proof of joint pure independence for v ≥ 9. The
open-status statements for that particular claim below are historical.
The finite computations referenced in this note are not archived here,
and the arguments require independent verification; real Gram positivity
does not automatically establish finite-field independence.

## Status at a glance

- PROVED in general (this file): (1) the core dead-A lemma for pure
  rows on any two-swap column (§1); (2) the factorisation
  c = (-1)^{#core+1} sum_F (-1)^{|F|} H_F over F avoiding a tau,
  with H_F given by the zeta / hitting-set formula (§2); (3) the
  position rule for pure rows on interior two-diamond blocks,
  for all v>=9, with the complete table of nonzero patterns (§3-§4).
- PROVED in general (this file): the pure-in Gram block and the
  pure-out Gram block, over ALL interior two-swap columns, are
  positive definite for all v>=9, hence pure-in rows are independent
  and pure-out rows are independent, for all v>=9 (§6). Eigenvalues
  are given in closed factored form; all are >0 for n>=8.
- VERIFIED, not proved in general: joint pure independence
  (in+out together) — the full Gram is PD at n=8..12 (v=9..13),
  min eigenvalues 293, 3190, 30584, 299742, 3116338, full rank;
  the remaining analytic step is one 3-type association-scheme
  determinant check, with every number now known as an explicit
  function of n (§7). This is a precise obstruction, not a gap
  in the data.
- NOT proved: endpoint blocks for v=7,8 (§8); non-pure rows at
  k=2v-5 in general; hence k=2v-5 for all v, Lemma M for all v>=5,
  transfer (b), (H), P!=NP: still open, unchanged.

Notation: v>=9, n=v-1>=8, e=(0,1), A = edges incident to 0, |A|=2n.
Pure rows at k=2v-5: a = A \ s, |s|=3, s all incoming (pure-in,
M = missing vertices) or all outgoing (pure-out). pi an ordering
of {1..n}, block y0..y5 = pi_p..pi_{p+5} with p>=1 and p+6<=n-1
(interior block, prefix and suffix both nonempty). Swaps at
positions p+1, p+3 (j=i+2). b = b_{pi,p+1,p+3}. D = the 12 block
B-edges (see k2v5_twoswap_proof.md §2). The 4 tau block edge
sets are T00,T10,T01,T11 (each 5 edges). c_S = c_S(P_e) by the
path-collection formula. All statements are in pi order after
relabelling pi to the identity; M, i, j are positions in pi.

---

## §1. Core dead-A lemma for pure rows — PROVED in general

Let (u,w) be a core B-edge, i.e. a pi edge (pi_k, pi_{k+1})
outside the two diamonds (in the interior case: prefix chain,
entry (pi_{p-1}, y0), exit (y5, pi_{p+6}), suffix chain).
Let G_e be the Ham-path group with A-set {(u,0),(0,w)}
(the cut group at e).

Lemma 1.1. A Ham path in S = A_all union b fails to cover e
iff it belongs to G_e, and (u,0) and (0,w) are each covered by
no group other than G_e.
Proof. If a Ham path covers e, u and w are consecutive in one
B-segment; if it does not, u is the last vertex of one segment
and w the first of the other, so its A-set is exactly
{(u,0),(0,w)}. Conversely a path with that A-set has u and w
in different segments, so does not cover e. For uniqueness:
a path whose successor is w has its other segment ending at a
vertex u' with (u',0) in its A-set; if u' != u, the segment
ending at u' would have to contain u (as the only B-predecessor
of w is u, for a core edge) and then continue past u to u',
impossible since u's only B-successor is w, which is in the
other segment. The same argument with predecessors gives
uniqueness for (u,0). The two end A-edges (0,pi_0) and
(pi_{n-1},0) are the only exceptions: they are covered by many
groups, and they are not cut edges. ∎
Verified: at v=11, p=2, the unique-cover A-edges are exactly
(0,2),(0,3),(0,9),(0,10),(1,0),(2,0),(8,0),(9,0) — the two
A-edges of each of the 4 core edges.

Theorem 1 (core dead). If exactly one of (u,0),(0,w) lies in
a, then that A-edge is dead (in no Ham path in S), so c_S=0.
In particular, for a pure-in row, if a core-edge tail u lies
in M, then (0,w) is dead and c=0; for a pure-out row, if a
core-edge head w lies in M, then (u,0) is dead and c=0.
Proof. The A-edge in a is covered only by G_e (Lemma 1.1),
and G_e is absent because its other A-edge is missing from
a. Hence no Ham path in S uses that edge, and by the
path-collection formula c_S=0. ∎

Corollary. A pure row can have c != 0 only if, for every core
edge, either both its A-edges are in a or neither is. For pure
rows (one side of A never missing) this forces: every core
group G_e is present, and M contains no core-edge tail
(pure-in) / no core-edge head (pure-out). For interior blocks
the forbidden vertices are: pure-in, all prefix vertices,
y5, and all suffix vertices except pi_{n-1}; pure-out, all
prefix vertices except pi_0, y0, and all suffix vertices.
Hence, for c != 0, M is contained in {y0,..,y4} union
{pi_{n-1}} (pure-in) or in {y1,..,y5} union {pi_0}
(pure-out). This already proves half of the position rule:
c depends on M only through its position relative to the
core edges, and is 0 for most M.

---

## §2. Factorisation and the H_F zeta formula — PROVED

Let the core groups be G_e for the core edges (there are
n-6 of them for an interior block). Their A-sets are disjoint
from every other group's A-set (Lemma 1.1 and the group list
in §3), and each is the sole coverer of its two A-edges.

Lemma 2.1 (core factorisation). Assume no core A-edge is dead
(i.e. Theorem 1 does not force c=0). Let R be the set of
A-edges of a not covered by any core group (the end edges
(0,pi_0), (pi_{n-1},0) and the block A-edges). For F subset
of D, let S_F be the sum over A-covering collections avoiding
F of (-1)^{|C|+1}. Then S_F = 0 unless F is disjoint from at
least one tau block set, and in that case
  S_F = (-1)^{#core+1} H_F,
where H_F is the sum over sets T of surviving present
non-core groups whose A-sets cover R, of (-1)^{|T|},
and #core = n-6 (all core groups present, by the Corollary).
Proof. A core edge is covered by a collection iff the
collection contains a path from its cut group G_e or a path
covering the edge in another way — there is no other way:
a path covering e has u,w consecutive in one segment, and
the only groups with such paths are the tau groups, whose
B_d is a tau set. In fact the argument of thick_c_proof
Lemma 8 applies verbatim: if F hits every tau set, every
G_e is killed, and since G_e is the sole coverer of its
A-edges, no A-covering collection avoiding F exists.
If some tau T is disjoint from F, every G_e survives (it
has a path with B_d = T), is mandatory, and the sum over
its nonempty path-subsets is -1, independent of how many
of its paths survive. The remaining A-edges R are covered
only by non-core groups, which are independent of the core
groups (disjoint A-sets). The outer sign (-1)^{#core+1}
is (-1)^{|C|+1} with one -1 per group, as in thick_c_proof
§6. ∎
Hence, with core edges automatic by Lemma 2.1,
  c_S = (-1)^{#core+1} * sum_{F avoids a tau} (-1)^{|F|} H_F.
There are 447 F subset of D avoiding a tau (out of 4096).

Lemma 2.2 (zeta / hitting-set formula for H_F). Let
𝒜_F be the family of A-sets (as subsets of R) of the
surviving present non-core groups. Then
  H_F = sum_{V subset of R, V hits every set in 𝒜_F} (-1)^{|V|}.
Proof. H_F is the OR-convolution coefficient: with dp the
generating function over sets of groups, dp[mask] =
sum_{T: union(T)=mask} (-1)^{|T|}, its zeta transform is
dp_hat[U] = prod_G (1 - [A_G subset of U]) = 1 if no A_G
is contained in U, else 0. Möbius inversion at mask = R
gives H_F = sum_{U: no A_G subset of U} (-1)^{|R|-|U|};
putting V = R \ U, "no A_G subset of U" is "V meets every
A_G", and |R|-|U| = |V|. ∎

Verification of the factorisation: H_F computed by direct
group DP (thick_c_proof style) and by Lemma 2.2 agree on
all tested cases; the resulting c agrees with the exact
twoswap DP c (twoswap_dp.py, paths from the §3
classification) on 11/11 tested (v,p,M) at v=11, including
cases where c=0 by Theorem 1 (dead core (1,2), (2,3),
(8,9), (9,10)) and cases with H_F = -2, -1, 0, 1. The one
case that first mismatched, pure-in M=(3,6,9), was exactly
the dead-core case of Theorem 1 and is now caught by it.

---

## §3. The non-core groups are block data only

From the classification (k2v5_twoswap_proof.md §3), the
A-groups for an interior block are 31 in total (v=11, p=2):
4 core groups and 27 non-core groups. Their A-sets and
B_d families are, in local block coordinates:
- singletons {(0,pi_0)} and {(pi_{n-1},0)}: B_d = the 4 tau
  sets;
- wrap W {(0,pi_0),(pi_{n-1},0)}: 40 paths, 28 distinct B_d
  sets, each a union of two block paths;
- block groups (cases (d),(f)): A-set = {(last of one block
  path, 0), (0, first of the other block path)}, B_d = union
  of the two block paths' edge sets. There are 24 such
  groups (pairs (successor block vertex, predecessor block
  vertex), excluding the pairs (y_i, y_i) and the pair
  ((0,y5),(pi_{n-1},0)) which is a core group).
In particular every non-core group's A-set involves only
block vertices and the two end vertices, and its B_d family
involves only block edges. Hence, for fixed type and fixed
M ∩ block and end membership, the family 𝒜_F — and therefore
H_F for every F — is the same for every v>=9 and every
interior p. The only v-dependence in c is the core factor
(-1)^{#core+1} = (-1)^{n-5}, since #core = n-6. This proves
that c is a function of (type, i, j, positions of M in pi)
for fixed v, with the sign flipping with the parity of n
across v — which is exactly the position rule as verified
(0 conflicts within each v at v=6,7, and the sign flip
across v is visible in the data, e.g. pure-in (1,3)
misspos (0,1,2): +1 at v=6, -1 at v=7).

---

## §4. The H_F table and the position rule — PROVED for v>=9

For an interior block, with the Corollary of §1, the
patterns that can be nonzero are M contained in the
block plus the allowed end vertex: 35 patterns per type
(C(6,3) block triples + C(6,2) pairs + end). Computing
H_F by Lemma 2.2 for all 70 patterns at the representative
(v,p) = (11,2) gives exactly 6 nonzero patterns:

  pure-in : M_block {0,1,2}            c = (-1)^{n+1}
            M_block {0,3} + pi_{n-1}   c = (-1)^{n}
            M_block {0,4} + pi_{n-1}   c = (-1)^{n}
  pure-out: M_block {3,4,5}            c = (-1)^{n+1}
            M_block {1,5} + pi_0       c = (-1)^{n}
            M_block {2,5} + pi_0       c = (-1)^{n}
  all other 64 patterns: c = 0.

Here M_block is in local block indices 0..5, and n=v-1;
the signs are (-1)^{#core+1} times the pattern sum
S = sum_F (-1)^{|F|} H_F, which is +1 for the {0,1,2} /
{3,4,5} patterns and -1 for the four end patterns.
Pure-out is the reversal of pure-in (local index i -> 5-i,
pi_{n-1} <-> pi_0), as the table shows.

Examples of the H_F tables (local block edges, D as in §2):
- Pattern pure-in {0,1,2}: H_F = -1 for exactly 39 F, 0
  otherwise. The 39 F are the subsets of
  S8 = {(1,2),(1,3),(1,4),(2,1),(2,3),(2,4),(3,4),(4,3)}
  with at most one edge out of y1, at most one out of y2,
  at most one of {(3,4),(4,3)}, and not both edges of any
  of the diagonal pairs (1,2)-(2,1), (1,3)-(2,3),
  (1,4)-(2,4): counts by size 1, 8, 18, 12. Then
  sum_F (-1)^{|F|} H_F = -(1-8+18-12) = +1.
- Pattern pure-in {0,3}+E: H_F != 0 for 9 F, values in
  {+1,-1}, sum = -1.
- Pattern pure-in {0,1,2} is the only pattern with
  H_F = -1 on 39 F; most other patterns have H_F = 0 for
  all F (no hitting set) or H_F cancelling in the sum.

Transfer: the same 6 patterns, with the same S values,
are obtained at every interior (v,p) tested, v=9,10,11,12,
p=1..4 (zeta method; c depends only on the pattern and
on (-1)^n). A direct twoswap-DP transfer test at v=9..12
was attempted but is too slow in the (A-mask,B-mask) DP;
the zeta transfer is the same computation, since the
groups are proved identical by §3.

This is Theorem (position rule, interior): for v>=9 and
an interior two-diamond column, c_{a union b} for pure
rows is 0 unless M is one of the 6 patterns above, in
which case it is +-1 as tabulated. In particular c is a
function of (type, i, j, positions of M in pi) only
(up to the overall (-1)^n factor).

---

## §5. What the H_F table does NOT give

- It does not cover endpoint blocks (p=0 or p=n-6), where
  a diamond is truncated to 3 vertices and the group list
  is different (§8).
- It does not give non-pure rows at k=2v-5 (their A-sets
  are not pure, the core-dead argument is different, and
  no closed form is written here).
- The 39-F family above is a computed table, not a
  hand-derived closed form for H_F in terms of F; the
  proof of the position rule is the reduction to block
  data (§3) plus the finite exact computation. That is a
  legitimate proof by finite case analysis, but the
  H_F family has not been reduced to a one-line rule.

---

## §6. Gram: pure-in and pure-out independent for all v>=9 — PROVED

Sum over ALL interior two-swap columns (all pi, all
interior p). For pure-in rows M, M', the Gram entry
G[M,M'] = sum_col c_M c_{M'} depends only on |M ∩ M'|
(by symmetry of the column set under permuting vertices
1..n). The same holds for pure-out rows (permuting
2..n). Counting the columns where a row matches each
pattern (each pattern: choose p, assign the 3 M vertices
to the pattern roles in 6 ways, permute the remaining
n-3 vertices arbitrarily) gives, for n>=8:

  diag (M=M'):            18 (n-7) (n-3)!
  |M∩M'|=2:               4 (n-7)(n-4)(n-5)(n-6) (n-7)!
  |M∩M'|=1:              -16 (n-7)(n-5)(n-6) (n-7)!
  |M∩M'|=0:               0
  (in-out, |∩|=0):        180 (n-7)^2 (n-6) (n-8)!
  (in-out, |∩|=1):        -16 (n-7)(n-5)(n-6) (n-7)!  (= the |∩|=1 value above)
  (in-out, |∩|>=2):       0

Verified at n=8 (2160, 96, -96, 0; in-out 360, -96) and
n=9 (25920, 960, -768, 0; in-out 2160, -768) by direct
enumeration over all pi.

Hence the pure-in Gram block is in the Bose-Mesner algebra
of the Johnson scheme J(n,3). Its eigenvalues, by the
Eberlein formula P(j,k) = sum_t (-1)^t C(j,t) C(3-j,k-t)
C(n-3-j,k-t), are, in factored form:

  j=0: 6 (n-7) (n-3)!
  j=1: 18 (n-7) (n-1)! / ((n-3)(n-2))
  j=2: 2 (n-7) (11 n^2 - 69 n + 76) (n-5)!
  j=3: 6 (n-7) (3 n^2 - 23 n + 36) (n-5)!

All are > 0 for n>=8: the quadratics are 228 and 44 at
n=8 and increasing. So the pure-in Gram block is positive
definite for all v>=9, and pure-in rows are independent.

The pure-out Gram block has the same intersection numbers,
but its Johnson parameter is N=n-1 (vertices 2..n). Its
eigenvalues are:

  j=0: 6 (n-7)(n+3) (n-4)!
  j=1: 2 (n-7)(9 n^2 - 41 n - 4) (n-5)!
  j=2: 2 (n-7)(11 n^2 - 71 n + 68) (n-5)!
  j=3: 6 (n-7)(3 n^2 - 23 n + 36) (n-5)!

also all > 0 for n>=8 (quadratics 244, 204, 44 at n=8,
increasing). So pure-out rows are independent for all
v>=9. (Checked against the numeric out-block eigenvalues
at n=8: 1584, 2448, 2928.)

A triangular / one-column-per-row argument does NOT work
in general and is not used here: a column's support is
3 rows, and a "low" column (M smallest in lexicographic
order, pattern {0,1,2}) and a "high" column (M largest,
pattern {0,4,E}) can have identical support sets and
identical sign vectors, so a chosen square matrix can be
singular. The Gram argument above is the correct route;
the mixed triangular obstruction is recorded here so it
is not retried.

---

## §7. Joint pure independence: verified at v=9..13, one step left

The full pure Gram (in+out) built from the intersection
numbers of §6 has full rank and positive min eigenvalue
at n=8,9,10,11,12:

  n=8 (v=9):  min eig 293.1,   rank 91/91
  n=9 (v=10): min eig 3190.3,  rank 140/140
  n=10:       min eig 30583.9, rank 204/204
  n=11:       min eig 299741.8, rank 285/285
  n=12:       min eig 3116337.8, rank 385/385

So pure rows (jointly) are independent at v=9..13. This
is NOT yet proved for all v>=9: the crude bound
||G_cross|| < sqrt(lambda_min(G_in) lambda_min(G_out))
fails (at n=8, ||G_cross|| = 1842 > sqrt(720*1584) =
1068), so joint PD needs the finer 3-type association
scheme (orbits: in triples containing 1, in triples not
containing 1, out triples) and a determinant check on
its 2x2 / 3x3 irrep blocks. Every number needed for that
check is now an explicit function of n (§6), so it is a
finite symbolic computation, not a missing idea. Until
it is done, joint pure independence for all v>=9 is
VERIFIED at v<=13, NOT proved in general.

---

## §8. Endpoint blocks (v=7,8) — not covered

Interior blocks exist only for v>=9 (p>=1 and p+6<=n-1
needs n>=8). At v=7,8 the two-diamond blocks are
truncated: the first/last diamond has 3 vertices, the
group list and the core-edge set are different, and the
table of §4 does not apply. v=7 pure rows are closed by
computation (separated two-swap, 30/30 sampled). v=8
pure rows are NOT closed: 40 random two-swap columns
give pure rank 39/55 (k2v5_twoswap_proof.md §4). The
endpoint H_F table is the missing piece for v=8, and
for a uniform proof at v=7,8.

---

## §9. Status summary

- PROVED (general, v>=9, interior blocks): position rule
  for pure rows (§4); pure-in independence (§6); pure-out
  independence (§6).
- VERIFIED (v=9..13): joint pure independence (full Gram
  PD, §7).
- OPEN: joint pure independence for all v>=9 (one symbolic
  determinant check, §7); endpoint blocks v=7,8 (§8);
  non-pure rows at k=2v-5 in general; hence k=2v-5 for all
  v>=6, Lemma M for all v>=5, transfer (b), (H), P!=NP.
- COUNTEREXAMPLES / obstructions confirmed again here:
  one-swap columns do not see pure rows (dead-A, §1 is the
  general form of that); a mixed upper/lower triangular
  choice of one column per row can be singular (§6), so
  triangularity is not the route; the Gram route is.

Files: this file; code in /tmp/hf.py, /tmp/zeta.py,
/tmp/table.py, /tmp/gram9c.py, /tmp/gram_n.py (scratch,
not in rank_work). The H_F table for the 70 patterns is
in /tmp/interior_table.json (scratch).
