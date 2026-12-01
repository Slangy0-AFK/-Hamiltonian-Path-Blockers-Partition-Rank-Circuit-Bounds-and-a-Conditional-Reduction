# Research log

## Status and scope

This log records independently checkable controls, not a proof of
`P ≠ NP`. `Ψ_k` below counts labeled residual functions over all choices
of exactly `k` fixed variables excluding a distinguished essential
variable, maximized over the latter. The definition and ceiling appear
in [and_composition.md](../counterexamples/and_composition.md).

* **Proved:** AND itself has exponential middle-level `Ψ_k` and linear
  circuit size; parity and majority are additional small-circuit controls.
* **Refuted:** a uniform additive composition inequality for `Ψ_k`
  under AND. An explicit unbounded family is in
  [and_composition.md](../counterexamples/and_composition.md).
* **Refuted as stated:** the edge-pivotal residual formula described in
  [edge-pivotal.md](../counterexamples/edge-pivotal.md).
* **Clarification:** a sum over partitions, a count of globally distinct
  functions, and a count after deleting coordinate labels are different
  statistics. One cannot transfer a bound between them without a proof.

### Reported small-instance discrepancy

The following values were reported by a separate experiment for `k=3`
on the `v=4` Hamiltonian-path instance, with `P=P_(0,1)` and all 12
directed non-loop edge variables ordered lexicographically:
`01,02,03,10,12,13,20,21,23,30,31,32`. They are computational
observations for that instance, not asymptotic claims. The fixed-edge row
uses the distinguished edge `(0,1)`; the maximum row varies the
distinguished variable while keeping the function `P_(0,1)` fixed.

| Residual convention | Distinguished variable | `H` | `P` | `f` |
|---|---|---:|---:|---:|
| Original named coordinates | `(0,1)` | 1298 | 1298 | 912 |
| Original named coordinates | maximum | 1298 | 1298 | 912 |
| Compact coordinate renumbering | `(0,1)` | 1298 | 1291 | 503 |
| Compact coordinate renumbering | maximum | 1298 | 1291 | 525 |

Compact renumbering deletes fixed coordinates and identifies truth tables
on the remaining coordinate positions, even when their original variable
names differ. It can depend on the coordinate ordering; it is **not**
the named-variable `Ψ_k` defined above. In particular, the compact
`1291` versus `503` comparison is not an exact `Ψ_3` separation, and
the compact fixed-edge comparison is not a comparison of maxima. These
reported counts have not been independently reproduced in this document's
verification; exact reproduction also requires the experiment's full
predicate and encoding definitions.

## Hamiltonian path slice

Fix `v≥2` vertices and a finite directed-edge universe `E`. Let
`𝒫` be the set of distinct edge sets of directed Hamiltonian paths
included in the chosen graph model, with the same endpoint convention
throughout; each has `d=v−1` edges. Assume `𝒫` is nonempty. Let

```
H(x) = OR_{P∈𝒫} ∏_{e∈P} x_e,
f(x) = H(x) · [∑_{e∈E} x_e = d].
```

In their unique multilinear real polynomial representations, the lowest
nonzero homogeneous component of **both** `H` and `f` is

```
Q_d(x) = Σ_{P∈𝒫} ∏_{e∈P} x_e.
```

For `H`, inclusion-exclusion has singleton path terms of degree `d`;
the union of any two distinct `d`-edge path sets has size at least
`d+1`, so all other terms have higher degree after multilinearization.
For `f`, a true assignment has support exactly one member of `𝒫`, hence
its polynomial is
`Σ_{P∈𝒫} (∏_{e∈P} x_e)(∏_{e∈E\P}(1−x_e))`.
Its degree-`d` part is the same `Q_d`, and all lower parts vanish.

The minimal true points of both Boolean functions under coordinatewise
inclusion are exactly the path edge sets: a true `H` input contains a
path support, while every true `f` input equals one. This remains true
even though `f` itself is not monotone. On the weight-`d` slice,
`Q_d=f=H`; **globally**, `Q_d` need not equal `f` as a Boolean function
or real-valued polynomial. When `𝒫` is empty, both functions are zero
and there is no lowest nonzero homogeneous component. Equality of these
components or minimal true points does not imply equality of the full
functions or their circuit complexity.
