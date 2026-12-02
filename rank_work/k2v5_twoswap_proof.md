# k = 2v-5 of Lemma M: dead-A lemma PROVED, two-diamond classification PROVED, position rule / Gram still open

## Status at a glance

- PROVED in general (this file): (1) the dead-A lemma for one-swap
  thickened columns on pure rows (§1); (2) the two-diamond block-path
  classification, the jump lemma (§2); (3) the two-diamond Ham-path
  classification for interior blocks, cases (a)–(f) (§3).
- BUILT (this file): an exact two-diamond DP for c_S at v=8
  (`twoswap_dp.py`, collection DP over Ham paths, ~15k states),
  first v=8 test of k=2v-5 pure rows (§4).
- NOT proved: the position rule for pure rows on two-swap columns
  (§5, precise obstruction), hence no general leaf/Gram proof of
  pure independence, hence k=2v-5 in general remains open.
  Lemma M for all v≥5, transfer (b), (H), P≠NP: still open, unchanged.

Notation: v≥5, n=v-1, e=(0,1), A = edges incident to 0, |A|=2n.
Rows at k=2v-5 are a = A\s, |s|=3, s⊂A\{e}. Pure-in3:
s={(x,0),(z,0),(w,0)}; pure-out3: s={(0,y),(0,z),(0,w)}.
Write M for the set of 3 missing vertices (incoming for pure-in,
outgoing for pure-out). pi is an ordering of {1..n}, x_j=pi_j.
b_{pi,i} = b_pi ∪ b_{pi'} (one swap at position i, pi' = pi with
positions i,i+1 swapped). b_{pi,i,j} = union of the 4 path edge
sets from swapping at i, at j, at both, at neither.
S = a ∪ b. c_S = c_S(P_e) = Σ over nonempty collections C of Ham
paths in S with union(C)=S of (-1)^{|C|+1} (path-collection formula).
An edge of S in no Ham path in S is in no such collection, so
c_S=0 (dead-edge lemma, immediate from the formula).
Relabelling: in §1–§3 we relabel the vertices 1..n by pi order,
so pi becomes the identity (1,2,…,n) and M, i, j become subsets /
positions in that order. All statements are invariant under this
relabelling.

---

## §1. Dead-A lemma for one-swap pure rows — PROVED in general

Theorem 1. Let v≥5 (n≥4), pi any ordering, i any swap position,
and a a pure row at k=2v-5 (pure-in or pure-out). Then
c_{a ∪ b_{pi,i}} = 0. In fact some A-edge of S is dead (in no Ham
path in S).

The counting argument in earlier drafts was wrong (it used
|I_a|=1; in fact pure-in leaves |I_a|=n-3 incoming edges, so the
successor bound 2|I_a|+1 exceeds n). The proof below uses the
diamond-predecessor structure instead, as suggested in
k2v5_twoswap.md §5(c).

Lemma 1.1 (B-Hamiltonian paths). The directed Hamiltonian paths
of the B-graph b_{pi,i} (on vertices 1..n) are exactly pi and pi'.
Proof. A directed B-path is a subpath of pi or of pi', or a hybrid
path that skips exactly one swap vertex inside the diamond and
then follows the tail (same argument as thick_c_proof.md Lemma 2,
with the diamond at positions i-1..i+2): a B-path that enters the
diamond at its first vertex x_{i-1} and leaves it at x_{i+2} must
use one of the two orders through the diamond or skip one of the
two swap vertices; a path starting inside the diamond or in the
tail is a subpath of a tau. A hybrid path therefore contains only
3 of the 4 diamond vertices, so it cannot be Hamiltonian. A tau
subpath covering all vertices is the whole tau. ∎
Verified: 0 mismatches vs DFS enumeration, 20 random (pi,i) at
each of v=6,7,8.

