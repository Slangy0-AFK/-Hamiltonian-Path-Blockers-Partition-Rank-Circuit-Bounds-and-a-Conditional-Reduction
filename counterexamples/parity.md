# Parity: sensitivity and unateness controls

For `Q_n=x_1⊕⋯⊕x_n`, flipping any one bit changes the output at every
input, so the sensitivity is exactly `n` at each input. Nevertheless,
a chain of `n−1` XORs computes it; replacing each XOR by a constant-size
AND/OR/NOT circuit gives `O(n)` fan-in-two Boolean gates. High
sensitivity or a large collection of sensitive pairs therefore does not,
without additional hypotheses, imply superpolynomial circuit size.

Using the labeled `Ψ_k` definition in [majority.md](majority.md), for
`0≤k≤n−1`,

```
Ψ_k(Q_n) = binom(n−1,k) · (1 if k=0, otherwise 2).
```

The residual is parity on the free variables, possibly complemented;
for `k≥1` both parities of the fixed bits occur for each fixed set.
All free variables remain essential, identifying that set from the
support. This is exponential at a middle `k`, despite linear circuit
size.

With at least two free variables, neither parity nor its complement is
unate: for any free variable, toggling a second free variable reverses
the direction in which changing the first affects the output. With one
free variable the residual is a literal or its negation, and with none it
is constant, hence unate. Therefore a unate filter excludes the
multi-variable parity residuals, but not AND, OR, or majority; it is not
a general circuit lower-bound argument.
