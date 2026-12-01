# Failed Approaches and Counterexamples

This document preserves approaches that did not yield lower bounds, along with the counterexamples or obstacles that stopped them.

**Purpose**: Prevent repeated effort on approaches known to fail, and provide guidance on what properties a successful measure must have.

---

## 1. Sensitivity-Set Counting Measures

### Attempted Measure

Define measures based on the number of distinct sets of sensitive variables:

```
Φ₁(f) = max_a |{S : S is the set of variables sensitive to a under restriction a}|

Φ₂(f) = max_a |{T : T is the set of critical variables for some output under restriction a}|
```

### Why It Seemed Promising

- Sensitivity measures are known in circuit complexity
- They seem to correlate with circuit size for some functions
- Computing Φ(f) only requires analyzing function structure, not circuits

### Why It Failed

**Counterexample: Majority Function**

For MAJ_n (majority of n variables):
- Φ₁(MAJ_n) is large (many different sensitivity sets under restrictions)
- But C_Bool(MAJ_n) = Θ(n) (linear size)

**Lesson**: A measure that is large for linear-size functions cannot be a general circuit lower-bound measure.

### What This Teaches Us

Sensitivity alone does not capture circuit complexity. We need a measure that accounts for:
1. How sensitive variables interact
2. Gate reuse and subcomputation sharing
3. The structure imposed by specific functions

---

## 2. Residual Diversity Without Composition

### Attempted Framework

Define:
```
Ψ(f) = max_partition D_f(X)
```

Hope: If Ψ(f) is large, then C_Bool(f) is large.

### Why It Seemed Promising

- We proved D_f(X) ≤ 2^{s+1}
- For some functions, Ψ(f) is indeed large
- Inverse: If Ψ(f) is large, maybe s must be large?

### Why It Failed

**Problem: No Composition Inequality**

For functions g and h:
```
Ψ(g ∧ h) ≱ Ψ(g) + Ψ(h) + O(1)
```

Counterexample: Let f(x, y) = x₁ AND (y₁ OR y₂ OR ... OR y_n).

- Ψ(AND) is small (at most 2 residuals)
- Ψ(OR_n) can be large
- But Ψ(f) might not combine in predictable ways

**Consequence**: Without a composition inequality, we cannot build a lower-bound argument for complex functions.

### What This Teaches Us

Any valid lower-bound measure must satisfy:
- Composition inequalities (for AND, OR, NOT)
- Consistency with circuits (D_f(X) bounds work, but need inverse)
- Universal applicability (must work for all Boolean functions)

---

## 3. Exact Ψ₃ Measure Failure

### Attempted Measure

For v=4, N=12, e=(0,1), we computed:

| k | H₄ | P_e | f₄ |
|---|----|----|-----|
| 3 | 1298 | 1291 | 503 |

Initial hope: 1298 >> 503 means H₄ is "harder" than f₄.

### Why It Seemed Promising

- Clear numerical separation for a specific function
- Exact computation on small instances
- Seemed to distinguish H_v from f_v

### Why It Failed

**Problem 1: Non-Universality**
- The measure is specific to v=4
- Doesn't scale to larger v in an obvious way
- Different distinguished edges give different separations

**Problem 2: Doesn't Distinguish from Harder Problems**
- Parity also has large Ψ₃
- But parity has exponential circuit size (over MOD gates)
- Measure doesn't distinguish circuit-hard from circuit-easy

**Problem 3: Limited Proof Strategy**
- Finite enumeration is not asymptotic proof
- Even if Ψ₃(H_v) ≥ 2^v for all v, what does it imply?
- Without a composition inequality, cannot build a proof

### What This Teaches Us

Finite enumerations are valuable for:
- Testing conjectures
- Discovering patterns
- Validating small-case properties

But they cannot:
- Prove asymptotic lower bounds
- Replace compositional arguments
- Stand alone as evidence for hardness

---

## 4. Gate-Sharing Assumptions

### Attempted Assumption

Assume (without proof) that if D_f(X) is large, then:
```
C_Bool(f) ≥ Ω(log D_f(X))
```

(Or some other function of D_f(X).)

### Why It Seemed Promising

- Intuitive: many residuals should require many gates
- Could give a path to lower bounds
- Analogous to communication complexity lower bounds

### Why It Failed

**No Proof of the Inequality**

This is exactly the gate-sharing problem. The assumption cannot be validated without understanding how circuits reuse gates across restrictions.

**Counterexamples Show It's False**

Consider f(x, y) = x₁ ∨ (x₂ AND x₃ AND ... AND x_n AND y₁ AND y₂ AND ... AND y_m):

- Partition X = {x₁, x₂, ..., x_n}, Y = {y₁, ..., y_m}
- Depending on y assignment, residuals are either x₁ ∨ (...) or just x₁
- D_f(X) is not huge
- But if we design f carefully, D_f could be exponential in m while C_Bool(f) is linear in n

### What This Teaches Us

