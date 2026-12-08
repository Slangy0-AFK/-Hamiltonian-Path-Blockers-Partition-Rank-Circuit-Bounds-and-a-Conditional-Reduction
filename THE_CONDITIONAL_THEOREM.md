# The Conditional Theorem: (H) Implies P ≠ NP, and General Representation Barriers

**Status**: This is the **central research document** for this project.

- **Proved:** the conditional theorem (H) ⟹ P ≠ NP. Every link after (H) is verified.
- **Open:** hypothesis (H) itself — a stretched-exponential lower bound for a family of minimal vertex-blocker predicates.
- **Not proved:** P ≠ NP. No proof is fabricated here.

---

## 1. Definitions

Let v ≥ 3, N = v(v−1) edge variables x ∈ {0,1}^E on a directed graph.

### Hamiltonian path function

H_v(x) = 1 iff x contains a directed Hamiltonian path visiting all v vertices once:

```
H_v(x) = ∨_{π∈S_v} ∧_{i=1}^{v−1} x_{π_i,π_{i+1}}
```

### Exact-path function

f_v(x) = 1 iff x is exactly a Hamiltonian path edge set:

```
f_v(x) = H_v(x) ∧ 1[|x| = v−1]
```

f_v is in P with a poly-size circuit, and C_Bool(f_v) ≤ C_Bool(H_v) + O(v² log v).

### Single-edge essential function

Let e_v = (0,1) be a distinguished directed edge.

```
P_{e_v}(x) = H_v(x) ∧ ¬H_{v,¬e_v}(x)
```

This returns 1 iff a Hamiltonian path exists and every Hamiltonian path uses edge e_v.

P_{e_v} is non-monotone. Its minimal true points are exactly the Hamiltonian paths containing e_v, of which there are (v−1)! (2 at v=3, 6 at v=4).

**Previously reported circuit-size bounds** (not independently verified here):
- C ∈ [9,17] at v=3
- C ∈ [12,78] at v=4

### Held–Karp upper bound

```
C_Bool(H_v) = O(v²2^v)
C_Bool(P_{e_v}) ≤ 2^{O(v)}·poly(v)
```

Hence any hypothesis C_Bool(P_{e_v}) ≥ 2^{cv^ε} for infinitely many v requires 0 < ε ≤ 1.

---

## 2. The P_U construction and transfer

### Definition (minimal vertex-blocker)

Let R_v be the vertex set of the input graph and U ⊆ R_v. Write
H_{R_v\U}(x) for the Hamiltonian-path predicate on the induced subgraph
after deleting U. Define:

```
P_U(x) = ¬H_{R_v\U}(x) ∧ ∧_{i∈U} H_{R_v\(U\{i})}(x).
```

Thus deletion of U destroys all Hamiltonian paths, while restoring any
one vertex makes one exist. This is single-vertex minimality; because
Hamiltonian-path existence is not monotone under adding vertices, it
does not necessarily imply that every proper subset of U fails to block.
The conjunction is empty when U = ∅. Fix any consistent convention for
the empty graph; its predicate is constant.

### Vertex-blocker circuit transfer

```
C_Bool(P_U) ≤ (|U|+1)·C_Bool(H_v) + O(|U|).
```

Each induced-subgraph predicate can be computed by a copy of an H_v
circuit with inputs restricted to constants or surviving edge variables.
For a nonempty surviving graph, replace deleted vertices by a fixed
directed chain and allow an edge from its last vertex to every surviving
vertex, with all other edges incident to the chain set to zero. A
Hamiltonian path in this padded graph exists exactly when the surviving
graph has one. If no vertices are deleted, use H_v directly; if none
survive, use the appropriate constant. One NOT and |U| AND gates combine
the results. Constants and fan-out are allowed in the circuit model.
With explicit NOT gates, the uniform overhead is O(|U|+1); the displayed
O(|U|) form applies to nonempty U. For U = ∅ the bound is
C_Bool(P_∅) ≤ C_Bool(H_v)+O(1), which suffices for the same transfer.

### Separate edge-intersection construction

The edge-set construction studied in the experiments is different from the
vertex-blocker predicate above. For R ⊆ E and U ⊆ R, denote by Q_{R,U}
the predicate that U is an inclusion-minimal member of
{P ∩ R : P is a Hamiltonian path in x}. Its previously stated identity is

```
Q_{R,U} = H_{R\U} ∧ ∧_{i∈U} ¬H_{R\(U\{i})},
```

