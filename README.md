# The Road to P ≠ NP

**Subtitle**: Structural and Algebraic Approaches to Boolean Circuit Lower Bounds for Directed Hamiltonian Path

An open mathematical research project investigating whether directed Hamiltonian Path requires superpolynomial-size unrestricted Boolean circuits.

---

## Project Overview

This repository preserves, formalizes, tests, and extends mathematical research toward a proof that:

```
C_Bool(H_v) ≥ 2^{Ω(v^ε)}
```

for constants c, ε > 0, where H_v is the Boolean function for directed Hamiltonian Path and C_Bool denotes the size of unrestricted Boolean circuits.

### Why Directed Hamiltonian Path?

1. **NP-Completeness**: HAMPATH is NP-complete
2. **Superpolynomial Circuit Lower Bounds → P ≠ NP**: Any superpolynomial unrestricted circuit lower bound for an NP-complete problem implies P ≠ NP
3. **Algebraic Structure**: The critical-edge function P_e and related functions have rich algebraic properties that may be exploitable
4. **Reduction from P_e**: Lower bounds on the critical-edge function transfer to H_v

### The Central Target

The main open problem is to prove a circuit lower bound using **gate-sharing analysis**:
- How much circuit area is consumed by handling the structural constraints of Hamiltonian paths?
- Can algebraic rank be converted into circuit-size lower bounds?
- Do multilinear polynomials encode gate-reuse constraints?

---

## 🎯 START HERE: The Conditional Theorem

**This is the central research document for the entire project.**

👉 **[Read THE_CONDITIONAL_THEOREM.md](THE_CONDITIONAL_THEOREM.md)** ⬅️

This document proves:

```
IF C_Bool(P_{U_v}) ≥ 2^{v^ε} infinitely often
   for some ε > 0 and vertex sets U_v  [hypothesis (H)]
THEN HAMPATH ∉ P/poly, NP ⊄ P/poly, and P ≠ NP
```

**Status:**
- ✅ The conditional theorem is fully proved
- 🔓 Hypothesis (H) is the single missing link
- ✅ Attempted routes for the separate edge-blocker predicate are documented with obstructions
- ✅ 7 general obstructions rule out entire classes of approaches

**Key insight:** Proving the stated vertex-blocker lower bound would imply P ≠ NP; it is not known to be necessary.

---

## What Has Been Established ✅

| Result | Status | Reference |
|--------|--------|-----------|
| Single-partition residual-function bound | Proven | [Proof 1](proofs/01_single_partition_residual_bound.md) |
| Exact multilinear degree identity | Proven | [Proof 2](proofs/02_multilinear_degree_identity.md) |
| Exponential coefficient-matrix rank | Verification required | [Proof 3](proofs/03_exponential_coefficient_rank.md) |
| Representation-theoretic rank calculation | Established (known result) | [Proof 4](proofs/04_representation_theoretic_rank.md) |
| Unate residual parity elimination | Proven | [Proof 5](proofs/05_unate_residual_results.md) |
| Slice measure obstruction (counterexample) | Proven | [Proof 6](proofs/06_slice_measure_obstruction.md) |
| Cumulative measure failure (counterexample) | Proven | [Proof 7](proofs/07_cumulative_measure_counterexample.md) |
| Conditional lower-bound transfer | Proven | [Proof 8](proofs/08_conditional_lower_bound_transfer.md) |
| **THE CONDITIONAL THEOREM** | ✅ **Fully Proved** | **[THE_CONDITIONAL_THEOREM.md](THE_CONDITIONAL_THEOREM.md)** |

---

## What Has NOT Been Established ❌

| Target | Status |
|--------|--------|
| Superpolynomial lower bound for P_e | Open (main target) |
| Hypothesis (H): lower bound for vertex-blocker P_{U_v} | Open |
| Superpolynomial lower bound for H_v | Open (main target) |
| Gate-sharing theorem | Open (critical blocker) |
| Circuit-chargeable residual measure | Open |
| Proof of P ≠ NP | Open |

**Critical Rule**: Do not claim that P ≠ NP has been proved. Do not claim that an unrestricted Boolean circuit lower bound has been established. The central lower-bound target remains open.

---

## Repository Structure