Lemma 1.2 (dead-edge criterion, pure-in). Let M be the missing
incoming vertices, Pred_b(y) = {u : (u,y) ∈ b_{pi,i}}. If
y ∉ Starts and Pred_b(y) ⊆ M, where Starts = {pi_0} ∪ {pi_1 if
i=0} are the starts of pi, pi', then (0,y) ∈ a is dead.
Proof. (0,y) ∈ a since pure-in keeps all outgoing edges. A Ham
path using (0,y) either starts at 0, in which case its after-
segment is a B-Hamiltonian path starting at y, so y ∈ Starts by
Lemma 1.1 — excluded; or it uses (0,y) as a successor edge, in
which case its predecessor u satisfies (u,0) ∈ a, i.e. u ∉ M,
and (u,y) ∈ b, i.e. u ∈ Pred_b(y) ⊆ M — impossible. ∎

Lemma 1.3 (a dead y exists). For every pi, i, M ⊂ {1..n},
|M|=3, n≥4, there is y ∉ Starts with Pred_b(y) ⊆ M.
Proof (pi = identity after relabelling). Let D be the diamond
vertex set: D = {i,i+1,i+2,i+3} (values) for 1≤i≤n-3,
D = {1,2,3} for i=0, D = {n-2,n-1,n} for i=n-2 (values are
pi-positions +1). Predecessors in b:
- y ∉ D, y>1: Pred_b(y) = {y-1} (unique pi-predecessor).
- y ∈ D, interior i: Pred(i)={i-1}, Pred(i+1)={i,i+2},
  Pred(i+2)={i+1,i}, Pred(i+3)={i+2,i+1} (values; for i=1 the
  first is Pred(1)=∅, but 1 ∈ Starts is excluded anyway).
- i=0: Pred(1)={2}, Pred(2)={1}, Pred(3)={1,2}.
- i=n-2: Pred(n-2)={n-3}, Pred(n-1)={n-2,n}, Pred(n)={n-2}.
Starts = {1}, plus {2} if i=0.
Case 1: some m ∈ M, m<n, has y=m+1 ∉ D ∪ Starts. Then
Pred_b(y)={m} ⊆ M (y ∉ D, y>1), done.
Otherwise every m ∈ M has m=n or m+1 ∈ D or (i=0 and m=1,
giving y=2 ∈ Starts).
Interior 1≤i≤n-3: then M ⊆ P ∪ {n} where
P = {i-1,i,i+1,i+2} ∩ [1,n-1] (the m with m+1 ∈ D).
Let T = {i,i+1,i+2}. If M contains ≥2 elements of T, one of
Pred(i+1)={i,i+2}, Pred(i+2)={i+1,i}, Pred(i+3)={i+2,i+1}
is ⊆ M, with y ∈ {i+1,i+2,i+3}, none a start — done.
Else M contains ≤1 element of T. If i=1, P=T={1,2,3}, so
M ⊆ T ∪ {n} with |M|=3 forces ≥2 elements of T — contradiction.
If i≥2, P ∪ {n} = {i-1} ∪ T ∪ {n}, so M = {i-1,n,t} for some
t ∈ T; then Pred(i)={i-1} ⊆ M, y=i≥2, not a start — done.
i=0: M ⊆ {1,2,n}, so M={1,2,n}; y=3 has Pred(3)={1,2} ⊆ M,
3 ∉ Starts — done.
i=n-2: M ⊆ {n-3,n-2,n-1,n}. If n-2 ∈ M, y=n has
Pred(n)={n-2} ⊆ M — done. Else M={n-3,n-1,n}, y=n-2 has
Pred(n-2)={n-3} ⊆ M, n-2≥2 — done. ∎

Proof of Theorem 1 (pure-in). Lemma 1.3 gives y with
Pred_b(y) ⊆ M, y ∉ Starts; Lemma 1.2 gives (0,y) dead; hence
c_S=0. Pure-out follows by edge reversal (as in
thick_endpoints_proof.md §5): reversing all edges sends
b_{pi,i} to b_{rev(pi), n-2-i} and a pure-out row to a pure-in
row, and H_v is reversal-invariant; the same argument gives a
dead (x,0). ∎

