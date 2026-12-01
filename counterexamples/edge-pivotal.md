# Edge-pivotal reachability: a failed residual formula

## Definition and counterexample

Consider directed reachability from `s` to `t` on a fixed vertex set,
with edge variables `x_ij`. Let `F(x)` be 1 iff a directed `s`-to-`t`
path exists, and let

```
P_e(x) = F(x) ∧ ¬F(x with x_e := 0).
```

This is the *present-edge pivotal indicator*. The Boolean derivative
`F|_{x_e=1} ∧ ¬F|_{x_e=0}` has the same value when `x_e=1` but is
independent of `x_e`; definitions must not be interchanged.

Take vertices `0,1,2,3`, source `0`, target `3`, and `e=(1,2)`.
Fix `x01=x23=1`, and choose `x12=1`, `x30=0`,
`x02=x21=x13=1`; any unmentioned edges can be set to 0.
The path `0→1→2→3` uses `e`, but `0→2→1→3` survives deleting
it. Therefore `P_e=0`, while `x12∧¬x30=1`. This is a complete
counterexample to the proposed identity after *only* the stated
restrictions, and any count derived solely from that identity is
unjustified. It also works for the fixed-endpoint Hamiltonian-path
predicate: both displayed paths visit all four vertices.

## Exact identity and a controlled restriction

For arbitrary `s,t,e=(u,v)`, let `R_ab` denote reachability from `a`
to `b` in the graph with `e` removed, using the convention that a
vertex reaches itself by the empty path. Then

```
P_e = x_e ∧ R_su ∧ R_vt ∧ ¬R_st.
```

Indeed, if `P_e=1`, an `s`-to-`t` path must use `e`; its prefix and
suffix witness the first two reachabilities, and `R_st=0`. Conversely,
the prefix, `e`, and suffix form a walk from `s` to `t`; a walk contains
a path, and `¬R_st` makes `e` necessary. All three `R` terms are
evaluated with `e` absent. This identity is for ordinary reachability,
not asserted for Hamiltonian paths.

As a concrete exact count, use the same four vertices with
`x01=x23=x21=1`; let `x12,x02,x13,x30` vary independently, and set
every other directed edge variable to 0. An edge entering the source
cannot affect ordinary reachability, and deleting `e` leaves a path
precisely when `x02=1` or `x13=1`. Therefore on this subcube

```
P_e = x12 ∧ ¬x02 ∧ ¬x13.
```

Exactly 2 of the 16 assignments satisfy it (`x30` is free).
The proposed `x12∧¬x30` instead accepts 4 of 16; the two predicates
disagree on 4 of 16. These counts apply only to this explicitly
specified four-dimensional subcube, not to an unspecified global
count. A valid simplification requires restrictions that actually
control *all* alternate paths; fixing only the displayed path edges
does not do so.
