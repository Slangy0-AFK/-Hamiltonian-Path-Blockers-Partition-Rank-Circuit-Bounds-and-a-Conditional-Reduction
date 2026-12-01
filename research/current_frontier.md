# Current frontier

The status and published barrier references are summarized in
[frontier.md](frontier.md). `P` versus `NP` is open; none of the
controls here proves a general superpolynomial lower bound.

The useful near-term question is narrower: can a precisely specified
residual statistic distinguish a target family from simple functions
while obeying a proved composition rule for a specified model? Raw
labeled `Ψ_k` cannot serve as a general circuit-size lower bound:
AND and majority give exponential values for small circuits, and its
naive additive AND inequality is false. Changing to unlabeled compressed
truth tables changes the statistic, and requires a new theorem and new
controls.

Restricted-model statements are legitimate when their hypotheses are
explicit; they do not automatically transfer to unrestricted circuits
or deterministic polynomial time. Any attempted generalization must
explain fan-out, sharing, uniformity, and the known barriers rather than
assuming them away.
