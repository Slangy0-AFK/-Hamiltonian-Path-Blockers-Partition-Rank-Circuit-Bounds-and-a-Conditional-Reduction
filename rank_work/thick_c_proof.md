# Statement (c) for thickened pi-columns: PROVED in general for v>=6

## 0. Statement and status

Notation as in `thick_endpoints_proof.md` and `thick_closed_form.md`:
v>=6, n=v-1>=5, pi an ordering of {1..n}, x_j = pi_j,
x_0=L, x_1, x_2, x_3, ..., x_{n-1}=R.
i=1, pi' = pi with positions 1,2 swapped,
b = b_{pi,1} = b_pi union b_{pi'}, a = A \ s for a diag row
s={(0,q),(q,0)}, q>=2, S = a union b, e=(0,1) in S.
sigma = (-1)^{v+1} = (-1)^n.
c_S = c_S(P_e) = sum over nonempty collections C of Ham paths in S
with union(C)=S of (-1)^{|C|+1} (path-collection formula).

**Theorem (c).** For i=1, the diag rows have
c_S = sigma iff q in {x_0,x_1,x_2} (as a row, i.e. q>=2), and c_S=0 otherwise.

Hence (a), (b) and (c) are all proved in general for v>=6, and the
diagonal+pure half of k=2v-4 is closed in general, conditionally only
on the already-proved (a)(b) and this (c) via the Gram argument in
`thick_closed_form.md` §2. The full window rules (D)(I)(O) for middle
i are not proved here and are not needed for Gram PD.
v=5 (n=4) is a genuine exception (diag at i=1 is {L,R} only) and is
closed by computation; the proof below uses n>=5 essentially, see §9.

## 1. The B-graph at i=1

B-edges (edges between vertices 1..n) in b are, with x_j as above,
the diamond D (6 edges)
  P  = {(x_0,x_1), (x_1,x_2), (x_2,x_3)}   (pi diamond)
  P' = {(x_0,x_2), (x_2,x_1), (x_1,x_3)}   (pi' diamond)
  D = P union P', P and P' disjoint,
