# Hamiltonian paths in Lean 4

This is a standalone Lean 4 project with no third-party dependencies. It uses
Lean **4.19.0**, pinned in `lean-toolchain`.

From the repository root, install [elan](https://github.com/leanprover/elan)
if necessary, then run:

```sh
cd formalization
lake build
```

Elan reads `lean-toolchain` and installs the pinned Lean release if it is not
already available. To check a clean build, run `lake clean && lake build` from
the same directory. The source contains no `sorry` or declared axioms. Lean
can also report the axioms used by an individual proof, for example:

```sh
printf '%s\n' 'import Formalization' \
  '#print axioms Hamiltonian.twoVertices_critical' \
  '#print axioms Hamiltonian.hampath_deleteEdge_implies' \
  | lake env lean --stdin
```

Every named theorem in the project is axiom-free, including Lean's standard
axioms such as propositional extensionality.

`Formalization/Hamiltonian.lean` defines directed graphs with finite vertex
lists, simple nonempty paths, Hamiltonian paths, the `HAMPATH` predicate,
directed edge deletion and critical edges. It proves that deleting an edge
cannot create a Hamiltonian path and gives a two-vertex graph with a critical
edge. Paths visit each listed vertex exactly once; repeated entries in the
graph's vertex list do not change membership. The empty graph has no
Hamiltonian path under the chosen nonempty-path convention. Edges are
directed, and deleting `(u, v)` does not delete `(v, u)` unless they coincide.
`Formalization/Boolean.lean` proves Boolean identities by exhaustive cases and
contains concrete examples. These are mathematical definitions and proofs,
not an implementation of a decision procedure or a claim about P versus NP.
