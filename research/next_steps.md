# Next steps

1. Define the target family, graph encoding, pivotal predicate, and
   whether variable labels survive restrictions. Specify every endpoint
   (`k=0`, `k=n−1`, `X=∅`, and `X=V`).
2. Independently enumerate small instances of the *same* statistic as
   the theorem, including all distinguished variables if a maximum is
   claimed. Compare labeled and compressed conventions explicitly.
3. Before proposing asymptotic bounds, test AND, OR, majority, parity,
   constants, shared subcircuits, and the disjoint-AND counterexample.
   Record failures as failures, not as evidence for a theorem.
4. State a model-specific gate-sharing lemma, including gate basis,
   fan-out, resource measured, and all parameter-dependent constants.
   Prove the base and every gate step before applying induction.
5. Apply the proved homogeneous-component and minimal-true-point
   equalities only with the definitions in [research_log.md](research_log.md).
   Do not infer equality of the full functions or their complexity.
6. If a restricted-model theorem survives, state a separate rigorous
   bridge to any stronger claimed model and address the barriers listed
   in [frontier.md](frontier.md).
