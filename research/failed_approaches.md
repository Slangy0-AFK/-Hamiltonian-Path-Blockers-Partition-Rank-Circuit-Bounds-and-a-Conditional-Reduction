# Failed approaches and gate sharing

## Sensitivity, critical sets, and restriction balance

Parity has sensitivity `n` everywhere but a linear-size circuit. AND
has exponentially many labeled middle-level essential residuals but a
linear-size circuit; majority has exponentially many and a quadratic-size
circuit. Thus sensitivity, the raw count of critical configurations,
or a raw count of residuals does not alone give a superpolynomial
general-circuit lower bound. Restriction balance cannot be assumed:
setting one AND input to zero or enough majority inputs to one makes a
constant. See [the controls](../counterexamples/).

## Gate-sharing proposals

**Attempt 1 (refuted):** Suppose a complexity potential were additive
up to a uniform constant at every AND gate. Induction over a circuit
would then charge each gate for potential growth. For the actual
`Ψ_k`, the proposed local inequality fails, even for two disjoint
monotone conjunctions, by an unbounded amount
([explicit family](../counterexamples/and_composition.md)). Hence that
induction has no valid local step.

**Attempt 2 (refuted without a disjointness assumption):** Lower-bound
the gate cost of combining two functions by the sum of their individual
minimum circuit sizes. With fan-in-two AND/OR/NOT gates, take
`g=h=x∧y`. Each needs one gate, but `g∧h=g` needs only one. Two named
outputs can also share the same gate. Even distinct functions can share:
`g=x∧y`, `h=(x∧y)∧z`, and `g∧h=h`.

**Conditional accounting observation:** If a *specified circuit* has
two explicitly designated subcircuits whose gate-node sets are disjoint,
then their gate counts add inside that circuit. This tautology gives no
lower bound on an unrestricted circuit: one must prove that every
allowed implementation has such disjoint subcircuits, which these
examples show cannot be assumed. No such general theorem is established.

**Open proposal:** Find a precisely defined sharing-aware potential and
prove a per-gate inequality valid for reconvergent fan-out, with any
additive term and dependence on `n,k` explicit. It must pass the AND,
OR, majority, parity, and composition controls before being used in an
induction. No valid candidate or general lower bound is claimed here.
