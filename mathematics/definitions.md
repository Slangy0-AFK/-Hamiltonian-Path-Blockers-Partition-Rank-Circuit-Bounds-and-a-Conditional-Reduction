# Formal Definitions

## Directed Hamiltonian Path

**Definition**: Let G = (V, E) be a directed graph with |V| = v vertices labeled 1, 2, ..., v.

A directed Hamiltonian path is a sequence of vertices (π₁, π₂, ..., π_v) where:
- Each π_i is distinct
- For each i ∈ {1, 2, ..., v−1}, the edge (π_i, π_{i+1}) is in E

**Notation**: Let S_v denote the set of all permutations (π₁, ..., π_v) of the vertices.

**Boolean Function Definition**:
```
H_v(x) = ⋁_{π ∈ S_v} ⋀_{i=1}^{v−1} x_{π_i, π_{i+1}}
```

This is a monotone Boolean function: H_v returns 1 iff the edge set contains at least one Hamiltonian path.

---

## Hamiltonian-Path Polynomial

**Definition**: For a permutation π ∈ S_v, define the path-monomial:
```
m_π = ∏_{i=1}^{v−1} x_{π_i, π_{i+1}}
```

The Hamiltonian-path polynomial is:
```
HP_v = ∑_{π ∈ S_v} m_π
```

**Key Property**: 
- HP_v has exactly v! terms (one per permutation)
- Each term has degree v−1
- Different Hamiltonian paths can share individual arcs, but two distinct Hamiltonian paths have different full edge sets; the union of their edge sets contains at least v arcs.

**Relationship to H_v**: 
- When viewed over {0, 1}, H_v and HP_v represent the same Boolean function
- As polynomials over the reals or rationals, they have different structure
- The multilinear expansion of H_v has [ML(H_v)]_{v−1} = HP_v

---

**Correction on edge sets**: Distinct paths are not arc-disjoint. The fact used in the degree-(v−1) argument is that two distinct Hamiltonian path edge sets have a union of size at least v, not that they are disjoint.

## Critical-Edge Function

**Definition**: For a fixed edge e ∈ E, the critical-edge function is:
```
P_e(x) = H_v(x) ∧ ¬H_v(x|_{x_e=0})
```

Equivalently, P_e(x) = 1 iff:
- The edge set contains at least one Hamiltonian path, AND
- Removing edge e destroys all Hamiltonian paths

**Interpretation**: P_e returns 1 iff edge e is critical/essential in the graph—appearing in every Hamiltonian path.

**Monotonicity Property**: Since H_v is monotone:
```
P_e(x) = x_e ∧ H_v|_{x_e=1} ∧ ¬H_v|_{x_e=0}
```

**Circuit-Size Reduction**:
```
C_Bool(P_e) ≤ 2·C_Bool(H_v) + O(1)

Therefore:
C_Bool(H_v) ≥ [C_Bool(P_e) − O(1)] / 2
```

This reduction holds for unrestricted Boolean circuits, including arbitrary depth and fan-out.

---

## Exact-Path Slice

**Definition**: 
```
f_v(x) = H_v(x) ∧ 𝟙[|x| = v−1]
```

where 𝟙[|x| = v−1] is the predicate "exactly v−1 variables are set to 1."

**Interpretation**: f_v returns 1 iff the edge set is exactly a single directed Hamiltonian path.

**Relationship to HP_v**:
```
ML(f_v) = ∑_{P ∈ 𝒫_v} x_P · ∏_{e ∈ E \ P} (1 − x_e)
```

where 𝒫_v is the set of all directed Hamiltonian path edge sets.

**Key Property**: The degree-(v−1) component of ML(f_v) is also HP_v:
```
[ML(f_v)]_{v−1} = HP_v
```

This is because:
- Each path has exactly v−1 edges
- Two distinct paths have ≥ v edges in their union
- Inclusion-exclusion on two or more path terms cannot contribute at degree v−1

**Distinction from P_e**: Despite having the same minimal true points, f_v and P_e are different Boolean functions. This is crucial for understanding why measures based on minimal true points alone cannot distinguish all circuit complexity.

**Circuit-Size Bound**:
```
C_Bool(f_v) ≤ C_Bool(H_v) + O(v² log v)
```

The O(v² log v) term accounts for checking the Hamming weight.

---

## Multilinear Polynomial Representation

**Definition**: Every Boolean function f: {0,1}^n → {0,1} has a unique multilinear polynomial representation:
```
ML(f) = ∑_{S ⊆ [n]} a_S · ∏_{i ∈ S} x_i
```

**Coefficient Recovery** (Möbius inversion):
```
a_S = ∑_{T ⊆ S} (−1)^{|S|−|T|} · f(1_T)
```

