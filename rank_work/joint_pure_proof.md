# Joint pure independence for k = 2v-5, all v >= 9 — PROVED

**Field and verification note:** The argument below uses positivity of a
real Gram matrix. Even if verified, it establishes independence over
the rationals/reals, not automatically over GF(1000003). The finite
computations it depends on are not archived in this repository and the
argument requires independent verification.

## Theorem

For all v >= 9, the pure-in rows and the pure-out rows at k = 2v-5,
taken together, are independent in the coefficient matrix C.
Equivalently the full pure Gram matrix (pure-in + pure-out, over all
interior two-swap columns) is positive definite.

Notation: n = v-1 >= 8, m = n-1 >= 7. Ground set is [m] = {2,...,n}
(after relabelling). Rows split into three types under S_m (permuting
[ m ]), which preserves the Gram matrix:

- A: pure-in triples containing 1: {1} ∪ X, X a 2-subset of [m];
- B: pure-in triples not containing 1: X a 3-subset of [m];
- C: pure-out triples: X a 3-subset of [m].

Counts: |A| = C(m,2), |B| = |C| = C(m,3); total C(n,3)+C(n-1,3),
e.g. 91 at n=8, 140 at n=9. The Gram entries depend only on the
types and on |X ∩ X'| (see §6 of k2v5_position_rule_proof.md):

```
d  = 18 (n-7)(n-3)!                     (intersection 3, in-in / out-out)
b2 =  4 (n-7)(n-4)(n-5)(n-6)(n-7)!      (intersection 2)
b1 = -16 (n-7)(n-5)(n-6)(n-7)!          (intersection 1)
w0 = 180 (n-7)^2 (n-6)(n-8)!            (in-out, intersection 0)
```

All other in-out intersections: 1 -> b1, >=2 -> 0. In-in / out-out
intersection 0 -> 0. Divide the whole Gram by the positive constant
(m-6)! = (n-7)!; the scaled values are

```
d_s  = 18 (m-6)(m-2)(m-3)(m-4)(m-5)
b2_s =  4 (m-6)(m-3)(m-4)(m-5)
b1_s = -16 (m-6)(m-4)(m-5)
w0_s = 180 (m-6)(m-5)
```

## §1. Johnson scheme and the Eberlein eigenvalues

For J(m,k), let A_i be the adjacency matrix for distance i
(|X ∩ Y| = k-i). Its eigenvalues on the j-th isotypic component
(j = 0..k, irrep (m-j,j) of S_m, dim C(m,j)-C(m,j-1)) are the
Eberlein polynomials

```
P_j(i) = sum_{t=0}^j (-1)^t C(j,t) C(k-j, i-t) C(m-k-j, i-t).
```

This is standard and was checked against direct enumeration of
A_i for (m,k) = (7,3), (8,3), (7,2): the distinct eigenvalues match
P_j(i) with the correct multiplicities. In particular, for k=3:

```
P_0 = (1, 3(m-3), 3(m-3)(m-4)/2, (m-3)(m-4)(m-5)/6)
P_1 = (1, 2m-9, (m-4)(m-9)/2, -(m-4)(m-5)/2)
P_2 = (1, m-7, 11-2m, m-5)
P_3 = (1, -3, 3, -1)
```

and for k=2: P_0 = (1, 2(m-2), (m-2)(m-3)/2), P_1 = (1, m-4, 3-m),
P_2 = (1, -2, 1). The idempotent for component j is
E_j = sum_i ((P^T)^{-1})_{j,i} A_i, and its entries satisfy

```
(E_j)_{Y,Y0} = (dim_j / C(m,l)) * P_j(d) / v_d,
  d = l - |Y ∩ Y0|,  v_d = C(l,d) C(m-l,d).
```

This was checked numerically: E_j computed from P^{-1} is a
projector of trace dim_j, and its column is constant on distance
classes with exactly the values above.

## §2. Cross operators: the lambda table

Let B_t be the (k x l) intersection operator, (B_t)_{X,Y} = 1 iff
|X ∩ Y| = t, and I the inclusion operator (X subset Y if k <= l,
else Y subset X). Both are S_m-equivariant, so on the j-th
component B_t = lambda_t(k,l,j) * I for a scalar lambda_t.
It is computed by evaluating both sides on v = E_j^{(l)} delta_{Y0}
and counting intersection profiles (a1,a2,a3,a4) over the regions
X0 ∩ Y0, X0\Y0, Y0\X0, complement, with v(Y) given by §1; the
profile sums have at most a few terms (j <= 3, |k-l| <= 1) and
evaluate to the following closed forms (all verified numerically
for m = 7..12 against the E_j computation, residual ~1e-15):

