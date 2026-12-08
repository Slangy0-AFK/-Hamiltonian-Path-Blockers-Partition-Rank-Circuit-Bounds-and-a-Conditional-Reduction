# Boolean–counting comparison under the incident-to-0 partition

## Setup

Let the directed graph have vertex set \(R_v=\{0,1,\ldots,v-1\}\), with one Boolean variable \(x_{ij}\) for each directed arc \(i\ne j\). Let

\[
H_v(x)=1 \iff x\text{ contains a directed Hamiltonian path},
\qquad
HP_v(x)=\sum_{\pi\in S_v}\prod_{i=1}^{v-1}x_{\pi_i,\pi_{i+1}}.
\]

Here \(H_v\) is a Boolean function and \(HP_v\) is the path-counting polynomial. For a multilinear polynomial \(F\) and a variable partition \(E=A\sqcup B\), its coefficient matrix has entries \(M_{A,B}(F)_{U,W}=[x_{U\cup W}]F\), with rows \(U\subseteq A\) and columns \(W\subseteq B\).

In this note, \(A\) consists of all \(2(v-1)\) arcs incident to vertex 0 (incoming or outgoing), and \(B\) contains all other arcs.

## Theorem 1 — Low rank of the counting polynomial

For every field \(\mathbb F\) and every \(v\ge2\),

\[
\operatorname{rank}_{\mathbb F}(M_{A,B}(HP_v))\le v(v-1).
\]

**Proof.** Every Hamiltonian path contains vertex 0. If 0 is an endpoint, its path monomial contains exactly one arc from \(A\). If 0 is internal, the monomial contains exactly one incoming arc \((i,0)\) and one outgoing arc \((0,j)\), where \(i,j\ne0\) and \(i\ne j\). Thus the only row indices that can have a nonzero entry are:

- the \(2(v-1)\) singleton subsets corresponding to one incident arc; and
- the \((v-1)(v-2)\) pairs consisting of one incoming and one outgoing arc with distinct other endpoints.

There are \(2(v-1)+(v-1)(v-2)=v(v-1)\) such rows. Rank is at most the number of potentially nonzero rows. This argument is field-independent; cancellations in a particular characteristic can only lower the rank. \(\square\)

This is an upper bound for this **specific fixed partition**. It does not say that the maximum or minimum rank over all partitions is polynomial.

## Theorem 2 — Fermat conversion on Boolean inputs

For each \(v\), choose a prime \(p>v!\). Then, for every Boolean graph input \(x\),

\[
H_v(x)=HP_v(x)^{p-1}\quad\text{in }\mathbb F_p.
\]

**Proof.** The value \(HP_v(x)\) is the number of directed Hamiltonian paths present in the graph, an integer between 0 and \(v!\). Since \(p>v!\), this count is zero in \(\mathbb F_p\) exactly when the graph has no Hamiltonian path. Fermat's little theorem gives \(a^{p-1}=1\) for nonzero \(a\in\mathbb F_p\), while \(0^{p-1}=0\). Therefore the power is precisely the Boolean existence indicator. \(\square\)

The prime is allowed to depend on \(v\). By Bertrand's postulate, for \(v!>1\) one may choose \(v!<p<2v!\), so \(\log p=O(v\log v)\).

## Corollary — Arithmetic-circuit transfer on the Boolean domain

If an arithmetic circuit over \(\mathbb F_p\) of size \(s\) computes \(HP_v\), then an arithmetic circuit of size

\[
s+O(\log p)
\]

computes a polynomial whose values on \(\{0,1\}^{v(v-1)}\) equal \(H_v\). Repeated squaring constructs the \((p-1)\)-st power with \(O(\log p)\) additional multiplication gates, reusing intermediate powers.

With a prime chosen between \(v!\) and \(2v!\), the overhead is \(O(v\log v)\).

**Important scope:** the resulting circuit polynomial is generally not multilinear. It agrees with \(H_v\) on Boolean inputs, but it is not thereby the unique multilinear polynomial \(\mathrm{ML}(H_v)\). The rank of the coefficient matrix of \(\mathrm{ML}(H_v)\) therefore does not follow from the rank of \(HP_v\), and the low rank of \(HP_v\) does not bound the rank of \(\mathrm{ML}(H_v)\).

## Critical-edge version

For a fixed edge \(e\), define \(HP_v^{(-e)}=HP_v|_{x_e=0}\). On Boolean inputs,

\[
P_e(x)=HP_v(x)^{p-1}\left(1-(HP_v^{(-e)}(x))^{p-1}\right).
\]

The first factor says a Hamiltonian path exists; the second factor is 1 exactly when no Hamiltonian path remains after deleting \(e\). A circuit for \(HP_v\) can be reused with \(x_e\) fixed to zero to construct the second evaluation, at the cost of a second circuit copy. Thus a circuit of size \(s\) for \(HP_v\) yields a Boolean-domain arithmetic circuit for \(P_e\) of size \(O(s+\log p)\).

Again, this is a Boolean-domain identity, not an identity between the displayed possibly non-multilinear circuit polynomial and \(\mathrm{ML}(P_e)\).

## What the rank comparison does and does not establish

- The counting polynomial \(HP_v\) has coefficient-matrix rank at most \(v(v-1)\) under the incident-to-0 partition, over every field.
- The existing exponential rank **ceiling** in this repository is for the multilinear polynomial of the critical-edge Boolean function \(P_e\), not for \(H_v\). The ceiling is \(2^{2v-3}-2\) for \(v\ge4\), attained in the recorded computations at \(v=5,6\) over \(\mathbb F_{1000003}\). Equality for all large \(v\) is not established.
- The rank of \(\mathrm{ML}(H_v)\) is not established by either statement above.
- A low-rank coefficient matrix is not, by itself, an arithmetic-circuit upper bound. A high-rank coefficient matrix is not, by itself, an unrestricted arithmetic- or Boolean-circuit lower bound.
- The Fermat conversion has only logarithmic overhead in \(p\) at the circuit level. Therefore the earlier claim that this conversion costs \(O(ps)\), or that its circuit transfer is necessarily superpolynomial because \(p>v!\), is incorrect.
- The remaining issue is the relationship between small arithmetic circuits that agree on the Boolean cube and the coefficient rank of the unique multilinear representative. No general rank-to-unrestricted-circuit lower-bound theorem is proved here.

This comparison is a representation distinction, not a contradiction and not a proof of a circuit lower bound.