```
road-to-p-not-equal-np/
├── README.md                          # This file
├── CONTRIBUTING.md                    # Contribution guidelines
├── LICENSE                            # License (MIT or similar)
├── CITATION.cff                       # Citation file
│
├── mathematics/
│   ├── notation.md                    # Mathematical notation and conventions
│   ├── definitions.md                 # Formal definitions
│   ├── core_functions.md              # H_v, P_e, f_v
│   ├── critical_edge_function.md      # Critical-edge function details
│   ├── multilinear_polynomials.md     # Multilinear polynomial theory
│   ├── coefficient_matrix_rank.md     # Rank construction
│   ├── representation_theory.md       # Representation-theoretic results
│   ├── residual_functions.md          # Residual diversity theory
│   ├── gate_sharing.md                # Gate-sharing problem (open)
│   └── open_problems.md               # Unresolved research questions
│
├── proofs/
│   ├── 01_single_partition_residual_bound.md
│   ├── 02_multilinear_degree_identity.md
│   ├── 03_exponential_coefficient_rank.md
│   ├── 04_representation_theoretic_rank.md
│   ├── 05_unate_residual_results.md
│   ├── 06_slice_measure_obstruction.md
│   ├── 07_cumulative_measure_counterexample.md
│   └── 08_conditional_lower_bound_transfer.md
│
├── counterexamples/
│   ├── majority.md                    # Why majority doesn't satisfy lower bounds
│   ├── parity.md                      # Why parity provides obstruction
│   ├── and_composition.md             # Compositionality failures
│   ├── cumulative_residual_counting.md
│   └── unate_filter_controls.md
│
├── experiments/
│   ├── README.md                      # Experiment guide
│   ├── psi3/
│   │   ├── verify_psi3.py            # Exact Ψ₃ enumeration
│   │   ├── full_k_sweep.py           # Complete k-sweep verification
│   │   └── expected_results.json      # Ground truth results for v=4
│   ├── coefficient_rank/
│   │   └── verify_rank.py            # Rank verification script
│   └── test_data/
│
├── formalization/
│   └── lean/                          # Lean 4 formal proofs (optional)
│       ├── lakefile.lean
│       └── Main.lean
│
├── research/
│   ├── research_log.md                # Ongoing research notes
│   ├── failed_approaches.md           # Lessons learned
│   ├── current_frontier.md            # State of the art
│   ├── next_steps.md                  # Recommended next steps
│   └── theorem_status.md              # Detailed status table
│
├── paper/
│   ├── main.tex                       # Main research paper
│   ├── references.bib                 # Bibliography
│   ├── abstract.md                    # Abstract
│   └── build_instructions.md          # How to build the paper
│
└── docs/
    ├── project_overview.md            # High-level overview
    ├── mathematical_background.md     # Background reading
    ├── research_methodology.md        # How this project is conducted
    └── glossary.md                    # Terminology guide
```

---

## Quick Start

### **0. THE CONDITIONAL THEOREM (CENTRAL DOCUMENT)**

👉 **START WITH: [THE_CONDITIONAL_THEOREM.md](THE_CONDITIONAL_THEOREM.md)**

This document:
- Proves the conditional theorem: (H) ⟹ P ≠ NP ✅
- Identifies the single missing hypothesis (H)
- Documents attempted edge-blocker routes with obstructions
- Catalog of why common approaches fail
- Clear roadmap for future research

**Read this first to understand the whole project.**

### 1. Understand the Mathematics

Then read the foundational material:
- [Mathematical Notation](mathematics/notation.md)
- [Formal Definitions](mathematics/definitions.md)
- [Project Overview](docs/project_overview.md)

### 2. Read the Individual Proofs

Each proof document is self-contained:
- [Proof 1: Single-Partition Residual Bound](proofs/01_single_partition_residual_bound.md)
- [Proof 2: Multilinear Degree Identity](proofs/02_multilinear_degree_identity.md)
- [Proof 3: Coefficient-Matrix Rank](proofs/03_exponential_coefficient_rank.md)

### 3. Run the Experiments

Reproduce the exact computations:
```bash
cd experiments/psi3
python verify_psi3.py          # Verify exact Ψ₃ enumeration for v=4
python full_k_sweep.py          # Complete k-sweep
```

### 4. Understand the Gap

Read:
- [The Gate-Sharing Problem](mathematics/gate_sharing.md)
- [Failed Approaches](research/failed_approaches.md)
- [Current Frontier](research/current_frontier.md)

---

## Research Status Summary

### Established Results

1. **Single-Partition Residual Bound** (Theorem 1)
   - Any function computed by a size-s circuit has ≤ 2^{s+1} residual functions
   - Proven for any circuit and partition
   - Limitation: Weak bound for large circuits

2. **Multilinear Degree Identity** (Theorem 2)
   - HP_v has degree exactly v−1 in multilinear polynomial form
   - [ML(H_v)]_{v−1} = HP_v
   - [ML(f_v)]_{v−1} = HP_v (same polynomial for exact-path slice)
   - Implication: Degree-v−1 analysis cannot distinguish H_v from f_v