k = l = 3 (lambda_t = P_j(3-t)):
```
j=0: t0 (m-5)(m-4)(m-3)/6, t1 3(m-4)(m-3)/2, t2 3(m-3), t3 1
j=1: t0 -(m-5)(m-4)/2,     t1 (m-9)(m-4)/2,  t2 2m-9,   t3 1
j=2: t0 m-5,               t1 11-2m,          t2 m-7,    t3 1
j=3: t0 -1,                t1 3,              t2 -3,     t3 1
```
k = l = 2 (lambda_t = P_j(2-t)):
```
j=0: t0 (m-3)(m-2)/2, t1 2(m-2), t2 1
j=1: t0 3-m,          t1 m-4,    t2 1
j=2: t0 1,            t1 -2,      t2 1
```
k = 2, l = 3 and k = 3, l = 2 (the same values both ways):
```
j=0: t0 (m-4)(m-3)/6, t1 m-3,    t2 1
j=1: t0 -(m-4)/2,     t1 (m-6)/2, t2 1
j=2: t0 1,            t1 -2,      t2 1
```

For example, for k=2, l=3, t=1: with X0 subset Y0, the profile
sum gives (B_1 v)(X0)/(dim/N) = (2/3)(P_j(1)+P_j(2)) and
(I v)(X0)/(dim/N) = 1 + P_j(1)/3, hence
lambda_1 = 2(P_j(1)+P_j(2))/(3+P_j(1)); for t=0,
lambda_0 = (P_j(2)+3 P_j(3))/(3+P_j(1)); for t=2, lambda_2 = 1.
The other entries are the analogous profile sums.

## §3. Inclusion singular values

Let sigma^2(k,l,j) be the eigenvalue of I^T I on the j-th
component of the source space. For k <= l it is
sum_i C(l-i, k) P_j^{(l)}(i); for k > l use the transpose side.
For (k,l) = (2,3) (the only cross case) this evaluates to

```
sigma^2 = 3(m-2)  (j=0),  2(m-3)  (j=1),  m-4  (j=2),
```

all > 0 for m >= 7. For k = l, sigma^2 = 1.

## §4. The isotypic matrices, in a sqrt-free basis

On the j-th isotypic component the Gram operator is
I_{dim_j} ⊗ M_j, where M_j is the (3x3 for j<=2, 2x2 for j=3)
matrix in the orthonormal basis. Put S = diag(sigma,1,1)
(sigma = sqrt(sigma^2) for the A-type) and
tilde M_j = S M_j S, the Gram matrix in the basis where the
A-type vectors are the inclusion-transports of the B-type
orthonormal basis. tilde M_j is congruent to M_j via a
positive diagonal matrix, so tilde M_j is PD iff M_j is PD.
Its entries are (scaled by (m-6)!), in factored form:

j = 0:
```
[54(m-6)(m-5)(m-4)(m-3)(m-2)^2,  -36(m-6)(m-5)(m-4)(m-3)(m-2),  42(m-6)(m-5)(m-4)(m-3)(m-2)]
[  -36(...)(m-2),                  6(m-6)(m-5)(m-4)(m-3)(m+4),  6(m-9)(m-6)(m-5)(m-4)(m-3)]
[   42(...)(m-2),                  6(m-9)(...),                6(m-6)(m-5)(m-4)(m-3)(m+4)]
```
j = 1:
```
[4(m-6)(m-5)(m-4)(m-3)^2(11m-18),  -8(m-9)(m-6)(m-5)(m-4)(m-3),  -4(m-6)(m-5)(m-4)(m-3)(4m+21)]
[-8(...),                           2(m-6)(m-5)(m-4)(9m^2-23m-36), -2(m-6)(m-5)(m-4)(4m^2-7m-81)]
[-4(...),                          -2(...),                         2(m-6)(m-5)(m-4)(9m^2-23m-36)]
```
j = 2:
```
[2(m-6)(m-5)(m-4)^2(9m^2-49m+58),  4(m-6)(m-5)(m-4)^2(m+5),  4(m-6)(m-5)(m-4)(8m+13)]
[4(...)(m+5),                      2(m-6)(m-5)(m-4)(11m^2-49m+8), 4(m-6)(m-5)(8m^2-31m-49)]
[4(...),                           4(...),                        2(m-6)(m-5)(m-4)(11m^2-49m+8)]
```
j = 3 (types B,C only):
```
[6(m-6)(m-5)(m-4)(3m^2-17m+16),  -12(m-6)(m-5)(4m-1)]
[-12(m-6)(m-5)(4m-1),             6(m-6)(m-5)(m-4)(3m^2-17m+16)]
```