Verification: exhaustive at v=6 — all 120 pi × 4 i × 10 pure-in
triples (4800 cases) and all 1920 pure-out cases have a dead
A-edge, 0 bad; sampled at v=7 (300 pi/i/M each direction), 0 bad.
This closes k2v5_twoswap.md obstruction (c).

---

## §2. Two-diamond block paths — the jump lemma (PROVED)

Fix swaps at positions i, j=i+2 (separated by one pair), and an
interior block: pi positions p..p+5, p≥1, p+6≤n-1, where the
swaps are at positions p+1, p+3. Relabel block vertices
y0..y5 = pi_p..pi_{p+5}. The block B-edges are the 12 edges
  (y0,y1),(y1,y2),(y2,y3),(y3,y4),(y4,y5)   [pi chain]
  (y0,y2),(y2,y1),(y1,y3)                   [swap 1]
  (y2,y4),(y4,y3),(y3,y5)                   [swap 2]
  (y1,y4)                                   [both swaps: the edge
   between the two swap pairs in the both-swapped order]
i.e. the union of the 4 tau orders restricted to the block:
T00=y0y1y2y3y4y5, T10=y0y2y1y3y4y5, T01=y0y1y2y4y3y5,
T11=y0y2y1y4y3y5.

Lemma 2.1 (jump lemma). The directed simple paths in the block
graph are exactly the sequences of distinct vertices such that
consecutive vertices (u,v) satisfy one of: v=u+1, v=u+2,
(u,v)=(y1,y4), or (u,v) is a reversed swap pair (y2,y1) or
(y4,y3); and after a reversed pair the path continues forward
past the pair. There are 82 such paths (18 of length 0 not
counted separately — 82 includes singletons; 28 are hybrid,
i.e. not a subpath of any tau).
Proof. Direct inspection of the 12 edges: the only B-edges
between block vertices are those listed; a consecutive pair in
a directed path must be one of them, and the listed step types
are exactly the edges, written in position coordinates (steps
+1: chain edges; +2: the four skip edges (y0,y2),(y1,y3),
(y2,y4),(y3,y5); +3: only (y1,y4); −1: only the two reversed
swap edges). Conversely every sequence satisfying the step
rules is a directed path, since each step is an edge and
vertices are distinct by construction. The count 82 and the
hybrid count 28 are by DFS enumeration of the 6-vertex digraph
(verified in code, `block_class2.py`: generated-by-rules set =
DFS set). ∎
Corollary: a block path is determined by its vertex set, its
first and last vertices, and the order chosen for each swap pair
fully contained in the set (at most 4 paths per
(start,end,set); the 4 are the taus for the full set).

---

## §3. Two-diamond Ham-path classification (PROVED, interior blocks)

Let the block be as in §2, with prefix vertices pi_0..pi_{p-1}
(a chain) and suffix vertices pi_{p+6}..pi_{n-1} (a chain).
A Ham path in S (a=A_all) has two B-segments P, Q partitioning
{1..n}. Let R be the segment containing y5, S the other segment.

Theorem 3.1. Every Ham path in S arises in exactly one of the
following ways (and every such construction is a Ham path):
(a) S empty; R is a tau (one of the 4 full block paths from y0
    to y5) with all prefix and all suffix vertices. (0 first/last.)
(b) S = prefix head interval pi_0..pi_{i-1} (possibly empty,
    empty = (a)); R = prefix tail pi_i..pi_{p-1} + full block
    path y0→y5 + all suffix. (Cut in the prefix.)
(c) S = suffix tail interval pi_{i}..pi_{n-1} (possibly empty);
    R = all prefix + full block path y0→y5 + suffix head
    pi_{p+6}..pi_{i-1}. (Cut in the suffix.)
(d) S = a block-only path on a nonempty proper subset V_S of
    the block; R = all prefix + block path y0→y5 on the
    complement + all suffix.
(f) S = all prefix + a block path starting at y0 on a subset
    V_S ∋ y0; R = a block path on the complement ending at y5
    + all suffix. (No prefix vertices in R.)