where H_S here means that a Hamiltonian path exists after deleting the
edges in S. Its degree-(v−1) component is

```
[ML(Q_{R,U})]_{v−1} = Σ over Hamiltonian paths P with P∩R = U of ∏_{e∈P} x_e.
```

These edge-set identities were tested on the previously reported small
instances; they are not identities for the vertex-blocker P_U.

### Theorem (unrestricted circuit transfer)

```
C_Bool(P_{e_v}) ≤ 2·C_Bool(H_v) + O(1)
```

Therefore:
```
C_Bool(H_v) ≥ (C_Bool(P_{e_v}) − O(1))/2
```

**Proof**: P_{e_v} = H_v(x) ∧ ¬H_v(x with e_v = 0): two copies of an H_v circuit plus one NOT and one AND.

**Verification**: 
- v=3: C(P_e) ≤ 20; exact [9,17]
- v=4: C(P_e) ≤ 84; exact [12,78]

---

## 3. The Conditional Theorem (The Central Result)

### Hypothesis and conclusion

**Hypothesis (H):** There exist ε > 0, k > 0, and a family of vertex
sets U_v ⊆ R_v with |U_v| ≤ v^k such that

```
C_Bool(P_{U_v}) ≥ 2^{v^ε}  for infinitely many v.
```

The size condition is automatically satisfied with k = 1 because U_v
is a vertex set. The substantive, open condition is the circuit lower
bound. The choice of U_v may be nonuniform. Since P_∅ = ¬H_v, (H) is
equivalent to a stretched-exponential lower bound for H_v infinitely
often, allowing the exponent ε to shrink: output negation changes circuit
size by at most one. This does not make (H) equivalent to an arbitrary
superpolynomial circuit lower bound.

**Conditional conclusion:**

```
(H) ⇒ C_Bool(H_v) ≥ 2^{Ω(v^ε)} for infinitely many v
    ⇒ HAMPATH ∉ P/poly
    ⇒ NP ⊄ P/poly
    ⇒ P ≠ NP.
```

### Proof

By the vertex-blocker circuit transfer, for every v in the infinite set
specified by (H),

```
C_Bool(H_v) ≥ (C_Bool(P_{U_v}) − O(|U_v|+1))/(|U_v|+1)
            ≥ (2^{v^ε} − O(v^k))/(v^k+1)
            = 2^{Ω(v^ε)}.
```

The constants are independent of v and U_v. The last bound holds for all
sufficiently large v in that infinite set, not necessarily for every
large v. With N = v(v−1), it is also 2^{Ω(N^{ε/2})} on those sizes.
This exceeds every polynomial in N on an unbounded sequence of input
lengths, ruling out polynomial-size circuits for HAMPATH. Since HAMPATH
belongs to NP, NP is not contained in P/poly; P ⊆ P/poly then gives
P ≠ NP.

The separate edge predicate also has a two-copy transfer. A
stretched-exponential lower bound for P_{e_v} infinitely often would
likewise imply P ≠ NP, but is not the vertex-blocker hypothesis (H).

### Status Table

| Component | Status |
|---|---|
| Vertex-blocker definition and circuit reduction | ✅ Established |
| Separate two-copy edge-blocker reduction | ✅ Established |
| Infinitely-often asymptotic transfer | ✅ Established |
| P/poly and NP implication | ✅ Established |
| **Hypothesis (H)** | **🔓 OPEN** |

**The derivation is complete and rigorous conditional on (H).**

---

## 4. The Degree-(v−1) Slice Impossibility Theorem

### Theorem

No measure on the degree-(v−1) component [ML(·)]_{v−1} alone can separate H_v from f_v.

### Proof

f_v is in P with a polynomial-size circuit, yet:

```
[ML(f_v)]_{v−1} = HP_v = [ML(H_v)]_{v−1}  (exactly)
```

Any measure μ depending only on the degree-(v−1) component gives:

```
μ(H_v) = μ(f_v)
```

If μ is large on H_v (as required for a lower bound), it is equally large on the easy function f_v, so it cannot be chargeable.

### Corollary

A superpolynomial lower bound on f_v implies one on H_v (since C_Bool(f_v) ≤ C_Bool(H_v) + O(v² log v)), so separating H_v from f_v is not needed. 

**What is required:** separating HP_v from easy functions g.

But any measure seeing only [ML(·)]_{v−1} cannot do this, because f_v itself is an easy function with [ML(f_v)]_{v−1} = HP_v.

