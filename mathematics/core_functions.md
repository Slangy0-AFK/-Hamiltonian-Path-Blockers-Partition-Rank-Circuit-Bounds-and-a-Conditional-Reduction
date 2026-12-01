# Core functions

For a permutation \(\pi\) of the vertices, write
\(m_\pi=\prod_{j=1}^{v-1}x_{\pi_j,\pi_{j+1}}\). Define
\[
 H_v=\bigvee_{\pi\in S_v}\bigwedge_{j=1}^{v-1}x_{\pi_j,\pi_{j+1}},
 \qquad HP_v=\sum_{\pi\in S_v}m_\pi,
\]
and \(f_v=H_v\wedge\mathbf1[|x|=v-1]\). The first and third objects
are Boolean functions; \(HP_v\) is a polynomial counting paths on
Boolean inputs. Distinct permutations describe distinct directed path
edge sets for \(v\ge2\).

\(f_v\) accepts precisely the graphs whose entire edge set is one
Hamiltonian path. By counting present edges and comparing with \(v-1\),
\(C_{\rm Bool}(f_v)\le C_{\rm Bool}(H_v)+O(N\log N)\).
The degree identities and minimal-true-point caveats are proved in
[02](../proofs/02_multilinear_degree_identity.md) and
[06](../proofs/06_slice_measure_obstruction.md).
