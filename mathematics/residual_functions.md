# Residual functions

Fix \(X\subseteq E\), retain \(X\), and assign the complement. Then
\[
 D_f(X)\le \min\{2^{C_{\rm Bool}(f)+1},
                         2^{N-|X|},\,2^{2^{|X|}}\}.
\]
The full gate-record proof is [here](../proofs/01_single_partition_residual_bound.md).
In particular \(2^{|X|}\) is not generally an upper bound; for empty
\(X\), a nonconstant function can have both constant residuals.

The labeled restriction measure \(\Psi_{k,i}\) is defined in
[definitions](definitions.md). Exact compressed truth-table enumeration
must be clearly distinguished from labeled residual diversity: deleting
coordinate identities can merge distinct residual functions. Counts from
either convention are finite experimental evidence, not asymptotic
lower bounds. The requested unate path simplification is false; a
counterexample, corrected restriction, and parity/AND/OR/majority controls
appear in [proof 05](../proofs/05_unate_residual_results.md).

For \(v=4\), \(e=(0,1)\), and \(k=3\), exact enumeration with labeled
residuals gives the fixed-\(e\) triple \((1298,1298,912)\) for
\((H_4,P_e,f_4)\). The compact-table convention gives
\((1298,1291,503)\). Thus the latter numbers must not be called the
values of the labeled \(\Psi_{3,e}\); the discrepancy comes from
forgetting which variables remain, not from a hash collision. The
corresponding maximum over distinguished variables gives the compact
triple \((1298,1291,525)\), where the defining edge of \(P_e\) remains
fixed while the distinguished variable varies. See the exact enumeration
in the experiments directory for reproducibility.

The labeled measure also fails an additive AND composition rule. For
\(m\ge2\), let \(g\) be the AND of the first \(m\) variables and \(h\)
the AND of the last \(m\), on \(n=2m\) variables, with \(k=2\). For a
distinguished variable in \(g\)'s support, essential residuals arise
only when every fixed support variable is set to 1, and are indexed by
zero, one, or two removed support variables. Thus
\[
 \Psi_2(g)=\Psi_2(h)
 =1+(m-1)+\binom{m-1}{2},\qquad
 \Psi_2(g\wedge h)=\binom{2m-1}{2}.
\]
The difference is \(m^2-2m-1\), which is unbounded, disproving
\(\Psi_2(g\wedge h)\le\Psi_2(g)+\Psi_2(h)+O(1)\) with a universal
additive constant.
