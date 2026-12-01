# Contributing to The Road to P ≠ NP

Thank you for your interest in this mathematical research project. This document provides guidelines for contributing.

---

## Core Principles

This project is built on research integrity:

1. **Never invent theorems** - only state what has been proven
2. **Never hide failures** - preserve failed approaches with their counterexamples
3. **Never claim too much** - clearly label open problems, conjectures, and results awaiting verification
4. **Make everything reproducible** - provide code, scripts, and verifiable evidence for all claims

---

## Types of Contributions

### 1. Mathematical Proofs

**Before proposing a new theorem**:
- Read all existing proofs (in `proofs/`)
- Read the failed approaches (in `research/failed_approaches.md`)
- Test your idea against simple functions (AND, OR, XOR, majority)

**When submitting a proof**:
- Write in Markdown in the appropriate `proofs/` file
- State all assumptions clearly
- If not fully proven, mark it as "Verification Required"
- Include citations to source material
- Never use `sorry`, axioms, or placeholders as completed proofs

**What we're looking for**:
- Novel gate-sharing theorems
- Circuit-chargeable residual measures
- Transfer theorems converting algebraic bounds to circuit size
- Counterexamples to proposed measures

### 2. Computational Experiments

**Before proposing an experiment**:
- Identify what it verifies
- Design deterministic, reproducible code
- Use exact arithmetic (not floating-point for counts)

**When submitting code**:
- Place in appropriate `experiments/` subdirectory
- Include docstring explaining the experiment
- Use Python 3.8+ (no external dependencies if possible)
- Run the script and verify outputs before submitting
- Save results to JSON with metadata

**What we're looking for**:
- Verification of small-instance predictions
- Tests of proposed measures on control functions
- Coefficient-matrix rank computations
- Exact residual enumerations

### 3. Documentation

**Types of documentation**:
- Mathematical definitions and theorems (in `mathematics/`)
- Research logs and insights (in `research/`)
- Project organization and status (in `docs/`)

**Standards**:
- Use clear, precise mathematical language
- Include examples where helpful
- Link to related proofs and experiments
- Mark status clearly (Established/Open/Failed)

### 4. LaTeX Paper

The repository includes a LaTeX paper template. Contributions should:
- Keep the paper synchronized with repository proofs
- Update abstract if main results change
- Cite all sources properly
- Compile without errors

---

## Workflow

### 1. Plan Your Contribution

Create an issue or discussion describing:
- What you want to contribute
- Why it matters (what gap does it fill?)
- What evidence/proof will you provide?
- Rough timeline

### 2. Develop Your Work

- Work locally on your machine or branch
- Test thoroughly before proposing
- Document as you go
- Preserve negative results

### 3. Submit Your Contribution

Create a pull request with:
- Clear description of what's new
- Links to any related issues
- Test results (if applicable)
- Updated references in README or related docs

### 4. Code Review

- Address feedback from reviewers
- If your work doesn't pass review, preserve it in `research/failed_approaches.md`
- Never delete failed work without documenting why it failed

---

## Testing New Measures

Any proposed lower-bound measure or counting method must be tested against these functions:

| Function | Known Complexity | Circuit Size | Notes |
|----------|-----------------|--------------|-------|
| AND_n | Monotone | n-1 gates | Linear lower bound |
| OR_n | Monotone | n-1 gates | Linear lower bound |
| XOR_n | Balanced | O(n) or exp | Depends on basis |
| Majority_n | Balanced | Θ(n) | Empirically hard |
| Equality_n | Balanced | O(n) | Linear size |
| Threshold_k | Partial | O(nk) | Intermediate |

**A measure that fails on these basic functions is not suitable for P ≠ NP research.**

---

## Proof Standards

### For Established Theorems

- Complete, detailed proof
- All steps justified
- Assumptions stated explicitly
- Status: "✅ **Established**"

### For Verification Required

- Proof strategy outlined
- Key lemmas stated
- Known gaps identified
- Status: "⚠️ **Verification Required**"
- Indicate what needs to be verified

### For Failed/Open

- Document what was attempted
- Explain why it failed (with counterexamples if applicable)
- Preserve for future reference
- Status: "❌ **Open**" or "❌ **Failed**"

---

## Code Standards

- Python 3.8+
- No external dependencies unless necessary
- Clear docstrings on all functions
- Deterministic (same input → same output)
- Fast (should run in < 1 minute for v ≤ 5)

Example structure:
```python
def my_experiment(v):
    """
    Compute something for v-vertex complete graph.
    
    Args:
        v: number of vertices
        
    Returns:
        dict: results with keys 'configuration', 'results', 'metadata'
    """
    # Implementation
    pass
```

---

## Commit Messages

If making commits to the repository:

```
Descriptive title (< 50 characters)

Longer explanation of what changed and why.
Link to any related issues.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>
```

---

## Citation Standards

For references in proofs or paper:

- Use BibTeX format in `paper/references.bib`
- Include: author, title, year, publication venue
- Never fabricate citations
- Include DOI or URL where available

Example:
```bibtex
@article{Razborov1989,
  author = {Razborov, Alexander A.},
  title = {On the Method of Approximations},
  journal = {Proceedings of the 21st ACM STOC},
  year = {1989},
  pages = {167--176}
}
```

---

## Review Checklist

Before submitting, verify:

- [ ] No false claims ("proven," "established" only for completed proofs)
- [ ] All assumptions stated clearly
- [ ] Counterexamples included for failed approaches
- [ ] Code is deterministic and reproducible
- [ ] Mathematical notation consistent with `mathematics/notation.md`
- [ ] Definitions match those in `mathematics/definitions.md`
- [ ] Existing work preserved (not overwritten without explanation)
- [ ] README updated if core results change
- [ ] All new files have clear purpose and documentation

---

## Questions?

- Check [docs/glossary.md](docs/glossary.md) for terminology
- Read [docs/mathematical_background.md](docs/mathematical_background.md) for foundations
- Review [research/research_log.md](research/research_log.md) for recent work
- Look at existing proofs as examples

---

## Code of Conduct

This is a research project. We expect:
- Intellectual honesty and rigor
- Respectful discussion of ideas
- Recognition of intellectual contributions
- Willingness to revise incorrect ideas
- Preservation of the scientific record

---

## License

Contributions to this repository are licensed under the MIT License (see LICENSE file).

By contributing, you agree that your contributions can be used under this license.

---

## Questions or Concerns?

If you have questions about contributing, please open a GitHub issue with the `question` label.

Thank you for helping advance mathematical research!
