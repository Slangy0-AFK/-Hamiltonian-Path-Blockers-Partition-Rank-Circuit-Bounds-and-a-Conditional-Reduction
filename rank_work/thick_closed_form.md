# Thickened pi-columns: exact closed form for diagonal+pure rows, and Gram positive-definiteness (conditional on the closed form)

## Setup
n = v-1, pi a permutation of {1..n}, i = 0..n-2 swap index, pi' = pi with
positions i,i+1 swapped, b_{pi,i} = b_pi union b_{pi'} (b_pi = Ham path edges
of pi on 1..n). Rows at k = 2v-4 are a = A \ s, |s| = 2, s subset of A\{e},
e = (0,1). Diag rows: s = {(0,q),(q,0)}, q >= 2. Pure-in: s = {(x,0),(z,0)}.
Pure-out: s = {(0,y),(0,z)}, y,z >= 2. Let L = pi_0, R = pi_{n-1},
W_i = {pi_i, pi_{i+1}} (swap pair as a set), sigma = (-1)^{v+1}
(= (-1)^n). Note sigma is a single common sign for all diag+pure entries.

## 1. CLOSED FORM (conjectured in general for n >= 5; verified exactly as below)

(D) Diag row D_q: c = sigma iff 1 <= i <= n-3 and
    q in W_i union ({L} if i = 1) union ({R} if i = n-3); else 0.
(I) Pure-in row P_{x,z}: c = sigma iff
    [i = n-2 and {x,z} = W_{n-2}] OR
    [1 <= i <= n-3 and R in {x,z} and the other vertex is in
     {pi_{i-1}, pi_i, pi_{i+1}}]; else 0.
(O) Pure-out row P_{y,z}: c = sigma iff
    [i = 0 and {y,z} = W_0] OR
    [1 <= i <= n-3 and L in {y,z} and the other vertex is in
     {pi_i, pi_{i+1}, pi_{i+2}}]; else 0.
