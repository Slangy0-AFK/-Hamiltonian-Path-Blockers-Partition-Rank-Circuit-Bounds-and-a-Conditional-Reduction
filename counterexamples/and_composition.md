# Explicit failure of additive AND composition

Use the labeled `Ψ_k` definition from [majority.md](majority.md): the
maximum, over variables `i`, of the number of distinct residual functions
from fixing exactly `k` other variables that still depend essentially on
`i`. An elementary ceiling is
`Ψ_k(F) ≤ binom(n−1,k)2^k ≤ binom(n,k)2^k` for `0≤k≤n−1`.

For every integer `m≥2`, let `n=2m`, `k=2`,

```
g = x_1∧⋯∧x_m,       h = x_{m+1}∧⋯∧x_{2m}.
```

For `i` in the support of `g`, a residual retaining `i` must set each
fixed variable in that support to 1. The fixed support subset can have
size 0, 1, or 2, and all choices are possible by filling the remaining
fixed slots from the other block. Its remaining labeled support determines
the residual. If `i` is outside the support there are no `i`-essential
residuals. Consequently

```
Ψ_2(g) = Ψ_2(h) = 1 + (m−1) + binom(m−1,2).
Ψ_2(g∧h) = binom(2m−1,2).
```

The second formula follows because every fixed variable must be set to 1,
and different fixed sets produce different labeled conjunctions. The
additive gap is

```
Ψ_2(g∧h) − Ψ_2(g) − Ψ_2(h) = m²−2m−1.
```

It tends to infinity. Thus no inequality
`Ψ_k(g∧h) ≤ Ψ_k(g)+Ψ_k(h)+O(1)` with a uniform constant holds in
general, even for disjoint monotone ANDs and fixed `k=2`. This is a
counterexample to that specific composition rule, not to all conceivable
gate-sharing bounds. If residuals are compressed by deleting variable
labels, these counts need not apply.

See also [residual-composition.md](residual-composition.md) for a
separate fixed-partition product inequality and its counterexamples.
