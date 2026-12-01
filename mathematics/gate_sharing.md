# Gate sharing: the missing accounting step

The single-cut theorem charges a fixed set of recorded bits to gates.
The same gate can be reused by many restrictions, and different gates
can jointly generate a residual. Summing these per-cut records need not
give a valid global charge.

A precise candidate that fails is the claim that, for a universal
constant \(K\), every fan-in-two circuit \(C\) and every \(k\) satisfy
\[
 \sum_{|X|=k}\log_2D_{f_C}(X)\le K|C|.
\]
It fails for the linear-size AND circuit at \(k=\lfloor n/2\rfloor\):
the left side is \(\binom n{\lfloor n/2\rfloor}\); see
[proof 07](../proofs/07_cumulative_measure_counterexample.md).
Thus unrestricted gate reuse invalidates this proposed charging rule.

A successful replacement must state its invariant, gate composition
inequalities, treatment of arbitrary fan-out and depth, and a valid
global charging argument. It must survive AND, OR, parity, majority,
equality and threshold controls, and explain what distinguishes the
critical-edge function. No such superpolynomial lower-bound theorem is
currently established here.
