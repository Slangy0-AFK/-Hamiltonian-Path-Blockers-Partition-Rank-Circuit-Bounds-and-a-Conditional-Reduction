# Critical-edge function

For a fixed directed edge \(e\),
\[
 P_e^{\mathrm{crit}}(x)=H_v(x)\wedge\neg H_v(x)|_{x_e=0}.
\]
It is 1 exactly when the graph has a Hamiltonian path but the graph
after deleting \(e\) does not. Monotonicity of \(H_v\) implies
\[
 P_e=x_e\wedge H_v|_{x_e=1}\wedge\neg H_v|_{x_e=0}.
\]
Indeed, for \(x_e=0\) the two terms in the original definition coincide;
for \(x_e=1\) the displayed expression is the original definition.

Two copies of any circuit for \(H_v\), with \(e\) hardwired to 0 in one,
and \(O(1)\) additional gates yield
\(C_{\rm Bool}(P_e)\le2C_{\rm Bool}(H_v)+O(1)\). This holds for
arbitrary depth and fan-out. A hypothesized lower bound transfers as
shown in [08](../proofs/08_conditional_lower_bound_transfer.md).
\(P_e\) is not the exact-path slice \(f_v\).
