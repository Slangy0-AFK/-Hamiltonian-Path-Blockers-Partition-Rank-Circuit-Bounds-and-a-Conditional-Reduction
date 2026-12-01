# Conditional critical-edge lower-bound transfer

**Conditional theorem; the premise is open.** Assume that for some
\(c,\epsilon>0\), and for all sufficiently large \(v\), a designated
edge \(e_v\) satisfies \(C_{\rm Bool}(P_{e_v})\ge2^{cv^\epsilon}\).
Then \(C_{\rm Bool}(H_v)\ge2^{\Omega(v^\epsilon)}
=2^{\Omega(N^{\epsilon/2})}\), where \(N=v(v-1)\), and \(P\ne NP\).

For any \(e\), form one copy of a circuit for \(H_v(x)\) and one copy
with \(x_e\) hardwired to 0, negate the latter output, and AND the two.
This computes \(P_e\) using at most \(2C_{\rm Bool}(H_v)+O(1)\) gates.
Consequently \(C_{\rm Bool}(H_v)\ge(C_{\rm Bool}(P_e)-O(1))/2\).
Substituting the hypothesis proves the exponential bound; \(N=\Theta(v^2)\)
gives the equivalent input-variable expression. The construction imposes
no depth or fan-out restrictions.

Finally, if \(P=NP\), directed HAMPATH has a deterministic polynomial-time
algorithm. Standard time-to-circuit simulation yields polynomial-size
nonuniform Boolean circuits for the adjacency-matrix inputs of each \(v\),
contradicting the conditional superpolynomial lower bound. Thus the
implication is valid, but neither its premise nor \(P\ne NP\) is proved.
