# Notation and conventions

We use \(v\ge2\) vertices, numbered \(0,\ldots,v-1\), and the loopless
directed edges \(E=\{(i,j):i\ne j\}\); \(N=|E|=v(v-1)\). Variable
\(x_{ij}\) indicates the edge \(i\to j\). The choice of zero-based labels
is a relabeling of the equally valid \(1,\ldots,v\) convention.
For \(S\subseteq E\), let \(x_S=\prod_{e\in S}x_e\), and let
\(\mathbf1_S\) denote the input whose present edges are exactly \(S\).

\(\mathcal P_v\) is the family of edge sets of directed Hamiltonian paths,
and \([P]_d\) is the homogeneous degree-\(d\) part of polynomial \(P\).
Boolean operations are \(\wedge,\vee,\neg\); polynomial addition and
multiplication are over the specified field. \(C_{\rm Bool}(f)\) is
minimum fan-in-two Boolean gate count, with unrestricted fan-out and
depth; inputs and constants are free. The allowed gate basis is any
fixed complete basis, so constant-factor or \(O(1)\) overheads account
for implementation of NOT and AND.
