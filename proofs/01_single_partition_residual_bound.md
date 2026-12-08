# Proof 1: Single-Partition Residual Bound

Let f: {0,1}ⁿ → {0,1} be computed by a fan-in-at-most-two Boolean
circuit of s gates. Partition its inputs as X ⊔ Y and let D_f(X) be
the number of distinct functions of X obtained by fixing all variables
in Y. Then

```
D_f(X) ≤ 2^{s+1}
```

and independently `D_f(X) ≤ 2^{|Y|}`.

## Proof

Keep only gates and inputs that can reach the output. If the output is
itself an input or a constant, at most one variable is relevant and the
claim is immediate. Otherwise suppose the remaining circuit has t ≤ s
gates and r distinct input-variable nodes.

There are at most 2t wires entering gates. Every gate except the output
gate has at least one outgoing wire in the retained circuit, as does
every retained input-variable node. These wires are distinct, so

```
(t−1) + r ≤ 2t,  hence r ≤ t+1 ≤ s+1.
```

Each residual is determined by the values assigned to the relevant
variables in Y, of which there are at most r. Thus there are at most
2^r ≤ 2^{s+1} distinct residuals. Counting all assignments to Y separately
gives the other bound. Constants do not increase the number of relevant
variables. ∎

## Limitation

This gives `s ≥ log₂ D_f(X) − 1`. Since D_f(X) ≤ 2^{|Y|}, the bound
obtained from any single partition is at most |Y|−1 and cannot by itself
prove a superpolynomial circuit lower bound in the input length. The
argument relies on bounded fan-in; the same gate-count bound does not
hold for arbitrary fan-in.
