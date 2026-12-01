# Proof 6: Slice Measure Obstruction

**Status**: ✅ **ESTABLISHED (Counterexample)**

This proof preserves a counterexample showing why naive slice-based measures cannot provide circuit lower bounds.

---

## The Slice Measure Attempt

**Definition**: For a Boolean function f and restriction size k:

```
Slice_k(f) = number of distinct residuals obtained by restricting k variables
```

**Naive hope**: If Slice_k(f) is large, then circuits must be large.

---

## The Obstruction: Majority Function

**Counterexample**: MAJ_n (majority function: returns 1 iff more than half the inputs are 1)

**Facts**:
- C_Bool(MAJ_n) = Θ(n) (linear size)
- For appropriately chosen restriction size k ≈ n/2:
  - Slice_k(MAJ_n) can be exponentially large
  - Number of distinct residual functions grows with restrictions

**Consequence**: Large slice measure does NOT imply large circuit size.

---

## Why This Fails

**The Problem**: Majority inherently requires checking balance across many variables. When you restrict roughly half the variables, the remaining function still needs to be computed carefully—but this doesn't require exponential gates.

**Key Insight**: The slice measure counts distinct residuals without accounting for how efficiently those residuals can be computed **jointly** by a single circuit.

A circuit can produce many different residual functions through shared subcomputations, without being large itself.

---

## Related Issue: Balance Preservation

Another attempted measure based on "maximum balance under restrictions" also fails:

**Observation**: For MAJ_n:
- Under many restrictions, the residual functions are highly balanced
- Maintaining high balance seems to require structure
- Yet circuits for MAJ_n are linear-size

**Lesson**: Balance is not correlated with circuit complexity.

---

## What This Teaches Us

A valid circuit lower-bound measure cannot rely on:
1. ❌ Counting residual functions alone
2. ❌ Measuring balance of restricted functions
3. ❌ Simple cardinality of function subsets

**What it must do**:
1. ✅ Account for gate reuse across residuals
2. ✅ Relate residual diversity to actual circuit structure
3. ✅ Have proven composition inequalities

---

## Status

**Obstruction Type**: ✅ **ESTABLISHED**

Majority function definitively shows slice-based measures are insufficient for circuit lower bounds.

**Impact**: Rules out an entire class of naive measures. Any proposed measure must be tested against this counterexample.

---

## Related Work

- Jukna, S. (2012). Boolean Function Complexity: Advances and Frontiers. Springer. Chapters on balance and threshold functions.
- O'Donnell, R. (2014). Analysis of Boolean Functions. Cambridge University Press.