**Therefore:** The measure must use more than the degree-(v−1) slice.

---

## 5. The F₂ Witness Factorization

### Proposition (verified for v=3)

Let R ⊆ E be nonempty (|R| ≥ 1). For U ⊆ R, Q_{R,U} is the edge-intersection predicate from Section 2, and C_U = 1 + Q_{R,U} in F₂. It is not the vertex-blocker P_U.

For S ⊆ R, H_S(x) = 1 iff x contains a directed Hamiltonian path disjoint from S. 

Then in F₂[E]:

```
H_S = 1 + ∏_{U⊆R, U∩S=∅} C_U

D_R H := ⊕_{S⊆R} H_S = C_∅ · ⊕_{S⊆R} ∏_{∅≠U⊆R, U∩S=∅} C_U
```

### Proof

A path avoiding S exists iff at least one inclusion-minimal U satisfies U∩S=∅ and Q_{R,U}(x)=1, giving:

```
H_S = ∨_{U∩S=∅} Q_{R,U} ≡ 1 + ∏(1+Q_{R,U}) mod 2
```

Since ∅∩S=∅ for every S, C_∅ factors out of every product. Summing over all 2^{|R|} subsets S in F₂ annihilates the constant term Σ_{S⊆R} 1 ≡ 2^{|R|} ≡ 0 mod 2.

### Physical Meaning

C_∅(x) = 0 whenever x contains a Hamiltonian path completely disjoint from R; then H_S(x) = 1 for all S, so D_R H(x) = 0 automatically.

**Verification**: 32 inputs have a path disjoint from R (v=3, R={(0,1),(1,2)}), and D_R H = 0 for all 32.

### Defect Factorization

D_E = A_E · Q_E verified on all r, geometries, v=4,5. Corrected identity D₂ = A_E·(1+H+G₀) verified with 0 mismatches.

**Joint defect signatures:**
- v=4 balanced: 43
- v=5 balanced: 646
- v=6 balanced: 14,912 (45.51% of 32,768)
- v=6 balanced triangle D_E: 27,922 (reproducible)

**Note**: The number 31,768 was retracted (not computed); do not use it.

**Q_E complexity**: Essentially as complex as D_E at larger r; no lower bound follows. Q_E does not exist for P_e (18,464 violations at v=4).

**Defect differences**: D_e, D_{e,f}, D_{e,f,g} are never identically zero at v=3,4,5; term counts grow fast (D_e: 4 → 152 → 35,656) but term count is an upper-bound proxy for AC, not a lower bound.

---

## 6. Multi-Degree Terms and Gate Topology Are Essential

### Theorem (Multi-Degree Expansion)

```
ML(f_v)(x) = Σ_{P∈P_v} x_P ∏_{e∈E\P}(1−x_e) 
           = HP_v(x) + Σ_{d=v}^{N} [ML(f_v)]_d(x)
```

### Theorem (Higher-Degree Cancellation, verified for v=3)

At degree d = v−1:
```
ML(f_v) = HP_v(x)
```

which has v! nonzero monomials. The proposed exponential
coefficient-matrix rank bound is not established by the draft proof
(Section 9).

Across degrees d ≥ v, the product ∏_{e∈E\P}(1−x_e) introduces massive alternating-sign cancellations so that:

```
ML(f_v)(x) = 0  on every input of Hamming weight |x| ≥ v
```

By contrast, the pure polynomial P_pure(x) = HP_v(x) evaluates to the number of Hamiltonian paths (up to v!) on dense graphs rather than Boolean values.

**Verification:**
- ML(f_v) = 0 on all |x| ≥ 3
- ML(f_v) = 1 iff x is exactly a path edge set
- HP_v on the complete graph = 6 = 3!
- Nonzero monomials by degree: {2: 6, 3: 20, 4: 15, 5: 6, 6: 1}
- 42 of 48 monomials are degree ≥ v

### Limitation of the degree-(v−1) slice

The multilinear representation of f_v contains higher-degree terms that
cancel on inputs of weight at least v. This is a property of the function's
polynomial representation, not a claim that a Boolean circuit must explicitly
construct those terms.

Section 4 rules out separating H_v from f_v by a measure depending only on
the degree-(v−1) slice. It does not classify all possible circuit measures
or show that inspecting wiring automatically avoids any barrier.

---

## 7. General Barrier: Representation Transfer

### Barrier principle

