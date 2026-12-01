# Core Functions: H_v, P_e, f_v

This document provides detailed definitions and properties of the three main Boolean functions studied in this project.

---

## Directed Hamiltonian Path Function (H_v)

### Definition

For v ≥ 2, the directed Hamiltonian Path function is:

```
H_v: {0,1}^{v(v−1)} → {0,1}

H_v(x) = 1 iff the directed edge set encodes a Hamiltonian path
```

### Formal Definition (DNF)

```
H_v(x) = ⋁_{π ∈ S_v} ⋀_{i=1}^{v−1} x_{π_i, π_{i+1}}
```

where:
- S_v is the set of all permutations of {1, 2, ..., v}
- For permutation π = (π_1, π_2, ..., π_v), the conjunction ⋀_{i=1}^{v−1} x_{π_i, π_{i+1}} represents the path π_1 → π_2 → ... → π_v
- The disjunction combines all v! permutations

### Properties

1. **Monotone**: H_v is a monotone Boolean function
   - If H_v(x) = 1 and x ≤ y (componentwise), then H_v(y) = 1
   - Proof: If edge set x contains a Hamiltonian path, so does any superset

2. **High dimension**: H_v has N = v(v−1) variables

3. **Large DNF**: H_v has v! clauses in DNF

4. **Complexity**: Circuit size is at least exponential in v (but how large?)

### Examples

**v = 2**: 
- Variables: x_{1,2}, x_{2,1}
- H_2(x) = x_{1,2} ∨ x_{2,1}
- Either a path 1→2 or 2→1 exists

**v = 3**:
- 6 variables: x_{1,2}, x_{1,3}, x_{2,1}, x_{2,3}, x_{3,1}, x_{3,2}
- H_3 is the OR of 6 permutations:
  - (1,2,3): x_{1,2} ∧ x_{2,3}
  - (1,3,2): x_{1,3} ∧ x_{3,2}
  - (2,1,3): x_{2,1} ∧ x_{1,3}
  - (2,3,1): x_{2,3} ∧ x_{3,1}
  - (3,1,2): x_{3,1} ∧ x_{1,2}
  - (3,2,1): x_{3,2} ∧ x_{2,1}

---

## Critical-Edge Function (P_e)

### Definition

For a fixed directed edge e ∈ E:

```
P_e(x) = H_v(x) ∧ ¬H_v(x|_{x_e=0})
```

**Interpretation**: P_e(x) = 1 iff:
- The edge set contains at least one Hamiltonian path, AND
- Removing edge e destroys all Hamiltonian paths

**Consequence**: P_e = 1 exactly when edge e is critical/essential in every Hamiltonian path.

### Formal Definition

Using the monotonicity of H_v:

```
P_e(x) = x_e ∧ H_v|_{x_e=1} ∧ ¬H_v|_{x_e=0}
```

Equivalently:

```
P_e(x) = x_e ∧ (H_v|_{x_e=1} \ H_v|_{x_e=0})
```

### Properties

1. **Dependence on e**: P_e is different for each edge e
   - Different edges have different criticality structures

2. **Monotone in x_e**: P_e is increasing in x_e
   - Setting x_e = 1 can only increase P_e

3. **Non-monotone overall**: P_e is not monotone in all variables
   - The negation ¬H_v|_{x_e=0} introduces non-monotonicity

4. **Relationship to H_v**:
   - P_e is true only on a subset of inputs where H_v is true
   - P_e is sparse compared to H_v

### Circuit-Size Reduction

**Theorem**:
```
C_Bool(P_e) ≤ 2·C_Bool(H_v) + O(1)
```

**Proof Sketch**:
1. Build circuit for H_v|_{x_e=1}: copy H_v circuit, set x_e = 1
2. Build circuit for H_v|_{x_e=0}: copy H_v circuit, set x_e = 0
3. Apply NOT to result of step 2
4. Apply AND to x_e, result of step 1, and result of step 3
5. Total gates: 2·(size of H_v circuit) + 1 AND gate + 1 NOT gate

**Inverse Implication**:
```
C_Bool(H_v) ≥ [C_Bool(P_e) − O(1)] / 2
```

This is the key: **proving a superpolynomial lower bound for P_e implies one for H_v**.

