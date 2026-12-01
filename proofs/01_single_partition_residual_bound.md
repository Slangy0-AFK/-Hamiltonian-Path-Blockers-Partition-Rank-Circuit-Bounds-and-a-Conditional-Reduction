# Single-partition residual bound

**Established.** Let a Boolean circuit have one output and \(s\) gates, each
with at most two inputs, arbitrary Boolean gate functions, and unrestricted
fan-out. Inputs and constants are free. Let \(X\) be a set of input variables,
and put \(Y=E\setminus X\). Define \(D_f(X)\) as the number of distinct
functions of \(X\) obtained by assigning all variables in \(Y\).
Then
\[
D_f(X)\le \min\{2^{s+1},\,2^{|Y|},\,2^{2^{|X|}}\}.
\]
In particular \(\log_2D_f(X)\le s+1\).

## Proof

Classify every wire syntactically: it is **active** if some \(X\)-input is
among its ancestors, and **inactive** otherwise. This classification does
not assume that all syntactic dependencies are essential. Inactive wires
evaluate to constants once \(Y\) is assigned. At an active gate, at least
one of its at most two input wires is active, so at most one is inactive.
For each active gate having an inactive input, record its value. Record
also the output value if the output wire is inactive. There are at most
\(s+1\) recorded bits, including repeated values if a wire fans out.

If two assignments of \(Y\) have the same record, induction in topological
order shows that every active wire computes the same function of \(X\):
an active gate receives identical active-input functions and identical
recorded inactive-input values. If the output is inactive, its recorded
value is the same. Hence the two assignments give the same residual. This
proves the \(2^{s+1}\) bound, even when the output is an input or a constant.
There are only \(2^{|Y|}\) assignments to \(Y\), and only
\(2^{2^{|X|}}\) Boolean functions on \(X\), proving the other bounds.

The often-asserted bound \(D_f(X)\le2^{|X|}\) is **false** with this
convention: for \(X=\varnothing\) and \(f=y\), the two residuals are the
constants 0 and 1. In general the immediate assignment bound is
\(2^{|E|-|X|}\). Consequently a single cut gives at most
\(s\ge \log_2D_f(X)-1\le |Y|-1\), no more than linear in the input length;
it cannot alone give a superpolynomial HAMPATH circuit lower bound.
