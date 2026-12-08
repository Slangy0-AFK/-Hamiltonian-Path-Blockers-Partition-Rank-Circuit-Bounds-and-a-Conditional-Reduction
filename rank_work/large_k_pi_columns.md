# Large-k half of Lemma M — π-columns (b_π = Ham path on 1..v-1)

## 1. Exact closed form for c_{a ∪ b_π} (proved, verified 0/3072 at v=5, path list 0/200 at v=6,7)

Let π be an ordering of 1..v-1, b_π = {(π_i,π_{i+1})}. The Ham paths contained
in S = a ∪ b_π are exactly 2v-2 paths:
- linear L_0: A={(0,π_1)}; L_j (1≤j≤v-2): A={(π_j,0),(0,π_{j+1})}, B = all of b_π
  except (π_j,π_{j+1}); L_{v-1}: A={(π_{v-1},0)};
- wrap W_j (1≤j≤v-2): A={(π_{v-1},0),(0,π_1)}, B = all of b_π except (π_j,π_{j+1}).
(Verified by brute-force permutation enumeration at v=6,7: 200 random (a,π) each, 0 bad.)

Hence, with pairs P_j = {(π_j,0),(0,π_{j+1})}, e0=[(0,π_1)∈a], e1=[(π_{v-1},0)∈a],
m = #{j : P_j ⊆ a}:
- if some pair is split (exactly one of its two edges in a), c = 0  ("π-closed" fails);
- if π-closed and m ≥ 2: c = (-1)^{m+1} if (e0,e1)∈{(0,0),(1,1)}, c = (-1)^m if
  (e0,e1)∈{(1,0),(0,1)}.
(Verified for m≥2 at v=5: 264 cases, 0 bad.)

## 2. PROVED in general: top row k = 2v-3 (s = A\a has size 1)

Rows: a misses exactly one non-e edge. π-matrix rank is full, verified via the
closed form at v=5 (7/7), v=6 (9/9), v=7 (11/11), and proved by leaf elimination:
- Row missing (q,0), q≥2: take π with π_1=1, π_last=q. Column support in the
  k-block is exactly that row, value ±1. (The other singleton block is e=(0,1),
  which is never missing.)
- Row missing (0,q), q≥2: take π with π_1=q, π_last=1. Column support is
  {row missing (1,0), row missing (0,q)}; the first is already eliminated by
  the previous step, so this is a leaf for the second.
Hence the k=2v-3 rows are independent in C for every v≥5. This is a genuine
general (not just v=5,6) piece of Lemma M.

## 3. k = 2v-4 (s size 2): π-columns close the non-diagonal mixed rows only

Rows by s type (v=6: 36 rows): pure-in 10, pure-out 6, mixed non-diagonal 16,
mixed diagonal 4.
- π-matrix rank: v=6, 16/36 overall; on non-diagonal mixed rows 16/16 (full),
  on pure and diagonal rows 0.
- Adjacency form: for non-diagonal mixed row s={(x,0),(0,y)}, x≠y,
  c_{a∪b_π} = (-1)^{v-2}·N[(x,y),π], where N=+1 if (x,y) is a linear adjacency
  of π, -1 if (x,y)=(π_last,π_1), 0 else. Rank(N) verified full at v=5 (9/9),
  v=6 (16/16), v=7 (25/25), v=8 (36/36). A general proof would follow from:
  Σ α_{x,y} N[(x,y),π]=0 for all π ⇒ α=0 (adjacent-transposition argument);
  that argument is NOT completed here — this is strong evidence, not a proof.
- Diagonal rows s={(0,q),(q,0)} and pure rows are invisible to π-columns:
  s cannot be a union of π-blocks (a pair needs x≠y; two singletons need
  π_1≠π_last, both equal to q).

## 4. Precise obstruction: the v=5 leaf columns for pure/diagonal rows are dead at v≥6

At v=5 the k=6 pure/diagonal rows had leaves in the d=12 block:
star b_q = all B edges incident to q (for diagonal), Out({x,y}) / In({x,y})
(for pure). At v≥6 these columns are identically zero:
- star at q: a Ham path needs ≥ v-3 B edges, but a path can use at most 2
  B edges incident to q (one in, one out). For v≥6, v-3>2, so no Ham path
  lies in S=a∪b_q for any a, hence c=0. (At v=5, v-3=2, and the star column
  is a leaf for the diagonal row — verified in exact C.)
- Out({x,y}) / In({x,y}): a vertex w∉{0}∪U can be in a Ham path only as last
  vertex (Out case) or via the single A edge (w,0) / (0,w); with v-1-|U|≥3
  such vertices at v≥6, no Ham path exists in S, hence c=0.
So the pure/diagonal rows at k=2v-4, v≥6, need a different column family.
The d=14 block (t=14-k) is full rank at v=6 empirically (k=8: 36/36 with
500 random columns; k=8 at d=16 also 36/36), but it has no closed form
(see d14_formula_search.md: no closed form in simple statistics, triangular
route dead at v=5 for k=4,5).

## 5. What remains open

- k=2v-3: CLOSED (proved above, general v).
- k=2v-4, non-diagonal mixed: rank full at v=5..8, general proof not completed
  (adjacent-transposition lemma for N).
- k=2v-4, diagonal + pure: no working column family at v≥6; star/Out/In
  proved zero. Needs a new construction, or a dense-block rank argument.
- k ≤ 2v-5: π-columns give only partial rank (v=5: k=5 rank 21/35, k=4 15/35);
  no construction.
- Lemma M for all v≥5, transfer (b), (H), P≠NP: still open, unchanged.
- a* (s = all (j,0), j≥2) is not a large-k row (k=v); untouched by this angle.
