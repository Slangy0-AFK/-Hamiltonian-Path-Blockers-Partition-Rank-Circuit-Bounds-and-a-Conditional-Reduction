# Residual counts: controls and AND composition

## Conventions

Let `V` be a finite set of Boolean variables and `X ⊆ V` the **retained**
variables. For `a ∈ {0,1}^{V\X}`, write `f_a` for the function on `X`
obtained by fixing `V\X` to `a`. Define

```
D_f(X) = |{ f_a : a ∈ {0,1}^{V\X} }|.
```

Functions are identified by their truth tables, not by their expressions.
Constant functions are included. Thus `1 ≤ D_f(X) ≤ 2^{|V\X|}`;
also `D_f(V) = 1`. If instead a source uses `X` for the **assigned**
variables, its count is `D_f(V\X)` in the present convention. The two
conventions must not be mixed.

## AND control, including the empty set

Let `A_V = ∧_{v∈V} v`, with the empty conjunction equal to 1. Then

```
D_A(X) = 1  if X = V,
         2  if X ≠ V.
```

For `X ≠ V`, assigning all variables outside `X` to 1 leaves `A_X`,
whereas any assignment with an outside 0 leaves the constant 0. These
are distinct even for `X = ∅`: `A_∅ = 1`. For `X = V`, there is just
one outside assignment. In the assigned-variable convention the count
is instead 1 for an empty assigned set and 2 for a nonempty one.

For a concrete cumulative definition, put
`C_A(X) = ∑_{Y⊆X} D_A(Y)`. Then

```
C_A(X) = 2^{|X|+1}     if X ≠ V,
         2^{|V|+1} - 1 if X = V.
```

In particular, when `V` is nonempty, `C_A(∅) = 2`, not 1.
When `V = ∅`, `C_A(∅) = 1`. This is a sum of per-set counts:
it is not the number of globally distinct residual truth tables. Counting
globally across all retained sets, with each residual regarded as a Boolean
function on the common universe `V`, gives `2^{|V|}+1` for nonempty `V`
(one conjunction for each subset, plus zero), and 1 for empty `V`.
Other cumulative definitions need their own calculation.

## A counterexample to multiplicative AND composition

For any Boolean functions `f,g` on `V`,

```
D_{f∧g}(X) ≤ D_f(X) D_g(X).
```

Every residual of `f∧g` is the conjunction of a pair of residuals from
the *same* outside assignment, so the possible pairs are a subset of the
Cartesian product; distinct pairs can also have the same conjunction.
Equality is false even for monotone functions. Take

```
V = {x,y,z}, X = {x,y}, f = x∧z, g = y∧z.
```

At `z=0` their residual pair is `(0,0)` and at `z=1` it is `(x,y)`.
Thus `D_f(X) = D_g(X) = 2` but
`D_{f∧g}(X) = |{0,x∧y}| = 2 < 4`.
This refutes a universal product **equality** or product **lower bound**;
it does not refute the upper bound above.

The upper bound can be tight: with `V={x,y,z,w}`, `X={x,y}`,
`f=x∨z`, and `g=y∨w`, the four outside assignments give
`x∧y`, `x`, `y`, and `1`. Hence all three relevant counts are
`2`, `2`, and `4`. Conversely, `V={z}`, `X=∅`, `f=z`, `g=¬z`
give counts `2`, `2`, and `1`; no general lower bound by either
factor holds without further hypotheses.

These are complete truth-table controls, not a counterexample to an
unspecified stronger theorem with additional hypotheses. Such a theorem
must state its exact composition rule and assumptions before it can be
assessed.