where 1_T means: set variables in T to 1, all others to 0.

**Degree**: The degree of ML(f) is the size of the largest nonempty set S with a_S ≠ 0.

**Key Results for HAMPATH**:
- degree(ML(H_v)) = v−1
- [ML(H_v)]_d = 0 for all d < v−1
- [ML(H_v)]_{v−1} = HP_v

**Homogeneous Components**:
```
ML(f) = ∑_{d=0}^{n} [ML(f)]_d
```
where [ML(f)]_d is the sum of all terms of degree exactly d.

---

## Residual Functions

**Definition**: For a partition E = X ∪ Y and an assignment α ∈ {0,1}^{|Y|}, the residual function is:
```
f|_{Y=α}(x) = f(x, α)
```

viewed as a Boolean function on the variables in X.

**Distinct Residuals Count**:
```
D_f(X) = |{truth table of f|_{Y=α} : α ∈ {0,1}^{|Y|}}|
```

Two residuals are considered the same iff they have identical truth tables (not just isomorphic).

**Essential Variable**: In a residual f|_{Y=α}, a variable x_i ∈ X is essential if:
```
f|_{Y=α}(0, x_{-i}) ≠ f|_{Y=α}(1, x_{-i})
```
for the complement assignment x_{-i}.

**Trivial Bounds**:
```
D_f(X) ≤ 2^{|X|}      (at most 2^|X| Boolean functions on |X| variables)
D_f(X) ≤ 2^{|Y|} · K   (K = max number of distinct functions from one input)
```

---

## Coefficient Matrix Rank

**Definition**: For a multilinear polynomial P = ∑_S c_S · x_S and a partition E = A ⊔ B, define the coefficient matrix:
```
M_{A,B}(P) : (𝒫(A) × 𝒫(B)) → ℚ

M_{A,B}(P)_{U,W} = c_{U ∪ W}
```

Rows are indexed by subsets U ⊆ A.
Columns are indexed by subsets W ⊆ B.
Entry (U, W) is the coefficient of the monomial x_{U ∪ W} in P.

**Rank**: 
```
rank_ℚ(M_{A,B}(P)) = the rank of M over the rational numbers
```

**Key Property**: If M contains an identity submatrix of size k×k, then rank ≥ k.

---

## Circuit Size Definition

For the purpose of this project:

**Boolean Circuit**: A finite directed acyclic graph where:
- Input nodes are labeled with variables x₁, x₂, ..., x_n
- Each internal node is labeled with a gate: AND, OR, or NOT
- AND and OR gates have arbitrary fan-in (not limited to 2)
- NOT gates have fan-in 1
- There is a distinguished output node
- Each gate output can feed into arbitrarily many subsequent gates (arbitrary fan-out)
- Depth is unrestricted
- Gates can be reused (gate sharing is allowed)

**Circuit Size C_Bool(f)**:
```
C_Bool(f) = minimum number of gates needed to compute f
```

This is the standard definition used in complexity theory for unrestricted circuits.

---

## Complexity Classes and Implications

**NP-Completeness**: The directed Hamiltonian Path decision problem is NP-complete.

**Circuit Lower Bounds and P ≠ NP**:
If C_Bool(H_v) ≥ 2^{Ω(v^ε)} for constants c, ε > 0, then P ≠ NP.

This is because:
1. Superpolynomial unrestricted circuit lower bounds for any NP-complete problem implies P ≠ NP
2. N = v(v−1) = Θ(v²), so this implies C_Bool(H_v) ≥ 2^{Ω(N^{ε/2})}
3. No known polynomial-time algorithm computes H_v using 2^{Ω(N^{ε/2})} gates for any fixed ε > 0

**Current Status**: This is the main target. It has not been proved.


## Boolean–Counting Rank Comparison

For the partition in which A consists of all arcs entering or leaving vertex 0 and B consists of all other arcs, the Hamiltonian-path counting polynomial satisfies

    rank_F(M_{A,B}(HP_v)) ≤ v(v−1)

over every field. A path uses either one incident arc at vertex 0 (if 0 is an endpoint) or one incoming and one outgoing arc with distinct other endpoints (if 0 is internal), giving at most 2(v−1)+(v−1)(v−2)=v(v−1) nonzero rows.

For each size v, choose a prime p>v!. On Boolean inputs, Fermat's little theorem gives H_v=HP_v^(p−1) over F_p. Repeated squaring adds O(log p) gates to an arithmetic circuit for HP_v. This circuit computes the same Boolean function on the cube, but its output polynomial need not be multilinear. It therefore does not determine the coefficient rank of ML(H_v). See [the detailed comparison note](../rank_work/boolean_counting_transfer.md).