A lower bound proved for one computational representation does not
automatically transfer to another representation. A transfer requires an
explicit theorem relating the representations and accounting for the
conversion cost.

This is a general methodological barrier in complexity arguments. It is
not an unconditional impossibility theorem: it does not say that a
representation transfer can never be proved. It says that the transfer
cannot be inferred from a bound in the source representation alone.

### Concrete instances in this project

1. **Counting polynomial versus Boolean function.** The bound
   \(\operatorname{rank}(M_{A,B}(HP_v))\le v(v-1)\) concerns the
   path-counting polynomial and one fixed partition. It does not establish
   the rank of \(\mathrm{ML}(H_v)\), the unique multilinear
   representative of the Boolean existence function.
2. **Boolean-domain agreement versus polynomial identity.** The Fermat
   construction produces a circuit polynomial that agrees with \(H_v\)
   on Boolean inputs. It need not equal \(\mathrm{ML}(H_v)\).
3. **Communication rank versus unrestricted circuits.** Matrix rank
   supplies a communication lower bound for the selected partition.
   Without a separate conversion theorem, it does not supply a strong
   unrestricted Boolean-circuit lower bound.
4. **Arithmetic versus Boolean circuits.** An arithmetic-circuit lower
   bound is not automatically a lower bound for unrestricted Boolean
   circuits. The required simulation or reduction must be proved with
   its size overhead.