(O) is (I) under reversal pi -> reverse(pi); (D) is symmetric under reversal
with i <-> n-2-i. The formulas are invariant under (pi,i) -> (pi',i), as
they must be, since b_{pi,i} = b_{pi',i} (each distinct column occurs
exactly twice among (pi,i) pairs).

Verification (exact c, computed by the subset/Mobius method in C,
~/workspace/rank_work/thick_gen.c, and by exact coefficient matrix at v=5,6):
- v=6 (n=5): all 36 rows x 240 distinct columns, 0 bad.
- v=7 (n=6): all 30 diag+pure rows x 1800 distinct columns = 54000 entries,
  0 bad; values in {0,+1}.
- v=8 (n=7): random sample, 240 columns x 42 diag+pure rows = 10080 entries,
  0 bad; values in {0,-1}.
- Gram matrix computed from (D)(I)(O) at n=5 matches the saved exact Gram
  (thick_v6_k8.npy) eigenvalue for eigenvalue (min eig 6.1998...).
- v=5 (n=4) is an EXCEPTION: the formulas above do NOT hold. There, diag
  at i=1 is {L,R} only (swap pair drops out), and pure rows have extra -1
  terms: pure-in {L,x}, x in {pi_1,pi_2} and pure-out {R,y}, y in {pi_1,pi_2},
  both at i=1. Gram PD at v=5 was already verified by brute force
  (min eig 1.13), so v=5 is closed by computation, not by this argument.

## 2. GRAM POSITIVE-DEFINITE, PROVED FROM (D)(I)(O) (for n >= 5, i.e. v >= 6)

Let M be the diag+pure thickened submatrix (rows = diag+pure, columns =
distinct b_{pi,i}). Entries are sigma * 1_{row in Supp(col)}, sigma common.
Suppose sum_s alpha_s * (row s) = 0. Then for every column (pi,i),
    (*)  sum_{s in Supp(pi,i)} alpha_s = 0.
Step 1 (pure-in). Take i = n-2. By (D) diag is empty (i not in [1,n-3]),
by (O) pure-out is empty, by (I) Supp = {P^{in}_{pi_{n-2}, pi_{n-1}}}
(a single row). Hence alpha^{in}_{x,z} = 0 for every unordered pair
{x,z}: choose pi ending in x,z in either order.
Step 2 (pure-out). Take i = 0. By (D)(I) diag and pure-in are empty, by (O)
Supp = {P^{out}_{pi_0, pi_1}} (or empty if {pi_0,pi_1} contains 1, i.e.
the pair is not a row). Hence alpha^{out}_{y,z} = 0 for every pair
y,z >= 2: choose pi starting with y,z.
Step 3 (diag). Take i = 1. By (D), Supp intersect diag =
{D_q : q in {pi_0,pi_1,pi_2} intersect [2..n]}. Pure alphas are 0 by
Steps 1-2, so (*) gives, for every ordered triple (a,b,c) of distinct
vertices, sum_{q in {a,b,c}, q>=2} alpha^D_q = 0. Taking triples of
three distinct vertices >= 2 (possible since n >= 4) shows all
alpha^D_q (q >= 2) are equal to a common t, and the triple (2,3,4)
gives 3t = 0, so t = 0.
Hence alpha = 0: the diag+pure rows are linearly independent, so their
Gram matrix G = M M^T is positive definite. (Eigenvalues from the
formulas: min eig 6.20 at n=5, 45.63 at n=6, 304.31 at n=7.)

Remark: the earlier "no leaf column" obstruction was for the FULL
36-row matrix (min support 5, because mixed rows are also nonzero in
those columns). Restricted to diag+pure rows, i=0 and i=n-2 columns
have support exactly 1 — those are the leaves used in Steps 1-2.

## 3. COROLLARY (conditional): k = 2v-4 closed for all v >= 6
Let sum_{dp} alpha_s row_s + sum_{mixed} beta_t row_t = 0 in C.
Restrict to pi-columns: diag+pure rows are 0 there (proved, large_k
section 3), mixed rows give (-1)^{v-2} N with N full rank
(adjacent-transposition lemma, proved), so beta = 0. Then alpha = 0
by Section 2. Hence all k = 2v-4 rows are independent in C for
every v >= 6, assuming (D)(I)(O). At v=5 this is already known by
brute force (21/21). Combined with k = 2v-3 (proved in general),
the top two k-levels of Lemma M are closed conditionally on (D)(I)(O).

## 4. GRAM ENTRIES (from (D)(I)(O), for reference)
With rows D (n-1), I (C(n,2)), O (C(n-1,2)); entries depend only on
(type pair, |vertex-set intersection|):
- D-D distinct: 36, 168, 960 at n=5,6,7; D diag: 72, 480, 3600.
- D-I / D-O, intersection 0: 20, 84, 432; intersection 1: 24, 120, 720.
- I-I / O-O, intersection 0: 0; intersection 1: 12, 54, 288.
  Pure diag: 42, 240, 1560.
- I-O, intersection 0: 16, 60, 264; intersection 1: 10, 36, 168;
  intersection 2 (same vertex set): 0.
In particular disjoint pure rows of the same direction have disjoint
supports (Gram 0), which is the shadow of Steps 1-2.

## 5. WHAT IS NOT PROVED (precise obstruction)
(D)(I)(O) themselves are NOT proved in general. They were found by
fitting exact data at n=5,6,7 (exhaustive) and n=7 sampled, and the
v=5 exception shows the n=4 case genuinely differs, so a proof must
use n >= 5 essentially. The missing lemma is: enumerate the Ham paths
in S = a union b_{pi,i} (they are O(n) in number, classified by split
point of 0 and diamond order) and show the path-collection / Mobius
cancellation leaves exactly the window terms in (D)(I)(O). A
single-path chi decomposition was tried and FAILS (bad 42-72/240 at
v=6: the inner sum over U is not (1-1)^|Safe|, because safe edges
jointly complete paths). The subfunction F on thickened columns is
identically 0 at v=6 (8640/8640 entries), so no F-based proof exists.
For the Gram argument in Section 2, only the endpoint statements
are needed: (a) Supp at i=n-2 is exactly the pure-in swap pair,
(b) Supp at i=0 is exactly the pure-out swap pair, (c) diag Supp at
i=1 is exactly {pi_0,pi_1,pi_2}. Proving (a)(b)(c) in general is the
narrowest remaining lemma; the full window rules for middle i are
not needed for Gram PD. Until (a)(b)(c) are proved, Sections 2-3 are
conditional, and k=2v-4 diagonal+pure in general remains open.
k <= 2v-5, Lemma M for all v>=5, transfer (b), (H), P!=NP: still open.
