# Group-algebra rank; concrete matrix identification remains open

**Established for the explicitly defined convolution operator below.**
For \(m\ge1\), let \(r=(1\,2\,\cdots\,m)\), \(c=r^{-1}\), and
\(K_r=\sum_{\sigma\text{ an }m\text{-cycle}}\sigma\) in
\(\mathbb Q[S_m]\). Left multiplication by \(a_m=cK_r\) on the regular
representation has rank
\[
 \binom{2m-2}{m-1}.
\]

For \(m=1\) this is immediate. Otherwise \(H=\operatorname{Stab}(1)\)
acts freely and transitively by conjugation on the \(m\)-cycles:
the centralizer of \(r\) is \(\langle r\rangle\), whose intersection with
\(H\) is trivial, and both \(H\) and the set of \(m\)-cycles have size
\((m-1)!\). Hence \(K_r=\sum_{p\in H}prp^{-1}\). It is central, and
left multiplication by \(c\) is invertible, so \(cK_r\) and \(K_r\)
have the same rank.

Extend scalars to \(\mathbb C\); this preserves rank. By semisimplicity,
\(\mathbb C[S_m]\cong\bigoplus_{\lambda\vdash m}\operatorname{End}(V_\lambda)\).
The central class sum acts on each \(V_\lambda\) as the scalar
\(|C_r|\chi_\lambda(r)/\dim V_\lambda\), by Schur's lemma and traces.
It therefore contributes \((\dim V_\lambda)^2\) to the regular
representation rank if this scalar is nonzero, and zero otherwise.
The Murnaghan–Nakayama rule gives \(\chi_\lambda(r)=0\) unless
\(\lambda=(m-k,1^k)\), in which case it is \((-1)^k\). The hook-length
formula gives \(\dim V_{(m-k,1^k)}=\binom{m-1}{k}\). Therefore the rank is
\[
 \sum_{k=0}^{m-1}\binom{m-1}{k}^2
 =\binom{2m-2}{m-1},
\]
the last equality being Vandermonde's identity.

**Verification required for any separately defined concrete matrix
\(M^{(m)}\).** No concrete entry formula and indexing identifying it with
this convolution operator were supplied. A valid identification must give
a bijection from its rows and columns to \(S_m\), specify left/right
convolution and the corresponding entry \( [gh^{-1}]a_m\) (or its
appropriate transpose/inverse convention), and prove entrywise equality.
Until that is done, the displayed rank is not claimed for \(M^{(m)}\).