plus the core chain (x_3,x_4), (x_4,x_5), ..., (x_{n-2},x_{n-1})
(n-4 edges, present in both pi and pi').
No other B-edges occur. In particular x_0 has B-indegree 0, x_{n-1}
has B-outdegree 0, x_3 is the only diamond vertex with a B-edge to
the tail, and the only B-predecessor of x_j (j>=4) is x_{j-1}.

Lemma 1 (diamond paths). The directed paths in the diamond subgraph
on {x_0,x_1,x_2,x_3} are exactly the 18 paths
  [x_0], [x_0,x_1], [x_0,x_1,x_2], [x_0,x_1,x_2,x_3], [x_0,x_1,x_3],
  [x_0,x_2], [x_0,x_2,x_1], [x_0,x_2,x_1,x_3], [x_0,x_2,x_3],
  [x_1], [x_1,x_2], [x_1,x_2,x_3], [x_1,x_3],
  [x_2], [x_2,x_1], [x_2,x_1,x_3], [x_2,x_3], [x_3].
Proof. Direct inspection: x_0 has out-neighbours x_1,x_2; x_1 has
out-neighbours x_2,x_3; x_2 has out-neighbours x_1,x_3; x_3 has none;
a simple path can use at most one of x_1->x_2, x_2->x_1. The list is
all such paths. The only paths that are subpaths of neither pi
[x_0,x_1,x_2,x_3] nor pi' [x_0,x_2,x_1,x_3] are the two hybrid
diamond paths [x_0,x_1,x_3] and [x_0,x_2,x_3]. All other 16 are
subpaths of pi or of pi'. ∎

Lemma 2 (B-paths). Every directed B-path in b is either a subpath
of pi or of pi', or a hybrid path [x_0,x_j,x_3,...,x_k] for some
j in {1,2} and some k with 3<=k<=n-1.
Proof. If the path does not contain x_0, its diamond part is a path
in Lemma 1 not starting at x_0, hence a tau subpath, and if it
continues into the tail it does so as x_3->x_4->... , which is a tau
subpath; a path starting in the tail is a tail interval, a tau
subpath. If it contains x_0, x_0 is first (B-indegree 0). Its second
vertex is x_j in {x_1,x_2}. If the third vertex is the other swap
vertex, the path follows tau (pi if j=1, pi' if j=2) thereafter.
If the third vertex is x_3, the path is hybrid as stated, and after
x_3 it must follow the unique chain x_3->x_4->.... If the path ends
at x_j, it is a tau subpath. ∎

## 2. Ham-path classification (the hybrid enumeration)

A Ham path in S has two B-segments P (before 0) and Q (after 0),
each a B-path or empty, whose vertex sets partition {x_0..x_{n-1}}.

Lemma 3 (tail). Let R be a B-segment. If R contains a tail vertex
x_j (j>=4) and a diamond vertex, then R's diamond vertices form a
prefix of R ending at x_3, and its tail vertices are x_4..x_k for
some k. If R contains tail vertices and no diamond vertex, R is a
tail interval [x_j..x_k]. Proof: diamond vertices precede tail
vertices in R (no B-edge tail->diamond), and the last diamond vertex
of R must have a B-edge to the first tail vertex; the only diamond
vertex with a B-edge to the tail is x_3->x_4, and the only
B-predecessor of x_j (j>=4) is x_{j-1}. ∎

Lemma 4 (Ham paths). The Ham paths in the full B-graph (ignoring
the A-restriction, i.e. with a=A) are exactly the tau/cut paths
(4n of them) and the 4 hybrid paths
  H1_j: [x_0,x_j,x_3,...,x_{n-1}, 0, x_{3-j}]
  H2_j: [x_{3-j}, 0, x_0,x_j,x_3,...,x_{n-1}]   (j=1,2),
where x_{3-j} is the skipped swap vertex. Total 4n+4.
Proof. Let R be the segment containing x_3 (exactly one of P,Q).
By Lemma 3, R's diamond part ends at x_3 and its tail part is
x_4..x_k for some k (k=3 means no tail beyond x_3). The other
segment S has vertex set = (diamond vertices not in R) union
(tail vertices x_{k+1}..x_{n-1}). S cannot contain both a diamond
vertex and a tail vertex: in S, diamond would precede tail, and
its last diamond vertex would need a B-edge to the first tail
vertex, but the only such edge is x_3->x_4 and x_3 is not in S.
Hence S is diamond-only or tail-only (or empty).
- S diamond-only: then k=n-1 (tail wholly in R). The diamond
  partition (R's diamond part, S) is one of the 20 partitions of
  {x_0..x_3} into two diamond paths (direct check from Lemma 1):
  the tau prefix/suffix partitions, and the hybrid partitions
  ([x_0,x_j,x_3], {x_{3-j}}) in either order. The first give
  tau/cut paths, the second give H1_j/H2_j.
- S tail-only: then all diamond vertices are in R, so R's diamond
  part is a path covering all four diamond vertices, hence by
  Lemma 1 a tau full path [x_0,x_1,x_2,x_3] or [x_0,x_2,x_1,x_3]
  (a hybrid diamond path has only 3 vertices). R is that path
  plus tail x_4..x_k, S is the tail interval x_{k+1}..x_{n-1}:
  a tau/cut path with cut in the tail.
- S empty: R is everything, a tau/cut path with 0 first or last.
This exhausts the cases. The hybrid paths are distinct from tau
paths: their B-set {(x_0,x_j),(x_j,x_3)} union the core chain is
in no single tau's edge set. ∎

In particular, for a diag row, a Ham path in S is present iff its
A-set is contained in a, i.e. it does not use (0,q) or (q,0).
The hybrid A-sets are, for j=1,2 with s_j = x_{3-j} the skipped
vertex,
  H1_j: {(x_{n-1},0), (0,s_j)},   H2_j: {(s_j,0), (0,x_0)},
with B-set Hb_j = {(x_0,x_j),(x_j,x_3)} union the core chain.
These are the only new A-groups beyond the tau/cut groups; the
tau/cut A-groups are listed in §5 below.

## 3. Dead A-edges: q outside {x_0,x_1,x_2} has c=0

Lemma 5. If q = x_j for j>=3, then c_S=0 by a dead A-edge.
Proof. Let q=x_j, j>=3. The hybrid paths use as successor only
x_0 or x_1/x_2, and as predecessor only x_{n-1} or x_1/x_2, so
they cannot use the edges below.
- If j<=n-2: (0,x_{j+1}) is in a (x_{j+1} != q) and lies in no Ham
  path in S. Indeed a Ham path using (0,x_{j+1}) has after-segment
  starting at x_{j+1}; its before-segment must contain x_j (the
  only B-predecessor of x_{j+1}), and must end at x_j, since any
  later vertex of the before-segment would be x_{j+1} or later,
  which are in the after-segment. Hence it would need (x_j,0)=
  (q,0) in a, which is missing; if the before-segment is empty,
  x_j could not be in the after-segment (it precedes x_{j+1}).
- If j=n-1: (x_{n-2},0) is in a and lies in no Ham path. A path
  using it as predecessor has successor y with (0,y) in a; the
  only tau path with predecessor x_{n-2} is the forward cut
  (x_{n-2},x_{n-1}), whose successor is q, needing (0,q) missing;
  wrap paths have predecessor x_{n-1}, hybrid paths have
  predecessor x_{n-1} or x_1/x_2, none is x_{n-2} (n>=5).
Hence by the path-collection formula (an edge of S in no Ham path
is in no collection with union S), c_S=0. ∎
This is the same dead-A argument as at the endpoints; the hybrid
paths do not rescue these edges because their successors and
predecessors lie in {x_0,x_1,x_2,x_{n-1}}.

## 4. Core edges are automatic; inclusion-exclusion over D

Lemma 6. In any A-covering collection (union of A-sets = a), every
core B-edge is covered.
Proof. Let e=(x_j,x_{j+1}), j>=3. A path fails to cover e iff its
cut edge is e (tau forward/wrap with cut e); hybrid paths cover
all core edges. The non-covering tau paths have A-sets contained
in {(x_j,0),(0,x_{j+1}),(x_{n-1},0),(0,x_0)}: at most 4 distinct
A-edges, while |a|=2n-2>=8. An A-covering collection cannot consist
only of non-coverers. ∎

Lemma 7. For F subset of D, let S_F = sum over A-covering
collections C avoiding F (no path in C covers any edge of F) of
(-1)^{|C|+1}. Then c_S = sum_{F subset of D} (-1)^{|F|} S_F.
Proof. For A-covering C, let U(C) be the diamond edges it covers.
By Lemma 6, union(C)=S iff U(C)=D, and
1_{U=D} = sum_{F subset of D\U} (-1)^{|F|}. Summing
(-1)^{|C|+1} over A-covering C and swapping sums gives the
formula. ∎

## 5. A-groups

Write E_0=(0,x_0), E_1=(x_0,0), E_2=(0,x_1), E_3=(x_1,0),
E_4=(0,x_2), E_5=(x_2,0), E_6=(0,x_3), E_7=(x_{n-1},0).
The A-groups (paths grouped by A-set), with their diamond B-sets,
are:
  G0:    A {E_0},            B_d P or P' (2 paths)
  G1_pi: A {E_1,E_2},        B_d {(x_1,x_2),(x_2,x_3)}
  G1_pi':A {E_1,E_4},        B_d {(x_2,x_1),(x_1,x_3)}
  G2_pi: A {E_3,E_4},        B_d {(x_0,x_1),(x_2,x_3)}
  G2_pi':A {E_5,E_2},        B_d {(x_0,x_2),(x_1,x_3)}
  G3_pi: A {E_5,E_6},        B_d {(x_0,x_1),(x_1,x_2)}
  G3_pi':A {E_3,E_6},        B_d {(x_0,x_2),(x_2,x_1)}
  Gj (4<=j<=n-1): A {(x_{j-1},0),(0,x_j)}, B_d P or P' (2 paths)
  Last:  A {E_7},            B_d P or P' (2 paths)
  W:     A {E_7,E_0},        B_d: the 8 types in §6 below (2(n-1) paths)
  H1_1:  A {E_7,E_4},        B_d {(x_0,x_1),(x_1,x_3)}
  H1_2:  A {E7,E2},          B_d {(x_0,x_2),(x_2,x_3)}
  H2_1:  A {E_5,E_0},        B_d {(x_0,x_1),(x_1,x_3)}
  H2_2:  A {E_3,E_0},        B_d {(x_0,x_2),(x_2,x_3)}
A group is present for a diag row q iff its A-set is contained
in a, i.e. contains neither (0,q) nor (q,0). The Gj groups
(j>=4) are present for all q in {x_0,x_1,x_2}, and (0,x_j) is
covered only by Gj, so Gj is mandatory in every A-covering
collection. A group with m>=1 surviving paths, if chosen, contributes
sum over its nonempty path-subsets of (-1)^{|U|} = -1 to the
factorisation in §6; if chosen it is counted as one group.

## 6. Reduction to F subset of P or P'

The W B_d types are
  {(x_1,x_2),(x_2,x_3)}, {(x_0,x_1),(x_2,x_3)},
  {(x_0,x_1),(x_1,x_2)}, P,
  {(x_2,x_1),(x_1,x_3)}, {(x_0,x_2),(x_1,x_3)},
  {(x_0,x_2),(x_2,x_1)}, P'.
Hence a group with B_d P or P' (G0, Last, Gj) survives F iff F
is disjoint from P or disjoint from P', i.e. iff F subset of P'
or F subset of P. (W survival is different -- e.g. F={(x_0,x_1),
(x_0,x_2)} hits both sides but the W type {(x_1,x_2),(x_2,x_3)}
is disjoint from it -- but W survival is not used in Lemma 8;
only Gj death is. For F subset of one side, W does survive,
via a type on the other side.)

Lemma 8. If F is not contained in P and not contained in P',
then S_F=0. If F is contained in one side, each Gj contributes
a factor -1, and S_F = (-1)^{n-3} H_F, where H_F is the sum over
choices of diamond groups (each chosen group contributing -1)
whose A-sets cover all diamond A-edges in a.
Proof. If F hits both P and P', every Gj path (B_d P or P')
is deleted, so Gj is empty; but (0,x_j) (j>=4) is covered only
by Gj, so no A-covering collection avoiding F exists.
Otherwise each Gj has a surviving path, is mandatory, and its
nonempty-subset sum is -1 (m=1 or 2). The Gj groups (n-4 of
them) are independent of the diamond groups (their A-edges are
unique to them), so S_F = - (-1)^{n-4} H_F = (-1)^{n-3} H_F,
the outer minus being (-1)^{|C|+1}. ∎
This uses n>=5: there is at least one Gj (j=4), which is what
forces F to one side. At n=4 there is no Gj and the lemma fails;
that is the v=5 exception.

Hence, with F=empty counted once,
  c_S = (-1)^{n-3} * [ sum_{F subset of P} (-1)^{|F|} H_F
                     + sum_{F subset of P', F nonempty} (-1)^{|F|} H_F ].

## 7. The H_F computation

For a group, "survives F" means at least one of its paths has
B_d disjoint from F. For a singleton group this is F not
containing either of its two B_d edges; for G0/Last/Gj it is
F subset of one side (already assumed); for W it is as in §6.
H_F = sum over T, a set of surviving present diamond groups whose
A-sets cover all diamond A-edges in a, of (-1)^{|T|}.

Lemma 9 (impossible). If some needed A-edge is covered by no
surviving present group, H_F=0.
Lemma 10 (redundant toggle). Let M be the set of mandatory
groups (sole coverer of some needed edge). If M already covers
all needed edges, the covering sets are exactly M union U for U
an arbitrary subset of the other surviving groups, so
H_F = (-1)^{|M|} (1-1)^{#optional} = 0 if any optional group
survives, and = (-1)^{|M|} if none does.
Proof of Lemma 10: every covering set must contain M, and every
superset of M covers. ∎

The remaining work is the 15 values of F (8 in P, 7 more in P')
for each of q=x_0,x_1,x_2. Their classification is in Appendix A:
32 cases are Lemma 9 (with the uncovered edge named), 4 cases are
Lemma 10, and 9 cases are direct computations, listed in §8.
In every direct case H_F=1, and the direct cases are exactly:
  q=x_0: F=empty, F={(x_1,x_2)}, F={(x_2,x_1)};
  q=x_1: F=empty, F={(x_2,x_3)}, F={(x_0,x_2)};
  q=x_2: F=empty, F={(x_0,x_1)}, F={(x_1,x_3)}.
For each of these, (-1)^{|F|} H_F is +1 for F empty and -1 for
each singleton, so for every q in {x_0,x_1,x_2},
  sum_F (-1)^{|F|} H_F = 1 - 1 - 1 = -1,
and therefore c_S = (-1)^{n-3} * (-1) = (-1)^{n-2} = (-1)^n = sigma.
This proves the theorem for q in the support; Lemma 5 gives
c_S=0 for q outside it. ∎

## 8. The nine direct computations

Notation: in each case, groups are named as in §5; "mandatory"
means sole coverer of some needed edge among the surviving groups.

(a) q=x_1 and q=x_2 (symmetric; do q=x_1). Present surviving
groups for F=empty, {(x_2,x_3)} and {(x_0,x_2)} are the same:
G0, G1_pi', G3_pi, Last, W, H1_1, H2_1 (for F={(x_2,x_3)} and
{(x_0,x_2)} this is because every present group's B_d is
disjoint from the singleton, or survives via its other side;
e.g. G0/Last survive via P'). Mandatory groups are G1_pi'
(sole coverer of E_1) and G3_pi (sole coverer of E_6); they
cover E_1,E_4,E_5,E6. Remaining need is {E_0,E_7}, remaining
groups (restricted to that need) are G0 {E_0}, Last {E_7},
W {E_0,E_7}, H1_1 {E_7}, H2_1 {E_0}. Split on W:
  - W chosen: it covers both, the other four groups are
    redundant, sum (1-1)^4 = 0.
  - W not chosen: need at least one of {G0,H2_1} and at least
    one of {Last,H1_1}: sum = (-1)*(-1) = +1, where each factor
    is the nonempty-subset sum of a 2-group pair.
Hence the remaining sum is 1, and H_F = (-1)^2 * 1 = 1.
The q=x_2 case is the pi<->pi' swap of this, with mandatory
G1_pi, G3_pi' and remaining groups G0, Last, W, H1_2, H2_2.

(b) q=x_0, F=empty. Present groups: G2_pi, G2_pi', G3_pi,
G3_pi', Last, H1_1, H1_2; no group is mandatory. Split on
whether H1_1 and H1_2 are chosen:
  - If at least one of H1_1, H1_2 is chosen, Last (whose only
    edge E_7 is covered by that H1) is redundant: toggling Last
    cancels the sum, contribution 0.
  - If neither is chosen, then G2_pi is mandatory for E_4,
    G2_pi' for E_2, Last for E_7; remaining need is E_6,
    covered by G3_pi and/or G3_pi': nonempty-subset sum -1.
    Contribution: (-1)^3 * (-1) = +1.
Hence H_empty = 1.

(c) q=x_0, F={(x_1,x_2)}. Surviving present groups: G2_pi,
G2_pi', G3_pi', Last, H1_1, H1_2. Mandatory: G2_pi' (sole
for E_5) and G3_pi' (sole for E_6); they cover E_2,E_3,E_5,E_6.
Remaining need {E_4,E_7}, remaining groups G2_pi, Last, H1_1,
H1_2. Split on H1_1:
  - H1_1 chosen: it covers both remaining edges, the other
    three groups are redundant, sum 0.
  - H1_1 not chosen: G2_pi is mandatory for E_4, and E_7
    needs Last or H1_2: nonempty-subset sum -1. Contribution:
    (-1)^3 * (-1) = +1, where (-1)^3 is the weight of the three
    mandatory groups G2_pi', G3_pi', G2_pi.
Hence H_F = 1.

(d) q=x_0, F={(x_2,x_1)}. Symmetric to (c) with pi<->pi':
mandatory G2_pi, G3_pi, split on H1_2, remaining need
{E_2,E_7}, H_F = 1.

## 9. Where n>=5 is used; the v=5 exception

The proof uses n>=5 in exactly two places: (i) |a|=2n-2>=8 in
Lemma 6, so an A-covering collection cannot consist only of the
at most 4 A-edges of core-non-covering paths; (ii) there is at
least one Gj group (j=4), which forces F to one side in Lemma 8.
At n=4 there is no Gj, no core edge, and the inclusion-exclusion
has more surviving F, and indeed (c) is false at v=5 (diag
support at i=1 is {L,R} only). The hybrid enumeration itself
(Lemmas 1-4) is valid at n=4 as well; it is the group computation
that changes. The v=5 case is closed by brute force, as recorded
in thick_closed_form.md.

## 10. Verification (checks, not part of the proof)

- Ham-path classification (Lemma 4) checked against DFS
  enumeration of Ham paths in S for 5 random pi at v=6 and v=7
  (all diag q) and 3 random pi at v=8 (all diag q): 0 mismatches.
- c_S checked by exact path-collection DP over the DFS path
  list for the same cases: c=sigma for q in {pi_0,pi_1,pi_2},
  c=0 otherwise, 0 bad.
- The H_F table (Appendix A) checked by direct enumeration
  over subsets of the 13 diamond groups (8192 subsets per F):
  H_F=1 for the nine direct cases in §8 and H_F=0 for all
  other F subset of P or P', for each q. The analytic
  classification in Appendix A agrees with that enumeration
  in every case.

## Appendix A. H_F table

Groups and A-sets are as in §5. E_0=(0,x_0), E_1=(x_0,0),
E_2=(0,x_1), E_3=(x_1,0), E_4=(0,x_2), E_5=(x_2,0),
E_6=(0,x_3), E_7=(x_{n-1},0). Diamond edges are written
ij for (x_i,x_j). "A" = Lemma 9, with the uncovered needed
edge(s) named; "B" = Lemma 10, with mandatory groups and
optional groups named; "DIRECT" = §8.

q=x_0 (need E_2,E_3,E_4,E_5,E_6,E_7):
  F=[]: DIRECT (mand [])
  F=[01]: A, uncovered [E_4]
  F=[12]: DIRECT (mand [G2_pi', G3_pi'])
  F=[23]: B, mand [G2_pi', G3_pi', H1_1], optional [G3_pi, Last]
  F=[01,12]: A, uncovered [E_4]
  F=[01,23]: A, uncovered [E_4]
  F=[12,23]: B, mand [G2_pi', G3_pi', H1_1], optional [Last]
  F=[01,12,23]: A, uncovered [E_4]
  F=[02]: A, uncovered [E_2]
  F=[13]: B, mand [G2_pi, G3_pi, H1_2], optional [G3_pi', Last]
  F=[21]: DIRECT (mand [G2_pi, G3_pi])
  F=[02,13]: A, uncovered [E_2]
  F=[02,21]: A, uncovered [E_2]
  F=[13,21]: B, mand [G2_pi, G3_pi, H1_2], optional [Last]
  F=[02,13,21]: A, uncovered [E_2]

q=x_1 (need E_0,E_1,E_4,E_5,E_6,E_7):
  F=[]: DIRECT (mand [G1_pi', G3_pi])
  F=[01]: A, uncovered [E_5, E_6]
  F=[12]: A, uncovered [E_6]
  F=[23]: DIRECT (mand [G1_pi', G3_pi])
  F=[01,12]: A, uncovered [E_5, E_6]
  F=[01,23]: A, uncovered [E_5, E_6]
  F=[12,23]: A, uncovered [E_6]
  F=[01,12,23]: A, uncovered [E_5, E_6]
  F=[02]: DIRECT (mand [G1_pi', G3_pi])
  F=[13]: A, uncovered [E_1, E_4]
  F=[21]: A, uncovered [E_1]
  F=[02,13]: A, uncovered [E_1, E_4]
  F=[02,21]: A, uncovered [E_1]
  F=[13,21]: A, uncovered [E_1, E_4]
  F=[02,13,21]: A, uncovered [E_1, E_4]

q=x_2 (need E_0,E_1,E_2,E_3,E_6,E_7):
  F=[]: DIRECT (mand [G1_pi, G3_pi'])
  F=[01]: DIRECT (mand [G1_pi, G3_pi'])
  F=[12]: A, uncovered [E_1]
  F=[23]: A, uncovered [E_1, E_2]
  F=[01,12]: A, uncovered [E_1]
  F=[01,23]: A, uncovered [E_1, E_2]
  F=[12,23]: A, uncovered [E_1, E_2]
  F=[01,12,23]: A, uncovered [E_1, E_2]
  F=[02]: A, uncovered [E_3, E_6]
  F=[13]: DIRECT (mand [G1_pi, G3_pi'])
  F=[21]: A, uncovered [E_6]
  F=[02,13]: A, uncovered [E_3, E_6]
  F=[02,21]: A, uncovered [E_3, E_6]
  F=[13,21]: A, uncovered [E_6]
  F=[02,13,21]: A, uncovered [E_3, E_6]

Each row is checkable from §5: a group survives F iff one of
its B_d sets is disjoint from F (for W, iff one of its 8 B_d
types is disjoint from F), and a group is present iff its A-set
contains neither (0,q) nor (q,0).
