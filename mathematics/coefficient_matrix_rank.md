# Coefficient matrix rank

For \(E=A\sqcup B\) and \(P=\sum_{S\subseteq E}c_Sx_S\), index rows by
\(U\subseteq A\) and columns by \(W\subseteq B\), setting
\(M_{A,B}(P)_{U,W}=c_{U\cup W}\). This coefficient matrix is not a
communication matrix of Boolean evaluations.

For \(m=\lfloor(v-2)/2\rfloor\), [proof 03](../proofs/03_exponential_coefficient_rank.md)
gives an explicit partition and a \(2^m\)-by-\(2^m\) identity submatrix
for \(HP_v\), so its rank over \(\mathbb Q\) is at least \(2^m\).
The same rank lower bound applies to the degree-\(v-1\) components of
both \(ML(H_v)\) and \(ML(f_v)\). This is an unconditional algebraic
rank result, not an unrestricted Boolean circuit lower bound: no
appropriate circuit-to-rank theorem is claimed.