The gate-sharing problem is fundamental. We cannot assume composition inequalities without proof.

Any proposed theorem must:
1. State exactly what it assumes
2. Provide rigorous proof or test against counterexamples
3. Not hide the assumption as a "fact"

---

## 5. Cumulative Residual Counting

### Attempted Measure

Define:
```
D_f(all) = ∑_partition D_f(partition)
```

Hope: If D_f(all) is large, then C_Bool(f) must be large.

### Why It Seemed Promising

- Summing over all partitions captures global information
- Could avoid issues with single-partition measures

### Why It Failed

**Counterexample: Linear AND**

For f_n(x) = x₁ ∧ x₂ ∧ ... ∧ x_n (the AND function):

- C_Bool(f_n) = n - 1 (linear size)
- For partition X = {x₁}, Y = {x₂, ..., x_n}:
  - D_f(X) = 2 (either 0 or x₁)
- For partition X = {x₁, x₂}, Y = {x₃, ..., x_n}:
  - D_f(X) = 3 (can be 0, x₁, or x₁ ∧ x₂)
- For many partitions, D_f is small
- Sum ∑ D_f(partitions) is at most 2^{2^n} but that's a trivial bound

**Key Issue**: 
```
∑_partition D_f(partition) ≤ 2^n · 2^n = 2^{2n}
```

(rough bound; each partition contributes at most 2^n, there are at most 2^n partitions)

This trivial bound is too weak to give a circuit lower bound for linear functions.

### What This Teaches Us

Summing measures over all partitions dilutes the information. A single well-chosen partition might give better bounds than averaging over all.

---

## 6. Majority and Balance Measures

### Attempted Framework

For restricted Boolean functions, measure the maximum balance:

```
Balance(f|_restrict) = max(count of 1s, count of 0s) on inputs of this restriction
```

Idea: If a circuit must maintain high balance on many restrictions, it needs large size.

### Why It Seemed Promising

- Majority functions are "balanced" in some sense
- Balance might be hard to maintain with small circuits

### Why It Failed

**Counterexample: Majority Function**

For MAJ_n:
- C_Bool(MAJ_n) = Θ(n)
- But MAJ_n is maximally balanced (almost equal 1s and 0s)
- Maximum balance doesn't imply large circuits

**Lesson**: Balance is not correlated with circuit size. We need measures tied to actual circuit structure or algebraic properties.

---

## 7. Minimal True Points Signature

### Attempted Measure

Define:
```
Signature(f) = set of minimal true points of f
```

Idea: If two functions have the same minimal true points, they have the same circuit complexity.

### Why It Seemed Promising

- Minimal true points are fundamental to Boolean functions
- Different functions might have different signatures
- Could characterize circuit complexity via signatures

### Why It Failed

**Counterexample: H_v and f_v**

Both H_v and f_v have the same minimal true points: directed Hamiltonian path edge sets.

But intuitively:
- f_v should be harder (requires checking cardinality)
- H_v is monotone
- Yet algebraically (at the multilinear level), they have the same degree-(v−1) component

**Lesson**: Two functions can have identical minimal true points and minimal algebraic structure, yet differ significantly in circuit complexity.

This shows that circuit complexity depends on:
- Global structure (not just minimal points)
- Higher-degree polynomial components
- Non-polynomial properties (gate reuse, etc.)

---

## Summary of Lessons

| Measure | Why It Failed | Lesson |
|---------|--------------|--------|
| Sensitivity | Works for some functions, not others | Need universal bounds |
| Residual diversity | No composition inequality | Compositionality is essential |
| Ψ₃ finite enumeration | Non-asymptotic, non-universal | Need asymptotic theorems |
| Gate-sharing assumptions | Unproven (the main problem!) | Cannot assume what we need to prove |
| Cumulative counting | Dilutes information too much | Focus on strong single partitions |
| Balance measures | Doesn't correlate with complexity | Need structure-dependent measures |
| Minimal true points | Multiple functions share points | Minimal points insufficient for complexity |

---

## What a Successful Measure Must Have

Based on these failures, a valid circuit lower-bound measure must:

1. ✅ **Apply universally**: Work on AND, OR, NOT, XOR, majority, threshold, etc.
2. ✅ **Give tight bounds on simple functions**: Distinguish circuit-easy from circuit-hard
3. ✅ **Satisfy composition inequalities**: Allow inductive proofs
4. ✅ **Avoid trivial counterexamples**: Not defeated by padding or artificial constructions
5. ✅ **Connect to circuit size**: Have a proven transfer theorem
6. ✅ **Handle gate reuse**: Account for fan-out and subcircuit sharing
7. ✅ **Be computable or approximable**: Practically usable for proofs

---

## Status

**Preservation Purpose**: ✅ **Complete**

This document preserves all major failed approaches and why they failed. Use this to avoid reinventing dead-end strategies.

**Active Research**: The gate-sharing problem remains open, and any new proposed measure should be tested against all the counterexamples listed here.