---

## Exact-Path Slice (f_v)

### Definition

```
f_v(x) = H_v(x) ∧ 𝟙[|x| = v−1]
```

where 𝟙[|x| = v−1] is the predicate "exactly v−1 variables equal 1."

**Interpretation**: f_v returns 1 iff the edge set is **exactly** a single directed Hamiltonian path (not more, not less).

### Formal Definition (Alternative)

```
f_v(x) = 1 iff:
  - The edge set contains exactly v−1 edges, AND
  - These v−1 edges form a Hamiltonian path
```

### Properties

1. **Sparse**: f_v is true on relatively few inputs
   - For each of v! Hamiltonian paths, there is a small neighborhood where f_v = 1

2. **Weight-restricted**: f_v only returns 1 on inputs of Hamming weight exactly v−1

3. **Different from H_v**: Despite related definition, f_v ≠ H_v
   - H_v = 1 when ≥ 1 path exists
   - f_v = 1 when exactly 1 path exists

4. **Minimal true points**: The minimal true points of f_v are exactly the edge sets of Hamiltonian paths
   - This is different from P_e, which also has path edge sets as minimal points but adds constraints

### Multilinear Expansion

The multilinear polynomial ML(f_v) can be computed directly:

```
ML(f_v) = ∑_{P ∈ 𝒫_v} x_P · ∏_{e ∉ P} (1 − x_e)
```

**Expansion**:
```
ML(f_v) = ∑_{P ∈ 𝒫_v} ∑_{S ⊆ E\P} (−1)^{|S|} x_P x_S
        = ∑_{P ∈ 𝒫_v} ∑_{S ⊆ E\P} (−1)^{|S|} x_{P∪S}
```

**Degree-(v−1) component**:
```
[ML(f_v)]_{v−1} = ∑_{P ∈ 𝒫_v} x_P = HP_v
```

(The lowest-degree term is when S = ∅ for each path P.)

### Circuit-Size Relationship

```
C_Bool(f_v) ≤ C_Bool(H_v) + O(v² log v)
```

The O(v² log v) term accounts for checking the Hamming weight.

---

## Relationship Between H_v, P_e, and f_v

### Minimal True Points

| Function | Minimal true points |
|----------|-------------------|
| H_v | All directed Hamiltonian path edge sets (and supersets) |
| P_e | Hamiltonian path edge sets that contain edge e and have no other Hamiltonian path without e |
| f_v | Exact directed Hamiltonian path edge sets |

### Domination

- P_e ⊆ H_v (P_e implies H_v)
- f_v ⊆ H_v (f_v implies H_v)

### Degree Analysis

| Function | Degree in ML | Degree-(v−1) component |
|----------|-------------|---------------------|
| H_v | v−1 to N | HP_v |
| f_v | v−1 to N | HP_v |
| P_e | v−1 to N | (unclear; different from HP_v) |

The fact that H_v and f_v have the **same** degree-(v−1) component (HP_v) means that algebraic measures looking at this degree alone cannot distinguish them.

---

## Why These Three Functions?

1. **H_v**: The canonical NP-complete problem for circuits
   - If we can lower-bound H_v, we get P ≠ NP

2. **P_e**: A refined problem focusing on critical edges
   - Might be easier to lower-bound
   - Reductions show it suffices (by factor of 2)

3. **f_v**: A "control" function for testing measures
   - Shares multilinear structure with H_v
   - Should distinguish which measures are valid

---

## Circuit Complexity Status

| Function | Known lower bound | Known upper bound | Main challenge |
|----------|------------------|------------------|--------------|
| H_v | Superpolynomial (from DNF size, # paths) | ~ 2^v · poly(v) | Gate sharing |
| P_e | Unknown | ~ 2^v · poly(v) | Gate sharing |
| f_v | Unknown | ~ 2^v · poly(v) | Weight checking |

---

## Related Functions Not Covered Here

- **Hamiltonian Cycle**: Returns 1 iff the graph contains a Hamiltonian cycle
- **Acyclic Path**: Returns 1 iff no cycles exist (more general than HAMPATH)
- **TSP (Traveling Salesman)**: Weighted version; different complexity model
