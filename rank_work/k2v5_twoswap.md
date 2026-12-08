# k = 2v-5 of Lemma M: two-swap columns close it at v=6 (exact) and v=7 (sampled); general proof NOT done

## Setup
n = v-1, e=(0,1), A = edges incident to 0, |A|=2n. Rows at k=2v-5 are
a = A \ s, |s|=3, s subset of A\{e}. Types by s (v=6: 84 rows; v=7: 165):
- diag+in: s = {(0,q),(q,0),(x,0)}; diag+out: s = {(0,q),(q,0),(0,y)}
- mix21: s = {(x,0),(z,0),(0,y)} (2 in, 1 out, distinct vertices)
- mix12: s = {(x,0),(0,y),(0,z)} (1 in, 2 out)
- pure-in3: s = {(x,0),(z,0),(w,0)}; pure-out3: s = {(0,y),(0,z),(0,w)}
Counts v=6: diag+in 16, diag+out 12, mix21 24, mix12 18, pure-in3 10, pure-out3 4.
Counts v=7: diag+in 25, diag+out 20, mix21 50, mix12 40, pure-in3 20, pure-out3 10.
v=5: 35 rows, pure-in3 4, pure-out3 1.
C is the coefficient matrix, c_S(P_e)=c_S(H_v) if e in S else 0.
Exact c in this file is by Mobius subset method
c_S = sum_{T subset S} (-1)^{|S|-|T|} H_v(T), computed in numpy over all
subsets of S (exact, no path-collection cap, no skipped entries), except
where explicitly noted as path-collection with a cap.

## 1. Pi-columns (proved closed form, from large_k_pi_columns.md)
For b_pi, pi-closed (no pair P_j split) forces s = one whole pair
P_j = {(pi_j,0),(0,pi_{j+1})} plus one singleton {(0,pi_1) or (pi_n,0)}.
Hence pi-support is exactly pair+singleton rows, m=3 at v=6, c=-1 on
support (verified: (m,e0,e1,c) counts at v=6 are only (3,0,1,-1) 288
and (3,1,0,-1) 384, all other entries 0).
- v=5: pi rank 21/35; per type: diag+in 9/9, diag+out 6/6, mix12 6/6,
  mix21 9/9, pure 0/5. Per-type full, cross-type dependent.
- v=6: pi rank 60/84; per type same pattern (each non-pure type full
  individually, pure 0/14). So pi-columns do NOT close k=2v-5.

## 2. One-swap thickened columns b_{pi,i}: non-pure closed, pure EXACTLY zero
b_{pi,i} = b_pi union b_{pi'} (pi' = pi with positions i,i+1 swapped).
- v=5 (exact C): thick rank 30/35; non-pure per-type full, pure 0/5.
- v=6 (exact, path-collection, 0 skipped pure entries): thick rank
  70/84; non-pure per-type full, pure-in3 0/10, pure-out3 0/4, nnz 0
  on all pure rows. Saved: k7_v6_thick.npy, k7_v6_thick_meta.json.
- Dead-A evidence: at v=6, all 3360 pure x thickened entries have a
  dead A-edge (an edge of a in no Ham path in S); at v=7, 4500 sampled
  pure x thickened entries, 0 with no dead A-edge. This is evidence
  for a dead-A lemma, NOT a proof (see section 5).

## 3. BREAKTHROUGH: two-swap columns b_{pi,i,j}
b_{pi,i,j} = union of the 4 paths obtained from pi by swapping at i,
at j, at both, at neither (i<j). Distinct columns: v=5: 22; v=6: 230
(|b| in 8..11); v=7: separated (j>=i+2) columns have |b| 11..12,
adjacent (j=i+1) columns have |b|<=9.
- v=5: two-swap rank 22/35 (FAILS; v=5 is a genuine exception, as for
  k=2v-4. v=5 k=5 is already closed by exact C / d=12 block.)
- v=6: two-swap rank 84/84 EXACT (Mobius, all 230 columns, values
  -5..3, nnz 8328, Gram M M^T min eigenvalue 3.73). Per type all full.
  Saved: k7_v6_twoswap_exact.npy, k7_v6_twoswap_meta.json.
  Pure rows alone: 14/14 exact (k7_v6_twoswap_pure_exact.npy).
- v=7: one-swap non-pure rank 135/135 exact on 150 sampled columns
  (k9_v7_oneswap_nonpure.npy). Two-swap separated pure rank: first
  sample (30 cols, |b|>=11) 28/30, second sample (40 cols) 30/30
  (k9_v7_twoswap_pure_big.npy, k9_v7_twoswap_pure_big2.npy). So
  k=2v-5 at v=7 is closed by computation (sampled columns, exact c):
  non-pure by one-swap, pure by separated two-swap.
- v=7 adjacent two-swap: pure rank 0/30 on 40 columns with |b|<=9
  (all c=0). At v=6 adjacent two-swap pure rank is 14/14 (140 cols),
  so adjacency is dead at v=7 but not at v=6; a general proof must
  use separated swaps for v>=7 and treat v=6 separately if it
  claims adjacent swaps.
