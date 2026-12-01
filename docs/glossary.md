# Glossary

## Core Concepts

### Boolean Function
A function f: {0,1}^n → {0,1}. Each input is a binary string; output is a bit.

### Boolean Circuit
A directed acyclic graph computing a Boolean function using AND, OR, and NOT gates.

**Unrestricted Circuit**: Arbitrary depth, fan-out, gate sharing allowed.

### Hamiltonian Path
A path through a directed graph visiting each vertex exactly once.

**Directed Hamiltonian Path**: Path where each edge has a specified direction; we move from vertex i to vertex j using edge x_{ij}.

### HAMPATH Problem
Decision problem: "Does the given directed graph contain a Hamiltonian path?"

**NP-Complete**: HAMPATH is in NP and is NP-hard.

### Critical Edge
An edge e is critical in a directed graph if every Hamiltonian path contains e.

**Critical-Edge Function P_e**: Returns 1 iff edge e is critical (exists in a Hamiltonian path and removing it eliminates all paths).

---

## Functions in This Project

### H_v(x) - Hamiltonian Path Function
Boolean function: 1 iff the N = v(v−1) edge variables encode a Hamiltonian path.

**DNF**: ⋁_{π ∈ S_v} ⋀_{i=1}^{v−1} x_{π_i, π_{i+1}}

**v! disjuncts** (one per permutation).

### P_e(x) - Critical-Edge Function
Boolean function: 1 iff edge e is critical (must be in every Hamiltonian path).

**Definition**: H_v(x) ∧ ¬H_v(x|_{x_e=0})

**Relationship**: C_Bool(P_e) ≤ 2·C_Bool(H_v) + O(1)

### f_v(x) - Exact-Path Slice
Boolean function: 1 iff the edge set is exactly a single Hamiltonian path.

**Definition**: H_v(x) ∧ 𝟙[|x| = v−1]

**Multilinear property**: [ML(f_v)]_{v−1} = HP_v (same as H_v).

### HP_v - Hamiltonian-Path Polynomial
Polynomial: ∑_{π ∈ S_v} ∏_{i=1}^{v−1} x_{π_i, π_{i+1}}

v! monomials, degree v−1, coefficient ±1.

---

## Complexity Classes

### P (Polynomial Time)
Problems solvable in polynomial time by a deterministic Turing machine.

### NP (Nondeterministic Polynomial Time)
Problems whose solutions can be **verified** in polynomial time.

**Examples**: HAMPATH, SAT, TSP decision version.

### NP-Complete
A problem in NP that is as hard as any other NP problem.

**Property**: If any NP-complete problem has a polynomial algorithm, then P = NP.