Moreover S cannot contain suffix vertices together with block
vertices, and cannot contain a prefix interval together with
block vertices unless it contains all prefix vertices.
Proof. A B-segment is a directed B-path. Core (prefix/suffix)
vertices have unique B-successors/predecessors (pi edges only),
so a segment's core vertices form intervals, and a segment
containing a suffix vertex must enter the suffix from y5, hence
contains y5 — so S, which does not contain y5, contains suffix
vertices only as a standalone interval (case (c): then R's
suffix part is the head of the suffix chain, S the tail).
A segment containing prefix vertices and block vertices must
enter the block at y0 (the only B-edge from the prefix into the
block is (pi_{p-1}, y0)), and its prefix part must end at
pi_{p-1}; if R also contained prefix vertices, R would need the
same edge into y0, impossible since y0 ∈ S — hence in case (f)
S contains all prefix vertices and R none. If S contains prefix
vertices but no block vertices, S is a head interval of the
prefix (case (b): R's prefix part is the tail interval ending
at pi_{p-1}, which is what connects R to y0). If S contains
block vertices but no core vertices, it is a block path (case
(d): R's block path must run y0→y5 since R contains all prefix
and all suffix). The block paths in each case are exactly those
of Lemma 2.1. The listed constructions are Ham paths by
construction (their two segments partition the vertices and
each is a B-path, and 0 joins them with A-edges). ∎
Note: there is no case (e); the lettering matches the working
notes (case (e), S = block+suffix, is impossible by the y5
argument above).

Verification: the classification, implemented in
`block_class2.py`, reproduces brute-force Ham-path enumeration
(DFS / permutations over A_all ∪ b) exactly — 0 missing, 0 extra
— at v=8 (p=1: 88), v=9 (p=1: 96), v=10 (p=1,2: 104),
v=11 (p=1,2,3: 112), v=12 (p=2,3: 120). Two earlier
implementations of this classification failed in exactly the
ways the proof above rules out (arbitrary prefix/suffix
intervals instead of head/tail intervals, dropping vertices);
the corrected version matches at every tested v and p.

---

## §4. Exact c at v=8: the two-diamond DP

The Möbius method (2^{|S|}, |S| up to 24 at v=8) is too large.
Instead, for a two-swap column b, enumerate the Ham paths in
A_all ∪ b once (72–88 paths at v=8), filter by A-set ⊆ a for
each pure row, and DP over collections: state = (A-mask, B-mask)
of the union so far, value = Σ (-1)^{|C|}; c_S = −dp[full].
States at v=8: ~15k; ~0.2 s per entry. Implemented in
`twoswap_dp.py` (c_from_paths, ham_paths_A, b_of).

