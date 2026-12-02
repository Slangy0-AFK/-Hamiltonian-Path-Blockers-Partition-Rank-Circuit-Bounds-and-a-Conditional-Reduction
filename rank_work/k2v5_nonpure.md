# Non-pure rows at k = 2v-5 — partial results, work stopped by direction change

## Status

No general proof. Work stopped 2026-12-02 per MEMORY.md direction change:
Doug now directs P=NP, not P≠NP; Lemma M / rank work is stopped.
What follows is what was verified before the stop, kept for the record.

## Setup

n = v-1, e = (0,1), A = edges incident to 0, |A| = 2n.
Rows at k = 2v-5: a = A \ s, |s| = 3, s ⊆ A \ {e}.
Non-pure types: diag+in, diag+out, mix21 (2 in, 1 out), mix12 (1 in, 2 out).
Counts: v=6: 70 non-pure (diag+in 16, diag+out 12, mix21 24, mix12 18);
v=7: 135; v=8: 231; v=9: 364. Pure rows (91 at v=9) are proved
independently for v>=9 (joint_pure_proof.md).

## 1. Pi-columns: exact closed form, verified

For b_pi (Ham path on 1..n), with pairs P_j = {(pi_j,0),(0,pi_{j+1})}:

c_{a ∪ b_pi} = (-1)^n iff s = P_j ∪ {singleton} for some j,
where singleton is (0,pi_0) or (pi_{n-1},0); else 0.

Verified: 0 bad of 10080 entries against exact C at v=6
(k7_v6_pi.npy). This follows from large_k_pi_columns.md §1
(pi-closed, m = n-2, (e0,e1) in {(0,1),(1,0)}).

Consequences (v=6, exact pi matrix):
- Per-type rank is full for every non-pure type (16/16, 12/12, 18/18, 24/24).
- Total pi rank on non-pure rows is only 60/70; left kernel dim 10.
- Rational kernel basis (sympy, A^T nullspace) is 0/±1 with structured
  support. First three basis vectors are clean: e.g. basis 0 is +1 on
  all rows with O-set {2,4}, -1 on O={2,5}, -1 on O={3,4}, +1 on
  O={3,5} (rows grouped by out-vertex set, coefficient a function of
  the O-pair); basis 2 is +1 on O={2,3}, -1 on O={2,5}, -1 on O={3,4},
  +1 on O={4,5}. Later basis vectors are messier (entries -3..2).
  The kernel is: y with sum over s pair+singleton w.r.t. pi of y_s = 0
  for every ordering pi. Its dimension in general n is NOT computed
  here — that is missing lemma (1).

## 2. One-swap columns: core-pair no-split lemma, verified

For b_{pi,i} (pi union pi with adjacent positions i,i+1 swapped),
let a pi-edge e=(u,w) outside the diamond be a core edge, with core
pair {(u,0),(0,w)}. Then c != 0 implies s does NOT split any core
pair (i.e. for every core pair, s contains 0 or 2 of its edges).

Verified: 0 bad at v=7,8,9 on sampled one-swap matrices
(3780, 5080, 6603 nonzero entries respectively; files
k2v5_nonpure_oneswap_sample_v{7,8,9}.npy/.json).
This is the analogue of the pure core-dead lemma (position rule §1);
the proof would be the same Lemma 1.1 argument (unique
B-predecessor/successor for core vertices), but it was NOT written
out here — missing lemma (2a).

Since |s|=3, no-split forces: either s contains exactly one whole
core pair (kappa=1) plus one other edge, or s contains no core-pair
edge at all (kappa=0) and all three edges lie in the diamond /
singleton region.

## 3. One-swap c is determined by local pattern + ends, verified

Grouping entries by (type, kappa, local pattern of s relative to
the diamond (in/out, offset from diamond start), i-type
(interior/left/right), prefix length d0, suffix length) gives
0 mixed groups at v=7 (900 groups), v=8 (1764), v=9 (3136).
Without prefix/suffix lengths there were 16/700, 30/1224, 48/1960
mixed groups — the extra bit is whether an s-edge at offset -1/+4
is at a global end of pi (a singleton) or a core vertex.
So c is a function of (s's pi-positions, i, n, type) — a position
rule of the same shape as the pure rule — but the table itself was
NOT computed in closed form and NOT proved. Missing lemma (2b):
the H_F table over diamond+core for non-pure rows (the analogue of
thick_c_proof Appendix A, with s hitting core pairs).

## 4. One-swap ranks (sampled columns, exact c via per-column DP)

Per-column DP over Ham paths in A_all ∪ b (24-36 paths, ~1-11k
DP states) gives c for all rows at once; code /tmp/nonpure.py.
- v=7: 200 random one-swap columns, rank 135/135 (full non-pure).
- v=8: 200 columns, rank 194/231 (not full — needs more columns).
- v=9: 200 columns, rank 200/364 (not full — needs more columns).
Values in {-2,-1,0,1,2} (v=7,9), {-2,-1,0,1} (v=8 sample).
These are computational, not proofs.

## 5. Gram over one-swap columns at v=6: PD, but not by simple invariants

Exact one-swap matrix k7_v6_thick.npy (84x240), rank 70 on non-pure
rows; non-pure Gram min eigenvalue 6.32, rank 70.
But Gram entries do NOT depend only on (type, |I∩I'|, |O∩O'|,
diag overlap): 34 of 119 such groups are mixed, max spread 12.
So a Gram proof in the style of the pure / mixed k=2v-4 proofs
needs finer invariants (the pi-position pattern of §3, or the
pi-kernel separation of §1). That is the precise obstruction to a
simple Gram argument.

## 6. Precise obstruction — what remains open (if work resumes)

(1) Characterise the pi-kernel in general n (dimension and basis
    as functions of n; at n=5 dim 10, basis 0/±1 grouped by O-set).
(2) Prove the one-swap closed form / position rule for non-pure
    rows (§2-§3): core-pair no-split lemma + H_F table over the
    diamond (6 edges) with core-pair hits, as a function of
    (type, kappa, local pattern, prefix/suffix lengths).
(3) From (1)+(2), prove one-swap columns separate the pi-kernel
    (i.e. y^T * OneSwap != 0 for every nonzero y in the pi-kernel),
    or give a direct Gram PD proof from the closed form.
(4) Endpoint blocks v=7,8 (interior-block proofs need v>=9);
    v=5 is a genuine exception (closed by exact C).

Lemma M general, transfer (b), (H), P≠NP remain open, unchanged.
This file records partial results only; no general proof of
non-pure k=2v-5 was found here.
