# Statement (B) via the low-degree bound — independent work, 2026-12-02

## Result: NO PROOF. Precise obstruction, with new proved lemmas.

(B) remains open for all v>=5. What follows is what was proved in this
session, what was tested and failed, and exactly what is still missing.
Proved / tested / open are kept separate. No proof is fabricated.

## Setup (as in the task)
v vertices, directed HAMPATH, P_e = H_v AND NOT H_{v,neg e}, e=(0,1).
A = edges incident to 0, B = other edges, F[a,b]=P_e(a union b).
G=S_{v-2} permutes 2..v-1. Row orbit invariants (alpha,o,i,s) =
(1[(1,0) in a], |O|, |I|, |O cap I|), O={j>=2:(0,j) in a},
I={j>=2:(j,0) in a}, o+i-s <= n, n=v-2.
(B): trivial orbit matrix rank = #row-orbits - 2 = 2*C(n+3,3) - 2.
a* = {(0,j) all j} union {(1,0)} is orbit (1,n,0,0);
A_all = all A edges is orbit (1,n,n,n). Both are zero rows of F (proved
in prior work).

## 1. PROVED: falling-factorial (S_u) reformulation is exact
For a row a, let A_a(t) = average of F[a,b] over b of B-type
t=(t1,t2,t3). Then A_a(t) = sum_u S_u(a) * Prod_j (t_j)_{u_j} / (T_j)_{u_j},
T=(n,n,n(n-1)), where S_u(a) = sum over path-collections C with
B-type(C)=u, containing an e-path, of (-1)^{|C|+1} [A_C subset a].
S_u was computed two independent ways at v=5 (Möbius over B from
brute-force F, 256x4096; and falling-factorial inversion of the
type-averaged data) and at v=6 (inversion of typeavg_f_v6.txt):
rank(S restricted to |u|<=D) = rank(N_F restricted to |b|<=D)
exactly, at every D: v=5: 0,0,2,7,15,27,38 at D<=0..6;
v=6: 0,0,0,2,7,15,28,47,67,68 at D<=0..9.
So the low-degree problem is exactly: prove the rows of S (one per
orbit, two zero rows a*, A_all) are otherwise independent.
S_u entries are integers; S_u(a) depends only on the orbit of a
(verified: 0 orbit-inconsistent entries at v=5).

Closed form found for the minimal case |u|=v-3, u=(0,0,v-3):
  S_u(a) = 2i - alpha*(i*o - s).
Proof: collections with B-union of size v-3 are a single pair e-path
plus possibly the reverse non-e path on the same B-set; counting the
6 orderings of the 3 vertices in {2..v-1} at v=5 gives the formula;
the same counting works in general (pair B-set is a 2-edge path on
the n vertices >=2, with end x and start s). The companion type
u=(1,0,v-4) has a similar closed form (5 monomials at v=5).
These two are the only nonzero u at |u|=v-3.

## 2. PROVED: dense incoming-deletion leaf columns in F
For x>=2, let b_x = B minus all incoming B-edges to x
(edges (j,x), j!=x). Then, for every v>=5,
  F[a, b_x] = 1  iff  a = {e, (x,0)} exactly.
Verified by brute force at v=5,6,7 (x=2,3; support is the single
a in each case). Proof sketch: a Ham path in a union b_x visits
every vertex, so x must be a segment start of its B-part (it has
no incoming edge in b_x). An e-path with x as a segment start is
a pair e-path with S1 starting at x; it exists iff I(a) is
nonempty, and the pair with S1={x} works iff x in I(a). A non-e
path with x as a segment start exists unless I(a)={x}, O(a) empty,
alpha=0: a singleton-in path starting at x ending at x'!=x, a
singleton-out path starting at x (needs x in O), or a pair path
(start x, y in O) all give a non-e path. Hence F=1 iff
I={x}, O empty, alpha=0. This isolates orbit (0,0,1,0) in F.

Corrected characterisation for D={1,x}:
let b_{1,x} = B minus all incoming B-edges to 1 and to x. Then
  F[a, b_{1,x}] = 1  iff  i(a)>=1 and NOT ( x in O(a) and
  ( I(a) contains an element != x, or alpha=1 ) ).
Equivalently i>=1 and (x not in O, or I={x} and alpha=0).
Verified by brute force at v=5 (support 60, predicted set
differs from the naive "i>=1 and x not in O" by exactly the
4 sets with I={x}, alpha=0, x in O; the pair non-e path with
A={(x,0),(0,x)} is impossible, it would repeat vertex x).
The naive characterisation without the degeneracy is FALSE.
Support sizes: 60 at v=5, 248 at v=6, 1008 at v=7.

The dual outgoing-deletion column is FALSE as a leaf:
c_y = B minus all outgoing B-edges from y has support containing
a={e} and many others (9 a's at v=5, 17 at v=6, 33 at v=7 for
y=2). Reason: e is outgoing from 0, so the problem is not
symmetric under reversal; a={e} has no non-e A-part at all, so
any b containing an e-path gives F[{e},b]=1. Do not use the dual.

