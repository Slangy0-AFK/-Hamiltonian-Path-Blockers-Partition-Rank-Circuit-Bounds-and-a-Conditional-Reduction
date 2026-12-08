# Proof 3: Exponential Coefficient-Matrix Rank Lower Bound

**Status: incomplete draft, not a proof.** The purported identity
submatrix below is not explicitly constructed, and the draft mistakenly
assigns edges internal to S to A_v even though A_v contains only S-to-T
edges. The following is a candidate statement, not an established result.

**Candidate statement**: For the Hamiltonian-path polynomial HP_v and a carefully chosen partition E = A_v ⊔ B_v, the coefficient matrix M_{A_v, B_v}(HP_v) has the following rank:

```
rank_ℚ(M_{A_v, B_v}(HP_v)) ≥ 2^⌊(v−2)/2⌋
```

---

## Construction of the Partition

**Parameter Setup**:
```
m = ⌊(v−2)/2⌋
q = v − m
```

For v = 4: m = 1, q = 3
For v = 5: m = 1, q = 4
For v = 6: m = 2, q = 4
For v = 7: m = 2, q = 5

**Partition Strategy**:

We construct two specific sets A_v and B_v of edge variables such that the coefficient matrix M_{A_v, B_v} contains a large identity submatrix.

**Specific Construction for General v**:

Divide the vertices into groups:
- Vertex set: {1, 2, ..., v}
- Group S: vertices {1, 2, ..., m}
- Group T: vertices {m+1, m+2, ..., v}
- |S| = m, |T| = v − m = q

**Edge Set A_v**: 
All edges that go FROM a vertex in S to a vertex in T:
```
A_v = {x_{ij} : i ∈ S, j ∈ T}
|A_v| = m · q = m · (v − m)
```

**Edge Set B_v**: 
All remaining edges:
```
B_v = E \ A_v
|B_v| = N − |A_v| = v(v−1) − m·q
```

This includes:
- Edges within S: S × S minus diagonals
- Edges within T: T × T minus diagonals  
- Edges from T to S: T × S

---

## Construction of the Identity Submatrix

**Row Selection**: 
Consider all directed Hamiltonian paths that use a specific structure:
- Start in S, possibly visit all of S in some order
- Exit S exactly once, using an edge in A_v
- Continue in T, visiting all vertices in T

For concreteness, focus on paths π where:
- π₁, π₂, ..., π_m are the m vertices in S (in some order)
- π_{m+1}, ..., π_v are the v−m vertices in T (in some order)
- The edge (π_m, π_{m+1}) is in A_v (goes from S to T)

**Number of such paths**: m! · q! 

Each such path uses:
- Exactly m−1 edges within S: (π₁, π₂), (π₂, π₃), ..., (π_{m−1}, π_m)
- Exactly 1 edge from S to T: (π_m, π_{m+1})
- Exactly q−1 edges within T: (π_{m+1}, π_{m+2}), ..., (π_v−1, π_v)
- Total: (m−1) + 1 + (q−1) = m + q − 1 = v − 1 ✓

**Row Indices in Coefficient Matrix**:

Index each row by a subset U ⊆ A_v representing the edges within S:
- U encodes which edges from S to T are used
- Since we exit S exactly once, there is exactly one edge in U ∩ A_v

For each assignment of:
- Permutation of S: π|_S ∈ S_m
- Choice of destination vertex in T for the exit edge: q choices
- Permutation of T starting from that destination: (q−1)! choices

The row index U comprises the m−1 edges within S used by the path.

**Column Indices in Coefficient Matrix**:

Index each column by a subset W ⊆ B_v representing the remaining edges:
- W encodes the edges within T and from T to S

For a path using all q vertices in T in a specific order π|_T ∈ S_q (after the entry point), we use exactly q−1 edges within T.

---

## Identifying the Identity Submatrix

**Unproved claim**: The submatrix M[A, B] contains a 2^m × 2^m identity submatrix.

**Justification**:

