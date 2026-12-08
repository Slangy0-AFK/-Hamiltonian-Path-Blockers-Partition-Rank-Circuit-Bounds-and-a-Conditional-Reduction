# k = 2v-4 of Lemma M: adjacent-transposition lemma PROVED; thickened pi-columns for diagonal/pure

## Setup (as in large_k_pi_columns.md)
n = v-1, vertices 1..n, e=(0,1), A = edges incident to 0, |A|=2v-2.
Rows at k=2v-4 are a = A \ s, |s|=2, s subset of A\{e}.
Types: mixed non-diagonal s={(x,0),(0,y)}, x!=y: (v-2)^2 rows;
diagonal s={(0,q),(q,0)}: v-2 rows; pure-in s={(x,0),(z,0)}: C(n,2) rows;
pure-out s={(0,y),(0,z)}: C(n-1,2) rows.

## 1. PROVED: the adjacent-transposition lemma (mixed rows, general v>=5)

For ordered pair (x,y), x in {1..n}, y in {2..n}, x!=y, and permutation
pi of {1..n}, define
  N[(x,y),pi] = +1 if (x,y) is a linear adjacency of pi,
               -1 if (x,y) = (pi_last, pi_1) (wrap adjacency),
                0 otherwise.
Lemma: if sum_{x,y} alpha_{x,y} N[(x,y),pi] = 0 for all pi, then alpha = 0.
(n >= 4, i.e. v >= 5.)

Proof. Let F(pi) = sum alpha_a N_a(pi), rows a = (x,y) as above,
M = matrix of N_a(pi) (rows a, columns pi), G = M M^T.
Then sum_pi F(pi)^2 = alpha^T G alpha. It suffices to show G is
positive definite.

Step 1 — exact Gram formula. Write N_a = L_a - W_a, L_a = 1_{a linear
adjacency}, W_a = 1_{a wrap pair}. For a,b rows, sum over pi of
L_a L_b, L_a W_b, W_a L_b, W_a W_b:
- a = b: LL = (n-1)!, WW = (n-2)!, LW = WL = 0 (x last vs x before y).
  Hence G_{a,a} = (n-1)! + (n-2)! = n (n-2)!.
- a != b, incompatible (share a first vertex, share a second vertex,
  or b = reverse of a): all four counts are 0. LL=0 because one vertex
  cannot have two successors / two predecessors, and (x,y),(y,x) cannot
  both be linear adjacencies; LW/WL=0 because e.g. W_b puts x last while
  L_a needs x to have a successor, W_b puts y first while L_a needs a
  predecessor of y, and reverse + wrap forces n=2 (n>=4 here).
  Hence G_{a,b} = 0.
- a != b, compatible (x!=u, y!=v, not reverse): LL = (n-2)! (chain:
  merge into one block of 3, n-2 objects; disjoint: two blocks, n-2
  objects); LW = WL = (n-3)!. For LW: fix first=v, last=u (W_b).
  If x=v: pi_1=x, pi_2=y forced, remaining (n-3)! perms. If y=u:
  pi_{n-1}=x, pi_n=y forced, remaining (n-3)!. Otherwise {x,y} is
  disjoint from {u,v} (the other intersections are exactly the two
  cases just done, plus x!=u, y!=v), so block (x,y) plus n-4 other
  vertices gives (n-3)! perms. WW=0 (wrap pair is unique).
  Hence G_{a,b} = (n-2)! - 2 (n-3)! = (n-4)(n-3)!.