### P ≠ NP Conjecture
Currently unproven assumption that P ≠ NP (many believe it's true).

---

## Circuit Complexity

### C_Bool(f) - Circuit Size
Minimum number of gates (AND, OR, NOT) in any Boolean circuit computing f.

**Unrestricted**: No limits on depth, fan-in, fan-out, or gate sharing.

### Superpolynomial Lower Bound
C_Bool(f_v) ≥ 2^{Ω(v^ε)} for some ε > 0.

**Goal**: Prove this for HAMPATH (would imply P ≠ NP).

---

## Algebraic Concepts

### Multilinear Polynomial
Polynomial where each variable appears with exponent 0 or 1.

**Example**: x₁x₂ + x₁x₃ + x₂x₃ (over reals/rationals).

### Coefficient Matrix
For polynomial P = ∑ c_S x_S and partition E = A ⊔ B:

M_{A,B}(P)_{U,W} = c_{U∪W} (entry at (U,W) is coefficient of x_{U∪W}).

### Rank (of coefficient matrix)
Over the rationals (or other fields): dimension of image of M.

**Identity submatrix**: If M contains a k×k identity block, rank ≥ k.

---

## Measures and Bounds

### D_f(X) - Distinct Residuals
For Boolean function f and variable partition X ⊔ Y:

Number of distinct Boolean functions obtained by fixing variables in Y and varying X.

**Bound**: D_f(X) ≤ 2^{|X|} and D_f(X) ≤ 2^{s+1} (where s = circuit size).

### Ψ_k(f) - Residual Diversity Measure
For restriction size k:

Ψ_k(f) = max_i |{distinct residuals of size-k restrictions where variable i is essential}|

**Current status**: Useful for computing finite instances, but no general lower-bound theorem proven.

---

## Research Status Labels

### ✅ Established
Theorem fully proved, all assumptions stated.

### ⚠️ Verification Required
Proof strategy outlined, but independent verification needed.

### ❌ Open
Problem not solved; remains as research question.

### ❌ Failed
Attempted approach shown to be inadequate or false.

---

## Key Results Summary

| Result | Status | Lower Bound |
|--------|--------|------------|
| Residual diversity single-partition | Established | D_f(X) ≤ 2^{s+1} |
| Multilinear degree for H_v | Established | Degree ≥ v−1 |
| Coefficient-matrix rank | Established | Rank ≥ 2^⌊(v−2)/2⌋ |
| Conditional transfer to H_v | Established | IF P_e then H_v (factor of 2) |
| Superpolynomial H_v lower bound | Open | 2^{Ω(v)} (main target) |
| Gate-sharing theorem | Open | (central missing piece) |
| P ≠ NP | Open | (follows from H_v lower bound) |

---

## Related Fields

### Computational Complexity Theory
Study of how much time and space are needed to solve problems.

**Relevant**: Circuit lower bounds, Boolean function complexity, NP-completeness.

### Boolean Function Theory
Study of Boolean functions, their properties, and representations.

**Relevant**: Multilinear polynomials, sensitivity, degree, certificate complexity.

### Representation Theory
Study of groups acting on vector spaces.

**Relevant**: Character theory, hook representations for counting Hamiltonian paths.

---

## Notation Reference

| Symbol | Meaning |
|--------|---------|
| H_v | Hamiltonian path Boolean function |
| P_e | Critical-edge function for edge e |
| f_v | Exact-path slice function |
| HP_v | Hamiltonian-path polynomial |
| C_Bool(f) | Circuit size of Boolean function f |
| ML(f) | Multilinear polynomial of f |
| [ML(f)]_d | Degree-d component of ML(f) |
| D_f(X) | Number of distinct residuals |
| Ψ_k(f) | Residual diversity measure |
| S_v | Symmetric group (all permutations of v elements) |
| M_{A,B}(P) | Coefficient matrix of polynomial P |
| rank(M) | Rank of matrix M (over rationals) |
| ⊔ | Disjoint union |
| ⟹ | Implies |
| Θ | Asymptotic order (up to constants) |
| Ω | Asymptotic lower bound (up to constants) |

---

## Recommended Reading

### For Complex Theory Basics
- Arora, S., & Barak, B. (2009). Computational Complexity: A Modern Approach.
- Sipser, M. (2013). Introduction to the Theory of Computation (3rd ed.).

### For Boolean Function Theory
- Jukna, S. (2012). Boolean Function Complexity: Advances and Frontiers.
- Nisan, N., & Szegedy, M. (1994). "On the Degree of Boolean Functions as Real Polynomials."

### For Circuit Lower Bounds
- Razborov, A. A. (1989). "On the Method of Approximations."
- Yao, A. C. (1985). "Separating the Polynomial-Time Hierarchy by Oracles."

---

## Common Misconceptions

**Misconception 1**: "If H_v has many disjuncts, then circuits must be large."
- **Fact**: Many disjuncts help in DNF form, but circuits can be much smaller through clever gate sharing.

**Misconception 2**: "Algebraic rank automatically gives circuit lower bounds."
- **Fact**: Rank is necessary but not sufficient; need a gate-sharing theorem to convert rank to circuit size.

**Misconception 3**: "Finite computations prove asymptotic results."
- **Fact**: Finite enumerations support conjectures but don't prove asymptotic theorems.

**Misconception 4**: "P ≠ NP is settled."
- **Fact**: It's one of the greatest open problems in mathematics and computer science.

---

## Resources

- Main paper template: `paper/main.tex`
- Mathematical background: `docs/mathematical_background.md`
- Proof repository: `proofs/` directory
- Experiments: `experiments/` directory
- Failed approaches: `research/failed_approaches.md`

---

## Questions?

- Look up a term in this glossary
- Read the mathematical background document
- Check the README for quick start guides
