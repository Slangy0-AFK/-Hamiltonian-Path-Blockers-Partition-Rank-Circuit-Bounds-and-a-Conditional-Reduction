# Majority: a critical-set and unate control

Let `M_n(x)=1` iff `∑x_i ≥ t`, where `t=⌊n/2⌋+1`.
Use labeled residual functions on the original variables: fixed coordinates
are ignored by the function, but the remaining variable names are retained.
For `0≤k≤n−1`, fix `k` variables other than `i`; count the distinct
residuals in which `i` is essential, and maximize over `i`. Call this
quantity `Ψ_k`.

If `a` of the fixed bits are 1, the residual is the threshold
`∑ free bits ≥ t−a` on `n−k` variables. It retains `i` exactly when
`1≤t−a≤n−k`. Each such threshold depends on every free variable, so
different fixed sets have different supports; different `a` give different
threshold functions. Therefore

```
Ψ_k(M_n) = binom(n−1,k) · L,
L = max(0, min(k,t−1) − max(0,t−(n−k)) + 1).
```

In particular `L≥1`, and at `k=⌊(n−1)/2⌋` this is exponential in `n`.
Yet majority has an `O(n²)` fan-in-two AND/OR circuit, for example by
the dynamic program `T(i,j)=T(i−1,j) ∨ (x_i ∧ T(i−1,j−1))` with the
usual constant boundary cases. Thus large `Ψ_k`, many essential
restrictions, or many critical configurations alone cannot imply a
superpolynomial general circuit lower bound.

Every restriction is monotone and hence unate. Also, restrictions need
not stay balanced: fixing `t` inputs to 1 makes the function constant 1.
These controls refute any claim of universal restriction balance or that
the unate filter alone removes all such simple functions.