So with scale (n-2)! and c = (n-4)/(n-2),
  G' = G/(n-2)! has G'_{a,a} = n, G'_{a,b} = c if a,b compatible,
  0 otherwise. Verified exactly by brute force for n=4..8
  (rank (n-1)^2, min eigenvalue of G' = 4 in all cases).

Step 2 — G' is positive definite. Let K_{a,b} = 1 if a,b compatible
(including a=b), 0 otherwise. Then G' = (n-c) I + c K.
Let A = J - I on R^{{1..n}} (J all-ones), B = J - I on R^{{2..n}},
and R the reverse matrix, R_{a,b} = 1 if b = (y,x) is a row, else 0.
For a,b rows, K_{a,b} = (A tensor B)_{a,b} - R_{a,b} + delta_{a,b}:
check a=b (0 - 0 + 1), compatible (1 - 0 + 0), conflicting non-reverse
(0 - 0 + 0), reverse (1 - 1 + 0). Hence
  G' = n I + c (A tensor B)_comp - c R.
Extend alpha to tilde-alpha on {1..n} x {2..n} by 0 on the diagonal
(x,x); then alpha^T (A tensor B)_comp alpha = tilde-alpha^T (A tensor B)
tilde-alpha. Eigenvalues of A are n-1 and -1; of B, n-2 and -1; so
eigenvalues of A tensor B are (n-1)(n-2), -(n-1), -(n-2), 1, hence
>= -(n-1). And |alpha^T R alpha| <= ||alpha||^2, since R is a partial
involution: alpha^T R alpha = 2 sum_{reverse pairs} alpha_a alpha_{rev a}
<= sum over those a of alpha_a^2 <= ||alpha||^2.
Therefore
  alpha^T G' alpha >= [n - c(n-1) - c] ||alpha||^2
                    = n(1-c) ||alpha||^2 = 2n/(n-2) ||alpha||^2 > 0
for n >= 4. So G' (hence G) is positive definite, alpha = 0. QED.

The bound is not sharp (true min eigenvalue of G' is 4 for n=4..8;
the bound is 4, 10/3, 3, 14/5, 8/3), but positivity is all that is needed.

Application to mixed rows. From the pi-column closed form: for
s = {(x,0),(0,y)}, x!=y, the pairs P_j = {(pi_j,0),(0,pi_{j+1})} are
all in a except possibly the pair containing the two missing edges.
If (x,y) is a linear adjacency, that pair is fully missing, m = v-3,
(e0,e1) = (1,1), c = (-1)^{v-2}. If (x,y) is the wrap pair, no pair
contains a missing edge, m = v-2, (e0,e1) = (0,0), c = (-1)^{v-1}.
Otherwise two pairs are split, c = 0. Hence
  c_{a union b_pi} = (-1)^{v-2} N[(x,y),pi].
So the mixed-row pi-submatrix is (-1)^{v-2} N, of full rank (v-2)^2
by the lemma, for every v >= 5. Mixed k=2v-4 rows are CLOSED in general.
(Note: the lemma in fact also holds for n=3 — checked directly,
rank 4/4 — so v>=5 is not needed for this lemma itself. Lemma M
fails at v=4 for other reasons (the full kernel is 5-dimensional),
not because of N.)

## 2. Thickened pi-columns for diagonal and pure rows

Construction. For pi a permutation of {1..n} and i = 1..n-1, let
pi' be pi with positions i,i+1 swapped. Define
  b_{pi,i} = b_pi union b_{pi'}   (b_pi = Ham path edges of pi).
Only two Ham paths on {1..n} lie in b_{pi,i} (pi and pi' themselves),
but S = a union b_{pi,i} contains extra hybrid Ham paths that use 0
to bridge the swapped segment (e.g. ... p -> a -> 0 -> b -> q ...),
which is exactly what breaks the pi-column split-pair cancellation
that made diagonal/pure rows invisible (c=0 for every pi-column).
Star columns are dead at v>=6 (a Ham path needs >= v-3 B-edges, a star
contributes at most 2); the thickened columns are the smallest
thickening of a pi-column (3 extra B-edges) and are not dead.

Test results (c computed exactly by the subset/Mobius method,
c_S = sum_{T subset S} (-1)^{|S|-|T|} H_v(T); at v=7 by the same method
on sampled columns):
- v=5: 36 distinct thickened columns, k=6 rows 21/21 full rank
  (diag+pure 12/12, mixed 9/9).
- v=6: all 240 distinct thickened columns, k=8 rows 36/36 full rank
  (diag+pure 20/20, mixed 16/16). Saved matrix:
  ~/workspace/rank_work/thick_v6_k8.npy, metadata in
  ~/workspace/rank_work/thick_v6_k8.json. Values in {-2,-1,0,2};
  on diag/pure rows values are in {0,-1} only (960 of 4800 entries -1).
- v=7: 1800 distinct thickened columns; two independent random samples
  of 100 columns (seed 0) and 80 columns (seed 99) both give k=10 rows
  55/55 full rank (diag+pure 30/30, mixed 25/25).
No failing row at v=5, 6, or 7.

## 3. What is NOT proved (precise obstruction)

- The thickened rank is NOT proved in general. No closed form for
  c_{a union b_{pi,i}} was found. The entries on diag/pure rows are
  0/-1 with support sizes 72 (diag) / 42 (pure) at v=6, but the
  predicate "c = -1" is not a function of the local features tested:
  positions of the missing vertices in pi, swap-pair membership in
  {x,z} / {q}, whether the swap contains 1, adjacency of x,z in pi —
  the -1 rate is ~1/6 in every local feature cell (with a few 0 cells),
  so it depends on the global order of pi, not only on the swapped
  pair and the missing vertices.
- No leaf / triangular proof exists for the thickened matrix at v=6:
  column support sizes are {5,6,7,10,14,16} (min 5, no column with
  support 1), so no pivot column isolates a row. This is the same
  obstruction as for the d=2v+2 blocks.
- The Gram matrix of the thickened matrix (v=6, all rows) has
  eigenvalues >= 3.56, and on diag+pure rows >= 6.2, with entries
  depending only on the overlap of the missing sets s, s' (shared
  edges / shared vertices / direction). A representation-theoretic
  proof of positive-definiteness of that Gram matrix, in the style
  of Section 1, is the natural next step and is NOT done here.
- v=8 was not tested in C (subset method is 2^{|S|} with |S| up to 22);
  the construction is untested there.

## 4. What remains open
- Thickened-column rank for all v>=5 (general proof), hence
  k=2v-4 diagonal+pure rows in general. Mixed rows are now closed
  (Section 1). k=2v-3 was already closed. k <= 2v-5, Lemma M for all
  v>=5, transfer (b), (H), P!=NP: still open, unchanged.