First v=8 test (12 random columns, families (0,2),(1,3),(2,4),
(3,5), 3 pi each; 55 pure rows): pure rank 12/55, each column
adds exactly 1 rank, support sizes 1–6, values in {−1,0,1}.
One column is a leaf (support 1: pure-in {1,2,4} at
pi=[2,1,5,6,7,3,4], (0,2)). Saved:
`k11_v8_twoswap_pure.npy` / `.json`.
Larger run (40 random columns, 10 pi per family, seed 7):
final pure rank 39/55. Rank grew by exactly 1 per column for
the first 25 columns (one dependent column at #25), then
continued to 39. Support sizes {1:1, 3:15, 4:12, 5:8, 6:4}.
Four rows had zero support in these 40 columns — pure-in
{2,6,7} and pure-out {3,4,5}, {4,5,6}, {4,5,7} — so no leaf
was found for them in this sample (sampling, not a proof of
non-existence; with ~55+ columns the rank would be expected
to keep growing). One leaf column in this run: pure-in {1,3,5}
at pi=[1,3,6,7,4,2,5], (0,2). Saved:
`k11_v8_twoswap_pure_more.npy` / `.json`.

---

## §5. Precise obstruction: what is NOT proved

(a) Position rule. For pure rows, c_{a ∪ b_{pi,i,j}} is observed
to be a function of (type, i, j, positions of the 3 missing
vertices in pi) only — 0 conflicts at v=6 (separated 57 groups /
1260 entries, adjacent 59 / 1960) and v=7 (120 groups / 750
sampled entries), and the v=8 DP values are consistent with it
(values ±1, sparse support). It is NOT proved. With §§2–3 in
hand, the missing computation is the A-group inclusion-exclusion
over the 12 block edges: let D be the block B-edge set; for
F ⊆ D, S_F is the sum over A-covering collections avoiding F,
and c = Σ_F (−1)^{|F|} S_F (core B-edges are automatic by the
analogue of thick_c_proof Lemma 6, since |a|=2n-3 and the
non-covering paths for a core edge use at most 6 distinct
A-edges). The groups are known (§3 gives every Ham path's
A-set and B-set): at the v=8 example there are 28 A-groups,
including a wrap group with 28 paths. The reduction of S_F to
mandatory/toggle/direct cases (the analogue of thick_c_proof
Appendix A, which had 15 F's for one diamond) has not been
carried out for the 12-edge block: Gj-mandatory forces F to be
disjoint from at least one tau block set, but the surviving F's
still number in the hundreds, and their H_F values as a
function of M ∩ block have not been tabulated. Until that table
is done, §4 of k2v5_twoswap.md is a verified pattern, not a
theorem.
(b) Endpoint blocks. §§2–3 assume an interior block (prefix
and suffix both nonempty). Blocks at p=0 (swaps (0,2)) and at
p=n-6 (swaps (n-4,n-2)) are truncated: the first/last diamond
has 3 vertices, not 4, and the Ham-path classification is
different (in particular the (0,3) family at v=6 has pure rank
0, and the (0,2) family at v=7 has the sparsest supports).
A general proof of pure independence must either handle these
endpoint families separately or use only interior blocks —
but interior blocks exist only for v≥8 (n≥7, p=1 needs
p+6≤n-1, i.e. n≥8, v≥9 for a block with both prefix and
suffix of length ≥1... check: p=1, suffix nonempty needs
n-1 ≥ p+6 = 7, n≥8, v≥9). So v=7,8 need endpoint cases too.
(c) Leaf/Gram. No proof that a leaf column exists for every
pure row for all v≥7, and no Gram PD proof from the position
rule. The v=6 leaves (44 support-1 columns) and the v=8 leaf
above are evidence, not a proof.
(d) Non-pure rows at k=2v-5. One-swap columns close non-pure
rows at v=6 (70/84) and v=7 sampled (135/135), but no closed
form for c on non-pure rows at this k and no Gram PD proof has
been produced (the k=2v-4 analogue needed (D)(I)(O) plus
endpoints; the k=2v-5 analogue is unwritten).

## §6. Status summary

- PROVED (general): dead-A lemma for one-swap pure rows (§1);
  two-diamond block-path jump lemma (§2); two-diamond Ham-path
  classification for interior blocks (§3).
- CLOSED BY COMPUTATION: k=2v-5 at v=6 (two-swap, exact, 84/84);
  at v=7 (one-swap non-pure 135/135 + separated two-swap pure
  30/30, sampled); at v=5 by earlier exact C. At v=8, pure
  rows are NOT yet closed: 40 random two-swap columns give
  39/55 (see §4).
- OPEN in general: position rule (§5(a)), endpoint blocks
  (§5(b)), leaf/Gram for pure independence (§5(c)), non-pure
  closed form (§5(d)); hence k=2v-5 for all v≥6, Lemma M for
  all v≥5, transfer (b), (H), P≠NP.
- COUNTEREXAMPLES to naive claims (confirmed again here):
  endpoint two-swap (0,3) at v=6 has pure rank 0/14; one-swap
  columns do NOT see pure triples (Theorem 1); adjacent
  two-swap columns do NOT see pure triples at v=7 (0/30),
  though they do at v=6.
