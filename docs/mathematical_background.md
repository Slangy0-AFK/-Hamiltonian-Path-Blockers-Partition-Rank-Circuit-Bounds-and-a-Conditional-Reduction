# Mathematical background

For a Boolean function, a residual is obtained by assigning some inputs and
leaving the rest free. The unique multilinear polynomial representing the
function on the Boolean cube is obtained by Möbius inversion. A coefficient
matrix reshapes this polynomial's coefficients according to a partition of
variables. Matrix rank is computed over a specified field.

These notions measure different objects: a polynomial coefficient matrix is
not a circuit, and unrestricted Boolean circuits can share gates across many
restrictions. See [multilinear polynomials](../mathematics/multilinear_polynomials.md),
[residual functions](../mathematics/residual_functions.md), and
[gate sharing](../mathematics/gate_sharing.md).
