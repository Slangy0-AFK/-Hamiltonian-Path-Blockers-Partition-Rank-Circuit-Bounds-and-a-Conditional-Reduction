# Unate residuals: corrected statements

Fix \(n\) variables and a distinguished variable \(i\). A function is
unate if each variable has a choice of direction in which it is monotone;
inessential variables admit either direction. Let
\[
 \Psi^{\rm unate}_{k,i}(f)=
 \left|\{f|_{S=a}: |S|=k,\ i\notin S,
 f|_{S=a}\text{ unate and }i\text{ essential}\}\right|.
\]
Residuals are compared as functions on all original variables, ignoring
fixed coordinates. We require \(0\le k\le n-1\).

## The originally requested path formula is false

For \(v=4\), take path \(0\to1\to2\to3\), \(e=(1,2)\), and fix
\(x_{01}=x_{23}=1\). Choose \(x_{12}=1\), \(x_{30}=0\), and
\(x_{02}=x_{21}=x_{13}=1\), with remaining variables arbitrary.
The path \(0\to2\to1\to3\) avoids \(e\), so \(P_e=0\), while
\(x_{12}\wedge\neg x_{30}=1\). Thus merely fixing the other
\(v-2\) path edges does not imply the proposed formula, its unateness,
or the proposed residual count. No such count is established here.

## A valid stronger restriction

Let \(v\ge2\), and let \(s\to\cdots\to t\) be a Hamiltonian path
containing \(e\). Fix its other edges to 1, and fix every edge outside
the path and its closing edge \((t,s)\) to 0. Leave \(x_e\) and
\(y=x_{ts}\) free. Then
\[
 P_e=x_e\wedge\neg y.
\]
If \(x_e=0\), the original graph equals the graph after deleting \(e\).
If \(x_e=1,y=0\), the graph is precisely the path, and deleting \(e\)
leaves too few edges for any Hamiltonian path. If \(x_e=y=1\), the
graph is a directed cycle; deleting \(e\) leaves a Hamiltonian path
consisting of the other cycle edges. The formula follows. It is unate
and \(e\) is essential. This stronger restriction fixes more than
\(v-2\) variables and therefore does **not** prove a lower bound for
the requested \(\Psi^{\rm unate}_{v-2,e}\).

The possible closing edges in this stronger construction number 1 for
\(v=2\), and \((v-1)(v-2)\) for \(v\ge3\). To see the latter, for
\(e=(u,w)\), the endpoints obey \(s\ne w\), \(t\ne u\), \(s\ne t\),
and \((s,t)\ne(u,w)\); the last pair is impossible when there are extra
vertices. Conversely each remaining ordered pair is realizable by
placing the consecutive block \(u,w\) in a path with those endpoints.
The count is \((v-1)^2-(v-2)-1\). Distinct closing edges give distinct
two-variable functions. This count is **not** a count for the original
restriction.

## Controls

For parity, every restriction leaves parity or its complement on the
\(n-k\) remaining variables. If \(n-k\ge2\), flipping another free
variable reverses the effect of flipping \(i\); hence neither direction
of monotonicity works and \(\Psi^{\rm unate}_{k,i}=0\). If \(n-k=1\),
both \(x_i\) and \(\neg x_i\) occur when \(k\ge1\), so the conclusion
does not extend to this edge case.

For AND, set the \(k\) fixed variables to 1. Each choice of \(S\) gives
the conjunction on the complement, which is unate and essential in
\(i\); different \(S\) give different functions. Therefore
\[
 \Psi^{\rm unate}_{k,i}(\mathrm{AND}_n)\ge\binom{n-1}{k}.
\]
The same argument for OR fixes those variables to 0. For majority
\(\operatorname{MAJ}_n=\mathbf1[\sum x_j\ge t]\) with
\(t=\lceil n/2\rceil\), choose \(a\) ones among the fixed variables
such that \(1\le t-a\le n-k\); such an \(a\) exists for all
\(0\le k\le n-1\). The residual is a nonconstant threshold on exactly
the remaining variables, so the same lower bound holds. These simple
controls show that unateness alone is not a circuit-size charging rule.