## 3. PROVED (by exhaustive check): pi-maximality fails in general
For a pi-column b_pi (Ham path on 1..v-1), F[a,b_pi]=1 is given
by the corrected formula (verified 0 bad / 500 random cases at
v=6): p=0: F=1 iff (pi_last,0) not in a and no pair
(pi_i,0),(0,pi_{i+1}) both in a for all i (including i=0, the
pair (1,0),(0,pi_2), which was missed in one early coding of
the formula); p>0: F=1 iff (pi_{p-1},0) in a, (0,pi_1) not in a,
(pi_last,0) not in a, and no pair other than the e-pair both in a.
A pi-column is "maximal" for a if F[a,b_pi]=1 and
F[a union {e'},b_pi]=0 for every A-edge e' not in a.
Exhaustive check over all pi and all orbit representatives:
  v=5: maximal pi exists for 35/126 a's
  v=6: 126/510
  v=7: 462/2046
i.e. about one quarter. It fails for most orbits, including
(0,1,1,0), (0,0,1,0), (0,1,0,0), (0,0,0,0) and many with
o+i large. Counting obstruction: maximality needs
(n-o-1)+(n-i-1) <= n+1 adjacencies, i.e. o+i >= n-3, and even
then it usually fails. So pi-columns do NOT give a general
triangular/maximal proof. (The pi-witness existence theorem,
F[a,b_pi]=1 for some pi iff |a|<=v-1, is a different, weaker
statement and is not affected.)

## 4. TESTED AND FAILED: leaf / triangular routes in S and in F
- Leaf elimination on S (rows = orbits, cols = u with |u|<=6,
  v=5, zero columns removed): stuck at the first step, 38 rows
  remaining; smallest column support is 14 rows. No leaf column
  exists in S. Same was already known for N_F and for the
  d=2v+2 blocks of C.
- Unique-max-by-size in F (v=5): a column whose support has a
  as its unique largest a by |a| exists for many a (e.g.
  a={e}, a={e,(x,0)}, a with I={x} and O arbitrary containing
  x, etc.) but FAILS for a=(0,{2},empty), (0,{4},{2}),
  (0,{3},{2}), (1,empty,empty), (0,{2,3},empty), and many
  others. Perfect leaf columns in F exist only for a={e}
  (1194 b's at v=5) and a={e,(x,0)} (28 b's each, the b_x
  family above); every other a has minimum column support >=2.
- Monomial basis: S_u(a) as a function of (alpha,o,i,s) is a
  polynomial of total degree <=n (40 monomials at n=3, 70 at
  n=4, exactly #orbits, and they form a basis of functions on
  orbits). This is tautological, not a proof: the coefficient
  matrix of S_u in that basis is dense (e.g. u=(1,1,2) at v=5
  has 38 nonzero monomial coefficients, up to ~70 in size),
  with no triangular leading monomial.
- Containment basis Phi (Phi[a,X] = average over X' in orbit
  of X of [X' subset a]) is block-triangular by |a| and
  invertible, and S = Phi * diag(|R|) * M^T where M is the
  collection-count matrix; rank(M)=rank(S)=38 at v=5. But M
  is dense (most X have 35-83 nonzero u entries, smallest
  |u| 3-4, no unique pivot). So the triangularity of Phi
  does not transfer to M.

## 5. PRECISE OBSTRUCTION (what is still missing)
No proof of (B). The remaining gap is exactly: prove the
38 nonzero rows of S (equivalently of N_F, restricted to
|b|<=2v-3, equivalently |u|<=2v-3) are linearly independent.
The obstruction is that this must be a *joint* rank argument
for the whole Theta(n^3) x Theta(n^3) low-degree matrix:
- no leaf column exists in S or in N_F;
- no pi-maximal column exists for ~3/4 of orbits;
- no unique-max-by-size column exists for many a in F;
- no closed form for S_u in (alpha,o,i,s) was found beyond
  the minimal |u|=v-3 case in section 1 (the next degree
  already has 9-25 monomials, with coefficients up to ~70);
- no orbit-by-orbit descent exists (prior work, re-verified
  here in S: kernel dimensions 38,33,25,13,2 at v=5,
  D=2..6, no orbit forced to zero before the final degree).
A proof would have to exhibit, for the low-degree matrix as
a whole, a rank argument that is not a leaf / triangular /
per-orbit descent — e.g. a positive-definite Gram matrix for
a suitable family of columns (as was done for the mixed
k=2v-4 case in C, where the adjacent-transposition Gram
matrix is positive definite), or a polynomial identity
showing the S_u span the whole dual space except the two
known kernel directions. Neither was found here.

## What remains open
(B) for all v>=5 (general proof); (A) non-trivial components;
transfer (b); (H); P!=NP. Lemma M at v=5,6 is already proved
independently of (B) and is not affected. (B) is verified
exactly at v=5 (rank 38) and v=6 (rank 68), sampled at v=7
(rank 110/112 in prior work); there is no counterexample.

## Files / data used
- ~/workspace/rank_work/typeavg_f_v5.txt, typeavg_f_v6.txt
  (trusted; rank 38/68 re-verified from them)
- /tmp/Sr_v5.npy, /tmp/S_v6.npy, /tmp/M_v5.npy (computed here
  from the files above; S rank = N_F rank at every D)
- /tmp/F_v5_full.npy (brute-force F at v=5, used for leaf
  and support checks)
- Do NOT use orbit_M_v5.npy / typeavg_N_v5.npy (float rank
  40, contradicts proved 38).
