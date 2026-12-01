# Multilinear polynomials

Every Boolean function has a unique polynomial multilinear in its input
variables that agrees with it on the Boolean cube. Its coefficients are
obtained by Boolean-lattice Möbius inversion. For directed HAMPATH,
\[
 [ML(H_v)]_d=0\quad(d<v-1),\qquad
 [ML(H_v)]_{v-1}=[ML(f_v)]_{v-1}=HP_v.
\]
The two functions generally differ on graphs with extra edges; equality
of one homogeneous component does not imply equality of the functions.
The complete derivation, including the exact-point expansion for \(f_v\),
is in [proof 02](../proofs/02_multilinear_degree_identity.md).
