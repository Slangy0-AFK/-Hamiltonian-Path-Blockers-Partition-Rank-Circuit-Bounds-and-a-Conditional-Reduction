# Cumulative residual counting: simple AND obstruction

Let `A_n=∧_{i=1}^n x_i`. Fix a set `S` of assigned variables. If
`0<|S|<n`, its distinct labeled residual functions are exactly zero and
the AND of the unassigned variables. The nonzero residual is unique;
therefore

```
Σ_{S⊆[n], |S|=k} 1 = binom(n,k),    1≤k≤n−1,
Σ_{S⊆[n], |S|=k} D(S) = 2 binom(n,k).
```

Here `D(S)` counts **both** residuals. The first sum is also the sum of
`D(S)−1`, but it is not the sum of `D(S)` itself. Both can be
exponential at a middle level although `A_n` uses only `n−1` fan-in-two
AND gates. Thus summing per-partition counts does not by itself yield
a circuit lower bound; the same gate can be reused across many
partitions.

Endpoint conventions matter. If `S` denotes assigned variables,
`D(∅)=1`, and `D([n])=2` for `n≥1`. If `X` denotes retained variables,
`D(X)=1` when `X=[n]`, and `D(X)=2` otherwise, including `X=∅` when
`n≥1`. The empty conjunction is 1, so for `n=0` the only count is 1.
The exact retained-set cumulative sum and globally deduplicated count
are derived in [residual-composition.md](residual-composition.md).

Moreover `Ψ_k(A_n)=binom(n−1,k)` for `0≤k≤n−1`: the `i`-essential
residuals arise precisely by setting all fixed variables to 1, and
their labeled supports differ. This is exponential in the middle even
though the circuit is linear. Unlabeled compression would instead merge
these conjunctions, and defines a different quantity.
