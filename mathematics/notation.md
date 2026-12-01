# Mathematical Notation and Conventions

## Vertices and Edges

- **v**: number of vertices in the directed graph
- **N = v(v−1)**: total number of directed edge variables
- **E = {x_{ij} : 1 ≤ i, j ≤ v, i ≠ j}**: the set of directed edge variables
  - x_{ij} = 1 if there is an edge from vertex i to vertex j
  - x_{ij} = 0 otherwise

## Boolean Functions and Circuits

- **H_v(x)**: the Boolean function for directed Hamiltonian Path
  - Returns 1 iff the edge set contains at least one Hamiltonian path
  - Degree-v OR of v! conjunctions (one per permutation)

- **C_Bool(f)**: the unrestricted Boolean circuit size for function f
  - Counts the total number of gates (AND, OR, NOT)
  - No restrictions on depth, fan-in, fan-out, or gate sharing

- **P_e(x)**: the critical-edge function for edge e
  - Returns 1 iff the edge set contains a Hamiltonian path AND
    deleting edge e destroys all Hamiltonian paths
  - Formally: H_v(x) ∧ ¬H_v(x|_{x_e=0})

- **f_v(x)**: the exact-path slice
  - f_v(x) = H_v(x) ∧ 1[|x| = v−1]
  - Returns 1 iff the edge set is exactly a single Hamiltonian path
  - Different from P_e despite sharing minimal true points

## Multilinear Polynomials

- **ML(f)**: the unique multilinear polynomial representation of Boolean function f
  - ML(f) = Σ_{S ⊆ E} a_S · x_S
  - Coefficients recovered by: a_S = Σ_{T ⊆ S} (−1)^{|S|−|T|} · f(1_T)

- **[ML(f)]_d**: the homogeneous component of degree d in ML(f)

- **HP_v**: the Hamiltonian-path polynomial
  - HP_v = Σ_{π ∈ S_v} m_π
  - m_π = ∏_{i=1}^{v−1} x_{π_i, π_{i+1}} (the path-monomial for permutation π)
  - Highest nonzero degree component in both H_v and f_v

## Residual Functions and Restriction

For a partition X ∪ Y = E and an assignment α to variables in Y:

- **f|_Y=α**: the residual function obtained by fixing variables in Y to α
  - Domain restricted to free variables (those in X)

- **D_f(X)**: the number of distinct residual functions
  - D_f(X) = |{f|_{Y=α} : α ∈ {0,1}^{|Y|}} (considering distinct truth tables)|

- **Essential variables**: a variable x_i is essential in a residual if changing it alone changes the output

## Representation-Theoretic Objects

- **S_m**: the symmetric group on m elements
- **H = Stab(1)**: the stabilizer subgroup (isomorphic to S_{m−1})
- **r = (1, 2, ..., m)**: an m-cycle in S_m
- **c = r^{−1}**: the inverse of the m-cycle
- **T = c·r·p·r^{−1}·p^{−1}**: the conjugacy class construction (p ∈ H)

## Coefficient Matrix Rank

For a multilinear polynomial P = Σ_{S} c_S · x_S and partition E = A ∪ B:

- **M_{A,B}(P)**: the coefficient matrix where entry (U,W) is c_{U∪W}
  - Rows indexed by subsets of A
  - Columns indexed by subsets of B

- **rank_Q(M)**: exact rank over the rationals

## Measure Notation

- **Ψ_k(f)**: residual diversity measure at restriction size k
  - Ψ_k(f) = max_i |{f|_{S=α} : |S| = k, i ∉ S, i essential in f|_{S=α}}|

- **Φ_j(f)**: sensitivity-set based measure
  - Various formulations attempted; all shown to have inadequate lower bounds

## Complexity Measures

- **C_Bool(H_v) ≥ 2^{Ω(v)}**: the main target lower bound
  - Current known lower bounds: exponential in v (from algebraic rank)
  - Current upper bounds: approximately 2^v · poly(v)

---

## Important Distinctions

1. **H_v vs f_v**: Both are related to Hamiltonian paths but are distinct functions
   - H_v = "is there a Hamiltonian path?" (monotone, 2^v OR of paths)
   - f_v = "is the edge set exactly one Hamiltonian path?" (requires exact count)

2. **Multilinear degree vs circuit depth**: An algebraic result about multilinear polynomial degree does not immediately transfer to circuit-size lower bounds

3. **Coefficient rank vs circuit rank**: Algebraic rank of a coefficient matrix is not the same as circuit-size lower bounds without an explicit transfer theorem

4. **Small experiments vs asymptotic theorems**: Exact computations for v=4 are not proofs of asymptotic behavior

5. **Established results vs open conjectures**: Every claim must be clearly labeled with its current status