The detailed counting-polynomial rank and Fermat conversion are proved
in [the Boolean–counting comparison note](rank_work/boolean_counting_transfer.md).
The critical-edge rank ceiling and its limits are stated in the front-page
[rank framework](README.md#rank-framework).

### Scope

The barrier principle identifies missing proof steps; it does not prove
that every possible transfer is impossible. A future theorem that
establishes a suitable representation conversion would cross the barrier.
Until then, conclusions must remain within the representation and model
actually covered by each result. This principle is not itself a circuit
lower bound and does not prove \(P\ne NP\).

---

## 8. The Obstruction Catalog

This section documents **why common approaches fail**, primarily for the
separate edge predicate P_e. These observations do not automatically
rule out approaches to the vertex-blocker hypothesis (H).

### General Obstructions

#### (A) Counting Cap

Total k-restrictions with k = O(log n) is C(n,k)·2^k ≤ 2^{(log₂n)(log₂n+1)} — quasipolynomial. 

No measure counting distinct k-residuals or any statistic of them can reach 2^{cv^ε}.

#### (B) Symmetry Ceiling

Any measure counting distinct values of a permutation-invariant statistic of residuals is capped at v^{O(log log v)}.

#### (C) Minimal-True-Points Obstruction

Any measure defined via minimal true points alone cannot distinguish f_v from H_v (since M(f_v) = M(H_v)).

#### (D) Restriction-Splitting

A max over k-restrictions fails the AND induction: a k-restriction on f = g∧h splits as k_g + k_h = k, leaving one component less restricted and more balanced.

#### (E) AND/OR Pair-Multiplication

For ANY invariant counting distinct objects (residuals, subfunctions, signatures, defect patterns), the AND (or OR) of two functions on disjoint variables **MULTIPLIES** the distinct objects, so the induction:

```
Φ(f) ≤ Φ(g)+Φ(h)+O(1)
```

is **FALSE**. The only escape (log) caps the invariant at polynomial size.

#### (F) MULT is the Universal Witness

The middle bit of multiplication attains the maximum under every partition tried, so any count large for P_e is at least as large for MULT.

#### (G) f_v Beats P_e on Defect Structure

The easy exact-path function has MORE defect mass than the target at every v and every defect order.

#### Biclique-Cover Log Obstruction

A cover number ρ gives at most C(f) ≥ Ω(log ρ), because a size-s circuit yields an O(s)-bit protocol and nondeterministic communication is log₂ρ.

**Consequence:** Even a proved ρ ≥ 2^{Ω(v)} gives only a **linear circuit bound**.

The graph-cover circuit-transfer gap is **fundamental**.

**Biclique ratio evidence:**
- Explicit biclique B2 covers 42% (v=4) and 49% (v=5) of Ḡ_v — increasing, so ρ = O(1) there
- For the balanced cut, max biclique ratio is 42% (v=4), 28% (v=5), ≥21% (v=6) — slow decay, not proved

### Fundamental Barriers

The following established barriers constrain relevant proof methods under
their respective assumptions:

1. **Relativization** (Baker–Gill–Solovay 1975)
2. **Natural Proofs** (Razborov–Rudich 1997)
3. **Algebrization** (Aaronson–Wigderson 2008)

The natural-proofs barrier applies under its standard hypotheses; it is
not, by itself, an unconditional requirement on every possible proof of (H).

### Candidate Failures (Detailed Summary Table)

| Candidate | Exact Failure |
|---|---|
| **Communication complexity / rank** | Closed by theorem: D(f) ≤ n; size-s circuit simulates in O(s) bits. Caps at O(v²). |
| **Restriction / direct sum** | Gate survival under p-restriction is q = p exactly; recurrence telescopes to polynomial. P_e does not decompose into independent copies. |
| **Reduction** | No known explicit function has a superpolynomial unrestricted circuit lower bound to reduce from. Monotone bounds don't apply (P_e non-monotone); AC⁰ is bounded-depth only; arithmetic bound doesn't transfer (Thm (T) unproved). |
| **Monomial-counting** | Fails in the wrong direction: P_e at v=3 has 8 ANF / 15 real monomials; OR₆ and XOR₆ have 63 monomials with 5-gate circuits. |
| **C2 (distinct monotone k-residuals)** | Collapses to ≈1 on non-monotone P_e (v=4: C₁³=1513, C₂³=1). Gate-charging lemma open (single-partition bound gives only C₂ ≤ C(n,k)·2^{s+1}, exponential in s). |
| **W^nu (distinct #true among non-unate k-residuals)** | Both (UB) and (LB) FALSE. (UB) disproved by F_m = [x<y]∧(z₁⊕z₂), linear circuit, W^nu_k(F_m) ≥ C(m,k) = exp(Ω((log m)²)). (LB) disproved by symmetry: W^nu_k(P_e) ≤ (2k+1)·2^k(2k+2)^{2k} = v^{O(log log v)} = o(2^{v^δ}). |
| **C1^{nu,t}** | F_m is a chargeability counterexample for t=1,2 (15,074 at m=8); multiplication m=10 gives 76,835/77,520 (99.1%) for all t ≤ 13. |
| **D (indecomposable k-residuals)** | Fails in the wrong direction: f_v has MORE than P_e (v=3: 0 vs 3; v=4: 190 vs 220). |
| **Interaction-graph (connected k-residuals)** | Mixed derivatives don't respect disjoint factorisation; near-complete graphs everywhere (density 0.986–1.000); F_m superpolynomial; no separation from f_v. |
| **Φ₁ (distinct sensitivity sets)** | Refuted by MAJ: P_e 222 vs MAJ 1717 at v=4. |
| **Φ₂ (distinct critical/essential sets)** | Refuted by MAJ: P_e 8,407 vs MAJ₂₀ = 167,961 at v=5. |
| **Ψ_k (k-residuals where a variable is essential)** | Fails (1) counting cap — 98% saturated at v=4 (1291 of 1320); (2) AND induction fails (196 vs 62, 388 vs 142 — residual of an AND is a pair, distinct pairs multiply). |
| **Φ_D (generalized defect signature)** | Refuted by f_v: D_E(P_e) = 2,5,17 vs D_E(f_v) = D_E(H_v) = 8,57,834 identically, ratio 4 → 11.4 → 49 growing. |
| **Ψ_bal (max residual balance)** | Refuted by MAJ (2^{n−4} exponential), F_m (2^{n−4} on a linear circuit), and restriction-splitting (256 vs 16, 2048 vs 32). |
| **Ψ^{unate}_{v−2,e}** | Path restrictions give only (v−1)(v−2) distinct residuals (verified v=3: 2, v=4: 6), not (v−2)! — endpoints determine them, O(v²). AND/OR/MAJ give C(N−1,v−2) = 2^{Ω(v log v)} unate residuals on poly-size circuits. |
| **Gate-sharing, distinct contexts (Φ₁)** | MULT attains the absolute maximum at every v (8,64,1024); AND induction refuted (64 from 8·8). |
| **Gate-sharing, reuse-forcing (PackCS)** | P_e flat (1 at v=3,4,5), loses to f_v everywhere; EQ kills chargeability (PackCS(EQ_k) = 2^k on a linear circuit); AND induction fails (16 > 4+4=8); proof closing the family (Lemma A PackCS(f) ≤ m·2^m; Lemma B PackCS(EQ) = 2^m with C(EQ) = O(m) — no m works). |
| **Multi-edge / weighted perturbation** | MULT tracks P_e at every t and exceeds it at v=4; Prof₃(MULT) = 483,913 vs P_e 20,504 (24×); FWHT ratio 0.76–2.7, never superpolynomial. |
| **Defect-based** | f_v beats P_e at every v and every defect order (v=5 term counts 4,645,140 vs 1,404,036); MAJ kills term counts (Φ_term1(MAJ₁₃) = 16,744); AND/OR induction multiplies (760 vs additive bound 61). |
| **Sharing lemma / Dist** | EQ_n kills all count/rank measures (D = rank = #min = #true = 2^n, C = O(n)). #max-false DEFINITIVELY REFUTED: 9, 83, 1855, 80,716 (v=3,4,5,6) = 2^{Θ(v²)}, violating the Held–Karp ceiling. |

---

## 9. The Open Lower-Bound Problem

The precise open problem is to establish (H) for some family of vertex
sets U_v. One possible approach is a circuit-chargeable measure Φ with
an appropriate stretched-exponential lower bound on P_{U_v} for
infinitely many v. A polynomial loss in converting Φ to circuit size
can be absorbed by reducing the exponent ε.

The experiments and candidate failures above largely concern P_e rather
than P_U. They inform a separate edge-based approach, but do not by
themselves establish or refute the required vertex-blocker lower bound.
Section 4 shows that the degree-(v−1) slice alone cannot separate H_v
from the easy exact-path function; it is not a general classification of
all possible circuit lower-bound methods.

---

## 10. Status of Known Results

### Rank Formula (KNOWN, not novel)

```
rank_Q(M^{(m)}) = C(2m−2, m−1)
```

**Source:** Raz–Spieker (1995), "On the 'Log Rank'-Conjecture in Communication Complexity", Combinatorica 15(4):567–588, for the bipartite matchings connectivity matrix.

**Restatement:** Thm 4.3 in Curticapean–Lindzey–Nederlof (2018).

**Important:** It does not imply a Boolean circuit lower bound.

### HP_v Flattening Rank Bound (Unverified Draft)

```
rank_Q(M_{A_v,B_v}(HP_v)) ≥ 2^{⌊(v−2)/2⌋}
```

The [draft proof](proofs/03_exponential_coefficient_rank.md) does not give
a valid explicit identity-submatrix construction. The general bound is
therefore not established by that draft; the earlier small-instance claims
do not replace a general proof.

**Status:** Not found in the searched literature as a statement about HP_v/HC_v.

**Closest prior idea:** Cygan–Kratsch–Nederlof (arXiv:1211.1506), whose X_t matchings induce a permutation submatrix of size 2^{t/2−1} in the matchings connectivity matrix over GF(2) — same shape/exponent, different matrix/field/objects.

**Assessment:** "Not found" is evidence of a candidate contribution, not proof of priority or novelty.

### Arithmetic Lower Bound (Conditional Only)

An OpenAI manuscript dated November 24, 2026 claims:
```
AC(HC_N) ≥ exp(c(log N)²/(log log N)²)
```

over every field.

**Status:** 
- AI-generated
- **NOT** checked by a human mathematician
- **NOT** independently verified
- Theorem (T) — AC(HP_v) ≤ poly(v, C_Bool(H_v)) — is **UNPROVED** (Hrubeš, ECCC TR15-067)
- (T) is equivalent to P ≠ NP conditional on the preprint
- Cannot be proved as a stepping stone

---

## 11. Conclusion

**The conditional implication is proved:**

```
(H) ⟹ C_Bool(H_v) ≥ 2^{Ω(N^{ε/2})} infinitely often
    ⟹ HAMPATH ∉ P/poly ⟹ NP ⊄ P/poly ⟹ P ≠ NP
```

**The hypothesis (H)** is the open vertex-blocker lower bound stated in
Section 3. The edge-blocker lower bound is a distinct sufficient hypothesis.

**What we know:**
- ✅ Several approaches to the edge-blocker lower bound have documented obstructions
- ✅ Seven general obstructions rule out entire classes of measures
- ✅ The obstruction catalog is comprehensive and detailed
- ❌ **No proof of (H) is known**
- ❌ The listed edge-blocker obstructions do not prove or disprove (H)

---

## Critical Note

**P ≠ NP is not proved.**

This document establishes that proving hypothesis (H) would prove P ≠ NP.
It does not establish P ≠ NP itself or claim that (H) is necessary for it.

The obstruction catalog shows why direct approaches fail, narrowing the research frontier to specific, unresolved mathematical questions.
