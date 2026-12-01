# An explicit exponential identity submatrix

**Established.** For \(v\ge2\) there is a partition \(E=A\sqcup B\)
such that the coefficient matrix of \(HP_v\) over \(\mathbb Q\) has
rank at least \(2^{\lfloor(v-2)/2\rfloor}\). The same holds over any field.
For a multilinear polynomial \(P=\sum_S c_Sx_S\), its coefficient matrix
has entries \(M_{A,B}(P)_{U,W}=c_{U\cup W}\), where
\(U\subseteq A\) and \(W\subseteq B\).

## Construction

Use vertices \(0,\ldots,v-1\). Put \(m=\lfloor(v-2)/2\rfloor\),
\(a_i=2i-1\), \(b_i=2i\) for \(1\le i\le m\), and
\(t=2m+1\). Let \(R=(2m+2,\ldots,v-1)\), possibly empty.
Put
\[
 A=\{(a_i,b_i),(b_i,a_i):1\le i\le m\},\qquad B=E\setminus A.
\]
For each bit vector \(I=(I_1,\ldots,I_m)\), define \((p_i,q_i)\)
to be \((a_i,b_i)\) if \(I_i=0\), and \((b_i,a_i)\) if \(I_i=1\).
Let \(U_I=\{(p_i,q_i):1\le i\le m\}\).
Let \(W_I\) consist of all consecutive edges of the vertex list
\[
 L_I=(0,p_1,q_1,p_2,q_2,\ldots,p_m,q_m,t,R)
\]
except the \(m\) internal pair edges already in \(U_I\). In particular,
if \(m=0\), \(L_I=(0,t,R)\) and \(U_I=\varnothing\). Every connector is in
\(B\), because its endpoints lie in different pairs or outside the pairs.
This defines exactly \(2^m\) rows and \(2^m\) columns. The row sets are
distinct; the column sets are also distinct because their unique incoming
connector to pair \(i\) identifies \(p_i\).

## Verification

For \(I=J\), \(U_I\cup W_J\) is the edge set of \(L_I\), hence its
coefficient in \(HP_v\) is 1: a directed path edge set uniquely determines
its ordering.

For \(I\ne J\), choose a pair where the bits differ. In \(W_J\), the
connector enters \(p_i^J\) and another connector leaves \(q_i^J\).
The internal edge supplied by \(U_I\) is \(q_i^J\to p_i^J\). Thus
\(p_i^J\) has indegree at least 2 and \(q_i^J\) has outdegree at least 2
in the union. Neither is possible in a directed Hamiltonian path. Hence
the coefficient is 0. The selected square submatrix is \(I_{2^m}\),
whose determinant is 1, proving the rank bound.

Here \(|U_I|=m\) and \(|W_I|=v-1-m\), matching \(q=v-1-m\).
This is an algebraic statement about coefficients of \(HP_v\), not a
Boolean circuit-size lower bound. No circuit-rank transfer is asserted.
