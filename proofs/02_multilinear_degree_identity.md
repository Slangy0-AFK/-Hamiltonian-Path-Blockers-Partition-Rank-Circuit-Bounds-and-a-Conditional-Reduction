# Multilinear degree identities

**Established**, over \(\mathbb Q\) (indeed over any field). Let \(E\) be the
directed loopless edges of \(v\ge2\) vertices. Every Boolean function \(f\)
has a unique multilinear representative
\[
 ML(f)=\sum_{S\subseteq E}a_Sx_S,\qquad
 a_S=\sum_{T\subseteq S}(-1)^{|S|-|T|}f(\mathbf1_T).
\]
Evaluation at \(\mathbf1_T\) gives \(f(\mathbf1_T)=\sum_{S\subseteq T}a_S\);
Möbius inversion gives the formula. Conversely substituting these
coefficients recovers every value, establishing existence and uniqueness.

Write \(\mathcal P_v\) for the edge sets of directed Hamiltonian paths and
\(HP_v=\sum_{P\in\mathcal P_v}x_P\). Each \(P\) has \(v-1\) edges.
Its edge set uniquely determines its directed path: the unique indegree-zero
vertex is its start and following the unique outgoing edge reconstructs the
order. Thus distinct paths have distinct edge sets. A set of fewer than
\(v-1\) edges contains none, while a set of exactly \(v-1\) edges is accepted
by \(H_v\) precisely if it is one path edge set. Möbius inversion therefore
gives zero coefficients below degree \(v-1\), and coefficient 1 exactly
on path sets at degree \(v-1\). Hence
\[
 [ML(H_v)]_{v-1}=HP_v.
\]
Equivalently, inclusion–exclusion for the OR of the path monomials has
only singleton terms in that degree: the union of two distinct path sets
has at least \(v\) edges, as does any larger union.

The exact-path slice \(f_v=H_v\wedge\mathbf1[|x|=v-1]\) has the indicator
polynomial
\[
 ML(f_v)=\sum_{P\in\mathcal P_v}x_P
                  \prod_{e\in E\setminus P}(1-x_e).
\]
Indeed, on a Boolean input each term is 1 exactly at its path edge set,
and the terms are disjoint. It is multilinear, so uniqueness applies. Its
degree-\((v-1)\) part is also \(HP_v\). Thus a measure depending solely on
this homogeneous component cannot distinguish \(H_v\) from \(f_v\).
The integer-valued path polynomial \(HP_v\) is not the Boolean HAMPATH
function: on a graph with multiple paths its value is their number.
