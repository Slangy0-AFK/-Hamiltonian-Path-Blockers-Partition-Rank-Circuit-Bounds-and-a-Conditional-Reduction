# Unate-filter controls

A Boolean function is unate if every variable has a fixed direction of
monotonicity, allowing a different direction for each variable. Constants
are unate. Restrictions of monotone functions remain monotone and thus
unate; this includes AND, OR, and majority. All have polynomial-size
circuits, and AND and OR have linear-size circuits.

Parity and its complement on at least two variables are not unate, as
shown in [parity.md](parity.md). Consequently a unate-residual filter
does eliminate this parity control in that regime, but does **not**
eliminate the AND, OR, and majority obstructions. In particular,
retaining only unate residuals does not rescue the additive `Ψ_k`
composition inequality: every residual in
[and_composition.md](and_composition.md) is monotone.

This is a qualitative filter statement. Whether a proposed *different*
filtered statistic is valid depends on its precise definition, endpoint
handling, and gate-composition lemma.