3. **Exponential Coefficient-Matrix Rank** (Theorem 3)
   - M_{A_v,B_v}(HP_v) has rank ≥ 2^⌊(v−2)/2⌋
   - Strong algebraic structure
   - Limitation: Rank ≠ circuit size without additional machinery

4. **Conditional Lower-Bound Transfer** (Theorem 8)
   - IF C_Bool(P_e) ≥ 2^{cv^ε} THEN C_Bool(H_v) ≥ 2^{Ω(v^ε)}
   - Premise not proved

### Finite Enumerations

**Ψ₃ Measure for v=4, N=12, e=(0,1)**:

| k | H₄ | P_e | f₄ |
|---|----|----|-----|
| 0 | 1  | 1  | 1   |
| 1 | 22 | 22 | 22  |
| 2 | 220| 220| 169 |
| 3 | 1298| 1291| 503|
| ... | ... | ... | ...|

These are exact truth-table enumerations, not asymptotic theorems.

---

## Open Problems

### 1. The Gate-Sharing Problem (Critical)

Can algebraic properties of HP_v be converted into circuit-size lower bounds?

The challenge:
- A single gate can contribute to multiple residual functions
- Multiple gates can jointly generate diversity through shared subcomputations
- Naive residual counting ignores gate reuse

**Needed**: A rigorous theorem quantifying how gate reuse limits the information available to any circuit.

### 2. Circuit-Chargeable Residual Measure

Can residual diversity be charged to circuits?

Must satisfy:
- Defined on any Boolean function
- Gives lower bounds for simple functions (AND, OR, XOR, majority)
- Satisfies useful composition inequalities
- Cannot be artificially inflated by padding

### 3. Transfer from P_e to H_v

Improve or prove the conditional transfer theorem:
```
C_Bool(P_e) ≥ 2^{cv^ε} ⟹ C_Bool(H_v) ≥ 2^{Ω(v^ε)}
```

---

## Research Integrity Rules

These rules are mandatory:

1. Never invent a theorem
2. Never describe a conjecture as a proof
3. Never infer an asymptotic result from a finite experiment
4. Never claim a circuit lower bound from algebraic rank without a valid transfer theorem
5. Never omit assumptions from a theorem
6. Never hide counterexamples or failed approaches
7. Never delete failed research from the record
8. Never silently change mathematical definitions
9. Never use `sorry`, axioms, or placeholders as completed proofs
10. Never report tests as passing unless actually run
11. Never fabricate citations
12. Never claim that this repository proves P ≠ NP

---

## How to Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

Short version:
1. Inspect existing mathematics before proposing new results
2. Test new theorems against simple functions before acceptance
3. Provide reproducible computational evidence for claims
4. Label all results with current status (Established/Open/Failed)
5. Preserve failed approaches in the research record

---

## Suggested Reading Order

1. [Glossary](docs/glossary.md)
2. [Mathematical Background](docs/mathematical_background.md)
3. [Project Overview](docs/project_overview.md)
4. [Notation and Definitions](mathematics/notation.md)
5. [Formal Definitions](mathematics/definitions.md)
6. Each proof (01-08) in sequence
7. [The Gate-Sharing Problem](mathematics/gate_sharing.md)
8. [Failed Approaches](research/failed_approaches.md)
9. [Next Steps](research/next_steps.md)

---

## Reproducibility

All experiments are deterministic and can be reproduced:

```bash
cd experiments/psi3
python verify_psi3.py --v 4 --edge 0 1 --output results.json
```

All papers compile with standard tools:
```bash
cd paper
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

---

## Citation

If you use results from this repository, please cite:

```bibtex
@software{road_to_p_ne_np,
  author = {Your Name},
  title = {The Road to P ≠ NP: Structural and Algebraic Approaches to Boolean Circuit Lower Bounds},
  year = {2024},
  url = {https://github.com/Slangy0-AFK/The-Road-to-P-NP}
}
```

---

## License

This repository is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

## Status

**Last Updated**: 2024

**Next Research Target**: 

Develop a rigorous gate-sharing theorem that converts structural complexity of the critical-edge function into unrestricted Boolean circuit-size lower bounds.

This is the critical missing piece: algebraic structure alone is not sufficient. We need to prove that any circuit computing H_v must reflect (or be charged based on) this algebraic structure.

---

## Questions?

See [docs/glossary.md](docs/glossary.md) for terminology.

See [docs/mathematical_background.md](docs/mathematical_background.md) for foundational concepts.

See [research/research_log.md](research/research_log.md) for recent developments.