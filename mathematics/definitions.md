# Definitions

For a Boolean function \(f\) and \(X\subseteq E\), \(D_f(X)\) counts the
distinct functions on the **retained** variables \(X\), obtained by
assigning \(E\setminus X\). This differs from a convention in which \(X\)
is the set assigned. See [the single-cut proof](../proofs/01_single_partition_residual_bound.md).

For restriction diversity fix \(i\), choose \(|S|=k\) with \(i\notin S\),
and assign \(S\). The residual is regarded as a Boolean function on the
original labeled variable set, independent of \(S\). Then
\[
 \Psi_{k,i}(f)=|\{f|_{S=a}:i\text{ is essential in }f|_{S=a}\}|,
 \qquad \Psi_k(f)=\max_i\Psi_{k,i}(f).
\]
Variable \(i\) is essential if some pair of inputs differing only at \(i\)
has different output. Thus \(\Psi_k(f)\le\binom{n-1}{k}2^k\) for
\(0\le k\le n-1\), and in particular the looser
\(\binom nk2^k\) bound holds.

A function is **unate** if, for every variable, it is either
nondecreasing or nonincreasing when that variable changes from 0 to 1.
The unate version of \(\Psi_{k,i}\) keeps only unate residuals.
Compressing residual truth tables by deleting the fixed coordinates
and forgetting the identities of the remaining variables defines a
different counting procedure, not the labeled \(\Psi_{k,i}\).
