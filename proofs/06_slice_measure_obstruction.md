# Minimal-true-point and degree-slice obstructions

**Established.** Order Boolean inputs coordinatewise. A minimal true point
of \(f\) is a true input with no strictly smaller true input. The minimal
true points of \(H_v\) are exactly the path edge sets: every true graph
contains a path edge set, and removing any edge of a path leaves fewer
than \(v-1\) edges. The true inputs of \(f_v\) are exactly these same edge
sets, all of equal size, so they are all minimal. Thus any invariant
determined solely by the collection of minimal true points agrees on
\(H_v\) and \(f_v\).

As proved in [02](02_multilinear_degree_identity.md), their degree
\(v-1\) multilinear components also coincide. Further, a Boolean
circuit for \(f_v\) can be built from one for \(H_v\), followed by an
exact edge-count test and an AND. A binary counter using \(O(N\log N)\)
gates and a comparison with \(v-1\) suffices, where \(N=v(v-1)\).
These facts do not assert that \(f_v\) has a small circuit independently
of \(H_v\), nor do they alone refute every possible circuit measure.
