# Endpoint statements (a)(b) for thickened pi-columns: PROVED in general for v>=6; (c) OPEN with a precise obstruction

Notation: v>=6, n=v-1>=5, pi an ordering of {1..n}, L=pi_0, M=pi_{n-3},
Q=pi_{n-2}, R=pi_{n-1}, W={Q,R}, sigma=(-1)^{v+1}=(-1)^n.
b_pi = Ham-path edges of pi on {1..n}; pi' = pi with positions i,i+1 swapped;
b_{pi,i}=b_pi union b_{pi'}. Rows at k=2v-4: a=A\s, A={(0,j),(j,0):1<=j<=n},
|s|=2, s subset of A\{e}, e=(0,1). S=a union b_{pi,i}.
c_S = c_S(P_e) = sum over nonempty collections C of Ham paths contained in S
with union(C)=S of (-1)^{|C|+1} (path-collection formula; c_S(P_e)=c_S(H_v)
since e in S). This file proves (a) and (b) in general and states exactly
where (c) breaks.

## 0. Statements

(a) i=n-2: Supp (diag+pure) is exactly the pure-in row s={Q,R}, value sigma.
(b) i=0: Supp is exactly the pure-out row s={L,pi_1} (i.e. {pi_0,pi_1}),
    value sigma (empty if that pair contains 1, i.e. is not a row).
(c) i=1: diag Supp is exactly {pi_0,pi_1,pi_2}, value sigma.
    **NOT proved here.** See Section 6 for the precise obstruction.

v=5 (n=4) is a genuine exception and is closed by brute force (already known);
all arguments below use n>=5, in particular |a|=2n-2>=8.

## 1. Path enumeration at the endpoints (i=0 and i=n-2) — EXACT

Lemma 1. For i in {0,n-2}, the Ham paths in S are exactly, for tau in
{pi,pi'}: forward insertions tau[0..k-1],0,tau[k..n-1] (k=0..n) and wrap
insertions tau[k..n-1],0,tau[0..k-1] (k=1..n-1), whose A-edges lie in a.

Proof sketch. A B-segment of a Ham path is a directed path in b. Its vertex
set is a contiguous interval of pi-indices, because every B-edge joins
vertices whose pi-indices differ by 1, except the diamond edges, which join
indices in {n-3,n-2,n-1} (i=n-2) or {0,1,2} (i=0). At the endpoint diamond
the switch is forced: for i=n-2, vertices before M have a unique B-out-neighbour;
M has out-neighbours Q (pi) and R (pi'); Q's only B-out-neighbour is R (pi)
(Q is last in pi'), and R's only B-out-neighbour is Q (pi') (R is last in pi).
Hence any directed B-path is a subpath of pi or of pi'. The two B-segments
partition the index interval, so one is a prefix and the other a suffix:
forward or wrap form. The i=0 case is the same argument at the start of the
order. (Verified exact: 0 mismatches vs brute-force permutations over all
diag/pure rows at v=7,8, for i=0 and i=n-2.)

In particular a path is determined by (tau, cut), its A-set is
{(pred,0),(0,succ)} (forward cut), {(last,0),(0,first)} (wrap),
{(0,first)} (0 first), or {(last,0)} (0 last), and its B-set is tau's
B-edges minus its cut edge (or all of them if there is no cut).

## 2. Dead A-edges — kills all rows except the special / cancellation ones

Lemma 2. If some edge of S lies in no Ham path in S, then c=0.
(Immediate from the path-collection formula: no collection's union is S.)

An A-edge (0,y) can be used only as 0's successor: in a path whose
predecessor x has (x,0) in a and (x,y) is a B-adjacency (tau-consecutive
or the wrap pair). An A-edge (x,0) can be used only as 0's predecessor,
with successor y such that (0,y) is in a. From Lemma 1, at i=n-2:

- Pure-in s={(x,0),(z,0)}: (0,y) is dead unless s={Q,R}. Indeed for
  y=pi_k, 1<=k<=n-3, the unique predecessor is pi_{k-1}; (0,y) is dead iff
  pi_{k-1} in s. For y=Q the predecessors are M (pi) and R (pi'); dead iff
  {x,z}={M,R}. For y=R the predecessors are Q and M; dead iff {x,z}={M,Q}.
  Hence no dead (0,y) iff s is a 2-subset of {M,Q,R} different from {M,R}
  and {M,Q}, i.e. s={Q,R}. ((x,0)-edges are never dead for pure-in: their
  successors' (0,succ) is always in a, and Q,R are rescued by the
  last-singleton paths.)
- Pure-out s={(0,y),(0,z)}: symmetrically, no dead (x,0) iff
  s in {{L,Q},{L,R}}. Indeed for x=pi_k, k<=n-4, the unique successor is
  pi_{k+1}; (x,0) is dead iff pi_{k+1} in s, so s must avoid {pi_1..M};
  x=M has successors Q,R (dead iff s={Q,R}); x=Q has successors R,M.
  So s subset of {L,Q,R}, s != {Q,R}. ((0,y)-edges are never dead for
  pure-out.)
- Diag s={(0,q),(q,0)}: no dead A-edge iff q in {Q,R}. Indeed (0,y) is
  dead iff q=pi_{k-1} for some k<=n-3, i.e. q in {pi_0..pi_{n-4}};
  (x,0) is dead iff q=pi_{k+1} for some k<=n-4, i.e. q in {pi_1..pi_{n-3}}.
  The union is all vertices except Q,R.

So at i=n-2, c=0 by Lemma 2 for every diag/pure row except:
pure-in s={Q,R}; diag q in {Q,R}; pure-out s in {{L,Q},{L,R}}.
The same argument at i=0 gives the mirror statement (used for (b)).

## 3. Core B-edges are automatic; inclusion-exclusion over the diamond

Let D={(M,Q),(Q,R),(M,R),(R,Q)} be the four diamond B-edges at i=n-2.
The other B-edges are the core edges (pi_j,pi_{j+1}), j<=n-4.

Lemma 3. In any A-covering collection (union of A-sets = a), every core
B-edge is covered.
Proof. Let e=(pi_j,pi_{j+1}), j<=n-4. A path fails to cover e iff its cut
edge is e: the two forward paths in group Gj and the wrap paths with cut j.
Their A-sets are contained in {(pi_j,0),(0,pi_{j+1}),(R,0),(Q,0),(0,L)}:
at most 5 distinct A-edges, while |a|=2n-2>=8. An A-covering collection
cannot consist only of paths not covering e. Hence some path in it covers e.

Lemma 4. For F subset of D, let S_F = sum_{C A-covering, C avoids F}
(-1)^{|C|+1}, where C avoids F if no path in C covers any edge of F.
Then c = sum_{F subset of D} (-1)^{|F|} S_F.
Proof. For an A-covering C, let U(C) be the diamond edges it covers.
By Lemma 3, union(C)=S iff U(C)=D. And 1_{U=D} =
sum_{F subset of D\U} (-1)^{|F|}. Summing (-1)^{|C|+1} over A-covering C
and swapping the sums gives the formula.

A-groups: paths grouped by A-set. At i=n-2 the groups are
G_{-1}: A {(0,L)} (2 paths); Gj, j=0..n-4: A {(pi_j,0),(0,pi_{j+1})} (2);
G_{n-3}^{pi}: A {(M,0),(0,Q)} (1); G_{n-3}^{pi'}: A {(M,0),(0,R)} (1);
G_{n-2}^{pi}: A {(Q,0),(0,R)} (1); G_{n-2}^{pi'}: A {(R,0),(0,Q)} (1);
Last^{pi}: A {(R,0)} (1); Last^{pi'}: A {(Q,0)} (1);
W^{pi}: A {(R,0),(0,L)} (n-1 wrap paths); W^{pi'}: A {(Q,0),(0,L)} (n-1).
A group with two paths {pi,pi'} and no other restriction contributes
sum (-1)^{|choice|} = -1-1+1 = -1 over its nonempty choices. A wrap group
with m paths contributes sum_{U} (-1)^{|U|} = (1-1)^m = 0 over all subsets
and -1 over nonempty subsets. A singleton group contributes -1 if present.

## 4. The three remaining cases at i=n-2

(A1) Pure-in special, s={Q,R}. Present paths are forward only (wrap and
last paths have A containing (Q,0) or (R,0), hence are absent). Groups:
G_{-1}, Gj (j=0..n-4), each 2 paths; P_Q=G_{n-3}^{pi} and P_R=G_{n-3}^{pi'},
both present and mandatory (unique coverers of (0,Q) and (0,R)).
- S_empty = -[(-1)^{n-2} * (+1)] = (-1)^{n-1}: (-1)^{n-2} is the product
  over the n-2 two-path groups, (+1)=(-1)^2 for the two mandatory paths,
  outer minus from (-1)^{|C|+1}.
- F={(M,Q)}: deletes pi paths except P_Q (whose cut is (M,Q)). Groups
  become pi'-only, each -1; mandatory pair still present. S = (-1)^{n-1}.
- F={(M,R)}: symmetric. S = (-1)^{n-1}.
- F={(Q,R)}: P_Q covers (Q,R) and is mandatory, so no A-covering
  collection avoids it: S=0. Similarly F={(R,Q)} via P_R.
- |F|>=2: if F contains (Q,R) or (R,Q), S=0 as above; if
  F={(M,Q),(M,R)}, Gj groups have no allowed paths (pi deleted by (M,Q),
  pi' deleted by (M,R)) but Gj is mandatory: S=0.
Hence c = S_empty - S_{(M,Q)} - S_{(M,R)} = (-1)^{n-1} - (-1)^{n-1}
- (-1)^{n-1} = -(-1)^{n-1} = (-1)^n = sigma. This proves the nonzero
part of (a); the zero part is Lemma 2.

(A2) Diag q=R (q=Q follows by swapping pi<->pi', Q<->R). Present groups:
G_{-1} (2), Gj (2, j<=n-4), A_{n-3}=G_{n-3}^{pi} (1, mandatory for
(M,0),(0,Q)), Last^{pi'} (1, A {(Q,0)}), W^{pi'} (n-1 paths,
A {(Q,0),(0,L)}). A-cover: Gj nonempty, A_{n-3} present, (0,L) covered
by G_{-1} or W, (Q,0) covered by Last or W.
- S_empty: Gj product (-1)^{n-3}, A_{n-3} (-1), and
  H = sum over (G_{-1},Last,W) satisfying the two covering conditions = 1:
  if W nonempty the sum is 0 (sum over G_{-1} of (-1)^{|.|} is 0);
  if W empty, G_{-1} nonempty and Last present contribute (-1)(-1)=+1.
  So S_empty = -[(-1)^{n-3} * (-1) * 1] = (-1)^{n-1}.
- F={(M,Q)}: pi paths deleted except A_{n-3} (cut (M,Q)). Gj become
  pi'-only (-1 each); the (G_{-1},Last,W) factor is again 1 (same case
  split, with G_{-1} in {empty,{pi'}}). S = (-1)^{n-1}.
- F={(M,R)}: pi' paths deleted except the wrap path W* with cut (M,R).
  Last is deleted (it covers (M,R)), so (Q,0) forces W={W*}; G_{-1} is
  free (empty or {pi}), and its two choices have weights summing to 0,
  all other groups forced. S=0. F={(R,Q)} is symmetric. S=0.
- F={(Q,R)}: A_{n-3} covers (Q,R) and is mandatory. S=0.
- |F|>=2: contains (Q,R) => 0; {(M,Q),(M,R)} or {(M,Q),(R,Q)}: Gj
  groups have no allowed paths, mandatory => 0; {(M,R),(R,Q)}: every
  wrap path covers at least one of the two, Last is deleted, so (Q,0)
  cannot be covered => 0.
Hence c = S_empty - S_{(M,Q)} = 0.

(A3) Pure-out s={L,Q} (s={L,R} by the same swap). Present paths are
forward only (wrap paths have A containing (0,L), absent). Groups:
Gj (j=0..n-4, 2 paths); H1=G_{n-3}^{pi'} (1, A {(M,0),(0,R)}, mandatory
for (M,0)); H2=G_{n-2}^{pi} (1, A {(Q,0),(0,R)}); S_R=Last^{pi} (1,
A {(R,0)}, mandatory); S_Q=Last^{pi'} (1, A {(Q,0)}). A-cover: Gj
nonempty, H1 and S_R present, H2 or S_Q (for (Q,0)).
- S_empty: Gj product (-1)^{n-3}, H1 (-1), S_R (-1), (H2,S_Q) choices
  sum -1 (present/absent, absent/present, both: -1-1+1). Total product
  (-1)^n, outer minus gives (-1)^{n-1}.
- F={(M,R)}: pi' paths covering (M,R) deleted: Gj pi' deleted, S_Q
  deleted; H1 is allowed (its cut is (M,R)). (Q,0) then forces H2
  present. All groups forced to single choices: S = (-1)^{n-1}.
- F={(M,Q)}: S_R covers (M,Q) and is mandatory for (R,0). S=0.
- F={(Q,R)}: S_R covers (Q,R) and is mandatory. S=0.
- F={(R,Q)}: H1 covers (R,Q) and is mandatory for (M,0). S=0.
- |F|>=2: any F containing (M,Q), (Q,R) or (R,Q) is 0 by the same
  mandatory argument; the only other pair is {(M,R)} alone, already
  counted (pairs containing (M,R) and one of the above are 0).
Hence c = S_empty - S_{(M,R)} = 0.

Together with Lemma 2, this proves (a) in full for every v>=6.

## 5. (b) follows from (a) by edge reversal

Reverse every edge of S. This sends b_{pi,0} to b_{rev(pi),n-2} (rev(pi)
is pi reversed; the swap at position 0 becomes a swap at position n-2),
and sends a pure-out row s={(0,y),(0,z)} to the pure-in row
s'={(y,0),(z,0)}. H_v is invariant under reversal, and
c_S(P_e)=c_S(H_v) when e in S. For a pure-out row, a contains both
(0,1) and (1,0), so rev(S) contains e, and
c_{a union b_{pi,0}} = c_{rev(S)}(H_v) = c_{a' union b_{rev(pi),n-2}}.
By (a) applied to rev(pi), this is sigma iff {y,z} is the swap pair of
rev(pi) at n-2, i.e. {pi_1,pi_0} = W_0(pi); it is empty (not a row) if
that pair contains 1. This is (b).

## 6. (c) is OPEN: the obstruction is hybrid B-segments at interior i

At i=1 the path enumeration of Lemma 1 is FALSE. A directed B-segment
may follow pi up to the first swap vertex, then take a pi' edge, skipping
the other swap vertex into the other segment: a hybrid segment, a subpath
of neither pi nor pi'. Examples (v=6, pi=(1,2,3,4,5), diag q=2):
brute force finds 18 Ham paths in S, the tau/cut enumeration only 16;
the extra paths are (1,2,4,5,0,3) and (3,0,1,2,4,5), with B-set
{(1,2),(2,4),(4,5)} and new A-pairs {(5,0),(0,3)} and {(3,0),(0,1)}.
At v=7,8 the tau/cut enumeration misses paths for i=1 diag rows in
300/300 and 210/210 random tests, while at i=0 and i=n-2 it is exact
(0 mismatches over all diag/pure rows at v=7,8).

What survives for (c):
- The dead-A part is unaffected: the possible predecessors/successors of
  0 are the same, because B-edges into a vertex are exactly its tau
  predecessors (at most two, both tau edges). So diag q not in
  {pi_0,pi_1,pi_2} still has c=0 by a dead A-edge (checked: at v=6 every
  c=0 diag entry at i=1 has a dead edge in the full brute path set).
- The statement itself is true: verified with the full brute path set
  at v=6 (diag support exactly {pi_0,pi_1,pi_2}, value sigma) and at
  v=7 (closed form, exact C code, prior work) and at v=8 (15/15 random
  diag cases by exact path-collection DP over the full brute path list).
- The inclusion-exclusion table computed from tau/cut paths alone is
  unchanged when hybrid paths are included at v=6 (same surviving
  F: empty and the two critical singletons, the cut edges of the two
  mandatory singleton paths), which suggests hybrid paths do not change
  the sums, but this is NOT proved in general.

Precise remaining lemma for (c): enumerate the hybrid A-pairs at i=1
(they are the cut pairs of hybrid orders, e.g. (pi_3,pi_2) and
(pi_{n-1},pi_2) at the two ends of a hybrid segment), add the resulting
hybrid A-groups to the group computation of Sections 3-4, and show the
inclusion-exclusion sums S_F are Asum for F in {empty,{e1},{e2}} (e1,e2
the cut edges of the two mandatory singleton paths for the given q) and
0 otherwise. Until that is done, (c) is open in general, and with it
the diagonal+pure half of k=2v-4 in general (mixed rows and k=2v-3 are
already closed; (a) and (b) here close the endpoint columns).

## 7. Status

- (a) PROVED for all v>=6 (Sections 1-4). Verified against exact data
  at v=6 (0 bad, thick_v6_k8.npy) and v=7,8 (random pi, S_F pattern
  identical: Asum=(-1)^{n-1}; special pure-in surviving singletons
  {(M,Q),(M,R)}; diag/pure-out surviving singleton one of {(M,Q),(M,R)}).
- (b) PROVED for all v>=6 (Section 5, reversal from (a)).
- (c) OPEN in general (Section 6). Statement verified at v=6,7,8 by
  exact computation; proof blocked by hybrid B-segments at interior i.
- Lemma M for all v>=5, transfer (b), (H), P!=NP: still open, unchanged.
