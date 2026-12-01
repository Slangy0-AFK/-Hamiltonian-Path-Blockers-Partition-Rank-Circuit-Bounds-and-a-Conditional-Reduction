# Naive accumulation across cuts fails

**Established.** Let \(f_n=\bigwedge_{j=1}^n x_j\), \(n\ge1\), and let
\(D_f(X)\) count residual functions on retained variables \(X\) after
assigning their complement. If \(X=[n]\), no variable is assigned and
\(D_f(X)=1\). If \(X\ne[n]\), assigning all outside variables to 1 gives
\(\bigwedge_{j\in X}x_j\), and an assignment with an outside zero gives
the constant 0; these two functions are distinct, including when
\(X=\varnothing\), where the empty conjunction is 1. Hence \(D_f(X)=2\).

Consequently, for \(0\le k<n\),
\[
 \sum_{|X|=k}\log_2D_f(X)=\binom nk,
\]
whereas for \(k=n\) the sum is zero. A fan-in-two AND tree has \(n-1\)
gates. Taking \(k=\lfloor n/2\rfloor\) gives an exponential sum for
a linear-size circuit. Thus summing single-cut quantities does not give
a universal linear circuit-size bound; shared gates are counted across
many cuts.