- v=8: NOT tested. Mobius d = k+|b| = 11+13 = 24 (2^24 subsets) is
  too large for the current numpy method; needs a two-diamond DP.

## 4. Closed-form determinacy for pure rows on two-swap columns (verified, not proved)
For pure rows, c_{a union b_{pi,i,j}} is a function of
(type, i, j, positions of the 3 missing vertices in pi) only:
- v=6, separated: 57 groups, 1260 entries, 0 conflicts.
  v=6, adjacent: 59 groups, 1960 entries, 0 conflicts.
- v=7, separated, sampled: 120 groups, 750 entries, 0 conflicts.
Nonzero patterns at v=6 (separated, (i,j) in {(0,2),(1,3)}):
  pure-in: (0,2) misspos (0,1,2) +1, (0,1,3) +1, (0,1,4) -1;
           (1,3) misspos (0,1,2) +1, (0,3,4) -1, (1,3,4) -1, (2,3,4) -1.
  pure-out: (0,2) misspos (0,1,2) -1, (0,1,3) -1, (0,1,4) -1, (2,3,4) +1;
            (1,3) misspos (0,3,4) -1, (1,3,4) +1, (2,3,4) +1.
Nonzero patterns at v=7 (separated, sampled):
  pure-in: (0,2) (0,1,5) +1; (1,3) (0,1,2) -1, (0,3,5) +1, (0,4,5) +1;
           (2,4) (1,4,5) +1, (2,4,5) +1, (3,4,5) +1.
  pure-out: (0,2) (0,1,2) +1, (0,1,3) +1, (0,1,4) +1;
            (1,3) (0,1,5) +1, (0,2,5) +1, (3,4,5) -1; (2,4) (0,4,5) +1.
Values are in {-2,-1,0,1,2} at v=6, {-1,0,1,2} in the v=7 samples.
Leaf columns for pure rows at v=6 (two-swap): column support sizes
on pure rows are {0:42, 1:44, 2:24, 4:24, 5:18, 6:18, 12:24, 13:36};
44 columns have support exactly 1 on pure rows. Pure Gram
eigenvalues >= 24.46 at v=6.

## 5. Precise obstruction: what is NOT proved
NO general proof of k=2v-5. The missing lemmas, in order:
(a) Two-diamond Ham-path classification: enumerate Ham paths in
    S = a union b_{pi,i,j} for separated i,j (tau/cut paths of the
    4 orders plus hybrid paths at the two diamonds), and the A-group
    inclusion-exclusion over the two diamond edge sets that yields
    the position rule of section 4 for pure rows. The one-diamond
    analogue is thick_c_proof.md; the two-diamond version has 8
    diamond edges, two independent diamonds joined by a core chain,
    and its group computation has not been done. Until (a) is done,
    section 4 is a verified pattern, not a theorem.
(b) One-swap closed form for non-pure rows at k=2v-5: the thickened
    rank 70/84 at v=6 and 135/135 at v=7 (sampled) is computational;
    no closed form for c on non-pure rows at this k, and no Gram PD
    proof, has been produced. (The k=2v-4 analogue needed (D)(I)(O)
    plus endpoints (a)(b)(c); the k=2v-5 analogue is unwritten.)
(c) Dead-A lemma for one-swap pure rows: all tested entries have a
    dead A-edge, but the counting argument fails as stated in earlier
    drafts: pure-in leaves |I_a| = n-3 incoming edges in a, not 1,
    so the successor-count bound is 2|I_a|+1, which exceeds n for
    v>=6. A correct proof must use the diamond-predecessor
    structure (a vertex y outside the diamond has a unique
    B-predecessor in pi, which must lie in I_a for (0,y) to be
    covered, and |I_a|=n-3 cannot cover all such y) and has not
    been written out.
(d) Gram / leaf argument from (a) to pure independence in general:
    leaves exist at v=6, but no proof that a leaf column exists for
    every pure row for all v>=7 (separated swaps), and no Gram PD
    proof from the position rule.
(e) v=8 and all v>=8: no test and no proof; the two-diamond DP
    needed for exact c at v=8 is unwritten.

## 6. Status summary
- PROVED (general): nothing new at k=2v-5. k=2v-3 and k=2v-4 remain
  as before.
- CLOSED BY COMPUTATION: k=2v-5 at v=6 (two-swap, exact, 84/84);
  at v=7 (one-swap non-pure 135/135 + separated two-swap pure
  30/30, sampled columns, exact c); at v=5 by earlier exact C.
- OPEN in general: k=2v-5 for all v>=6 (missing lemmas (a)-(e)
  above), Lemma M for all v>=5, transfer (b), (H), P!=NP.
- COUNTEREXAMPLES to naive claims: one-swap thickened columns do
  NOT see pure triples (0 rank at v=5,6,7); two-swap columns do NOT
  close k=2v-5 at v=5 (22/35); adjacent two-swap columns do NOT
  see pure triples at v=7 (0/30), though they do at v=6.