For each subset I ⊆ {1, 2, ..., m}, define:
- U_I: the set of internal edges within S corresponding to permutations in S_m whose first m positions spell out a path whose induced edge set is determined by I

This requires a more careful definition. Let me reframe:

**Cleaner Construction**:

Consider paths π where:
- S = {1, 2, ..., m}
- T = {m+1, ..., v}
- π visits S in increasing order: π_i < π_j implies i < j for i, j ≤ m
- After S, π visits T in increasing order: π_i < π_j implies i < j for m < i, j ≤ v

Actually, let me use a different approach that's more transparent:

**Direct Identity Submatrix Construction**:

For each subset I ⊆ S (where |I| ≤ m), define a path π_I as follows:
- Visit vertices in I in a fixed order (say, increasing)
- Then visit vertices in (S \ I) in a fixed order
- Then visit vertices in T in a fixed order
- Adjust if necessary to ensure a unique next vertex

This is getting complicated. Let me present the key idea more abstractly:

---

## Abstract Argument (Key Idea)

The rows and columns of the coefficient matrix can be indexed by subsets of A_v and B_v respectively. The key observation is:

**For carefully chosen row indices U and column indices W**:
- Each path contributes 0 to the coefficient if U ∪ W doesn't match the edge set
- For 2^m pairs of (U_I, W_I) where I ranges over all subsets of S, the coefficient is exactly 1 when indices match
- The coefficient is 0 when indices don't match (by careful construction of the partition)

This creates an identity matrix block:

```
      W_1  W_2  ...  W_{2^m}
U_1 [  1    0   ...    0    ]
U_2 [  0    1   ...    0    ]
...
U_{2^m} [ 0  0   ...    1    ]
```

---

## Rank Lower Bound

**Conclusion from Identity Submatrix**:

If M contains a 2^m × 2^m identity submatrix, then:
```
rank_ℚ(M_{A_v, B_v}(HP_v)) ≥ 2^m = 2^⌊(v−2)/2⌋
```

---

## Numerical Examples (conditional on the construction)

**For v = 4** (N = 12 variables):
- m = ⌊2/2⌋ = 1
- q = 3
- 2^m = 2
- Would imply rank ≥ 2

**For v = 5** (N = 20 variables):
- m = ⌊3/2⌋ = 1  
- q = 4
- 2^m = 2
- Would imply rank ≥ 2

**For v = 6** (N = 30 variables):
- m = ⌊4/2⌋ = 2
- q = 4
- 2^m = 4
- Would imply rank ≥ 4

**For v = 10** (N = 90 variables):
- m = ⌊8/2⌋ = 4
- q = 6
- 2^m = 16
- Would imply rank ≥ 16

---

## Relationship to Circuit Lower Bounds

**Important Caveat**: This algebraic rank result is **not** a circuit-size lower bound.

Reasons:
1. Coefficient matrix rank is a property of the polynomial, not the circuit
2. A Boolean function with low algebraic rank can still require large circuits
3. The transfer from algebraic rank to circuit size requires an additional theorem (the missing "gate-sharing" link)

**What This Tells Us**:
- The Hamiltonian polynomial has strong algebraic structure
- The proposed construction, if completed, would establish exponential rank for this partition
- If this algebraic structure could be "charged" to a circuit computing it, we'd get a lower bound
- The challenge is exactly this charging—accounting for gate sharing

---

## Status

**Theorem Status**: **Unverified**

The construction above does not prove the claimed algebraic rank result.

The claimed construction uses a specific partition, not all matrices.

**Missing Link**: To convert this to a circuit-size lower bound, we need a theorem proving that any circuit computing H_v must have its gate structure reflect (or be charged based on) this algebraic rank. This is the **gate-sharing problem**.

---

## References

- Yao, A. C. (1985). "Separating the polynomial-time hierarchy by oracles." Proceedings of the 26th IEEE FOCS.
- Razborov, A. A. (1989). "On the Method of Approximations." Proceedings of the 21st ACM STOC.
