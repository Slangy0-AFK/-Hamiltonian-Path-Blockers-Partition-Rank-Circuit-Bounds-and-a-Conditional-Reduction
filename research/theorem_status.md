# Theorem and claim status

| Claim | Status | Scope |
|---|---|---|
| `P` versus `NP` | Open | No separation or equality proved here. |
| Single-cut residual bound | Proved | For `s` fan-in-at-most-two gates and retained `X`, `D_f(X)≤min(2^(s+1),2^size(E\X),2^(2^size(X)))`; unrestricted fan-out. See [proof](../proofs/01_single_partition_residual_bound.md). |
| Critical-edge transfer | Proved implication; premise open | `C(P_e)≤2C(H_v)+O(1)`. A superpolynomial lower bound for a suitable `P_e` would transfer to `H_v`; see [proof](../proofs/08_conditional_lower_bound_transfer.md). |
| Explicit coefficient-rank identity submatrix | Proved | An identity of size `2^floor((v−2)/2)` gives at least that rank for a coefficient matrix of `HP_v`, over any field. It is not a Boolean-circuit lower bound; see [proof](../proofs/03_exponential_coefficient_rank.md). |
| Abstract group-convolution rank | Proved | The specified operator on `Q[S_m]` has rank `binom(2m−2,m−1)`; see [proof](../proofs/04_representation_theoretic_rank.md). |
| Identification with a concrete matrix `M^(m)` | Unverified | Requires explicit indexing and entrywise equality with the operator; the abstract rank does not alone establish the concrete rank. See [proof](../proofs/04_representation_theoretic_rank.md). |
| `Ψ_k(F)≤binom(n−1,k)2^k` | Proved | Labeled Boolean residuals, `0≤k≤n−1`. |
| `Ψ_k(g∧h)≤Ψ_k(g)+Ψ_k(h)+O(1)` | Refuted | Uniform constant; explicit disjoint monotone AND family. |
| Large `Ψ_k` implies large unrestricted circuit | Refuted | AND has exponential middle-level `Ψ_k`, linear circuit. |
| Unateness eliminates parity residuals | Proved with condition | At least two free variables; does not eliminate AND, OR, or majority. |
| Proposed edge-pivotal formula | Refuted as stated | Explicit four-vertex assignment; see [edge-pivotal.md](../counterexamples/edge-pivotal.md). |
| Lowest homogeneous components of `H` and exact path slice `f` agree | Proved | Both are `HP_v` in degree `v−1` in the unique multilinear representations; see [proof](../proofs/02_multilinear_degree_identity.md) and [research log](research_log.md). The component is not globally equal to `f`. |
| Minimal true points of `H` and `f` agree | Proved | Both consist of the Hamiltonian path edge sets; see [research log](research_log.md). |
| Named and compact residual counts | Finite tests, not asymptotic results | For `v=4`, the two conventions yield different `k=3` results; see [experiments](../experiments/README.md) and [research log](research_log.md). |
| Superpolynomial general Boolean-circuit lower bounds for `P_e` or HAMPATH | Open | Neither the critical-edge transfer nor coefficient rank proves such a bound. See [conditional transfer](../proofs/08_conditional_lower_bound_transfer.md). |
| Sharing-aware general circuit lower bound | Not established | Requires a valid per-gate inequality and treatment of shared nodes. |

`Ψ_k` and a compressed, coordinate-deleting truth-table count are
different definitions. Numerical evidence about the latter does not
automatically establish a claim about the former. In particular the
reported compact `1291` versus `503` values are fixed-edge counts, not
named-variable `Ψ_3` values; see the comparison in
[research_log.md](research_log.md).