These were obtained by the §2-§3 computation (mu = sum_t v_t
lambda_t, times sigma^2 for the A-row/column as in §4) and
checked numerically: the resulting M_j spectra, with
multiplicities dim_j, reproduce the full Gram spectrum at
n = 8, 9, 10 (min eigenvalues 293.1, 3190.3, 30583.9).

## §5. Sylvester check — all leading principal minors > 0 for m >= 7

j = 0:
```
D1 = 54(m-6)(m-5)(m-4)(m-3)(m-2)^2
D2 = 324 m (m-6)^2 (m-5)^2 (m-4)^2 (m-3)^2 (m-2)^2
D3 = 2808 (m-6)^3 (m-5)^3 (m-4)^3 (m-3)^3 (m-2)^2 (5m-13)
```
All factors > 0 for m >= 7 (5m-13 >= 22).

j = 1:
```
D1 = 4(m-6)(m-5)(m-4)(m-3)^2 (11m-18)                         > 0
D2 = 72 m (m-6)^2 (m-5)^2 (m-4)^2 (m-3)^2 (11m^2-47m+18)      > 0
     (11m^2-47m+18 = 228 at m=7, derivative 22m-47 > 0 for m>=3)
D3 = 16 (m-6)^3 (m-5)^3 (m-4)^3 (m-3)^2 * Q1(m)
Q1(m) = 715m^5-5596m^4+11620m^3-3012m^2-45513m+27378
      = 715 t^5+19429 t^4+205282 t^3+1048234 t^2+2526322 t+2127868, t=m-7,
      all coefficients positive, hence > 0 for m >= 7.
```

j = 2:
```
D1 = 2(m-6)(m-5)(m-4)^2 (9m^2-49m+58)                        > 0
     (9m^2-49m+58 = 156 at m=7, derivative 18m-49 > 0)
D2 = 12 (m-6)^2 (m-5)^2 (m-4)^3 (3m^2-17m+16)(11m^2-47m+18)  > 0
     (44 and 228 at m=7, both increasing)
D3 = 24 (m-6)^3 (m-5)^3 (m-4)^2 * Q2(m)
Q2(m) = 363m^8-8129m^7+74495m^6-359987m^5+988166m^4-1555904m^3
        +1325600m^2-413412m-73656
      = 363 t^8+12199 t^7+174210 t^6+1376566 t^5+6563211 t^4
        +19286995 t^3+34032708 t^2+32759532 t+12900816, t=m-7,
      all coefficients positive, hence > 0 for m >= 7.
```

j = 3:
```
D1 = 6(m-6)(m-5)(m-4)(3m^2-17m+16)                          > 0
     (3m^2-17m+16 = 44 at m=7, increasing)
D2 = 36 (m-6)^2 (m-5)^2 (m-1)(3m^2-26m+66)(3m^3-29m^2+76m-62) > 0
     (3m^2-26m+66 = 31 at m=7, derivative 6m-26 > 0;
      3m^3-29m^2+76m-62 = 78 at m=7, derivative 9m^2-58m+76 = 111
      at m=7 and increasing, since its derivative 18m-58 > 0.)
```

Hence every tilde M_j is positive definite for all m >= 7,
i.e. for all n >= 8, i.e. for all v >= 9. Therefore every
M_j is positive definite, and the full pure Gram matrix,
being the direct sum over j of I_{dim_j} ⊗ M_j, is positive
definite. The pure-in and pure-out rows at k = 2v-5 are
jointly independent for all v >= 9. ∎

## Status

- PROVED (general, v>=9, interior blocks): joint pure
  independence at k=2v-5 (this file). Together with the
  already-proved pure-in / pure-out separately, this is the
  complete pure half of k=2v-5 for v>=9.
- NOT proved: endpoint blocks v=7,8 (v=8 pure rank still
  39/55 on the sample tested); non-pure rows at k=2v-5 in
  general; hence k=2v-5 for all v, Lemma M for all v>=5,
  transfer (b), (H), P!=NP: still open, unchanged.
- The crude bound ||G_cross|| < sqrt(lambda_min^in
  lambda_min^out) failed (1842 > 1068 at n=8); the proof
  above is the finer 3-type association-scheme check that
  replaces it. Triangular one-column-per-row is a dead end
  (recorded in k2v5_position_rule_proof.md §6) and was not
  used.
