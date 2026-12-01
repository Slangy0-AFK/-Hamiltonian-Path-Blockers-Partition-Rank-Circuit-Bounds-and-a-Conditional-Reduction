# The Road to P ≠ NP

## Structural and Algebraic Approaches to Boolean Circuit Lower Bounds

This research project investigates whether directed Hamiltonian path requires
superpolynomial-size unrestricted Boolean circuits. For a fixed edge \(e\),
the critical-edge function \(P_e\) is true precisely when the input graph has
a Hamiltonian path and deleting \(e\) destroys every such path. A sufficiently
strong circuit lower bound for \(P_e\) would transfer to HAMPATH.

**No superpolynomial unrestricted Boolean circuit lower bound or proof of
\(P\ne NP\) is claimed.** In particular, exponential coefficient rank has
not been converted into the required circuit-size lower bound. Gate sharing
remains the central obstacle.

## Research status

| Research item | Status |
|---|---|
| Single-partition residual bound | Established |
| Multilinear degree identity | Established |
| Exponential coefficient-matrix rank | See [proof](proofs/03_exponential_coefficient_rank.md) |
| Representation-theoretic rank | Concrete matrix identification requires verification |
| Exact residual enumeration | Finite computation; the supplied table uses compacted coordinates, not named-variable residuals |
| Unate parity elimination | Established under the stated free-variable hypotheses |
| Proposed critical-edge unate residual identity | False as stated; see [counterexample](counterexamples/unate_filter_controls.md) |
| Circuit-chargeable residual measure | Open |
| Gate-sharing theorem | Open |
| Superpolynomial lower bounds for \(P_e\) and HAMPATH | Open |
| \(P\ne NP\) | Open |

The established results and failed approaches are separated in
[theorem status](research/theorem_status.md). Algebraic polynomials and Boolean
functions are distinct objects: a rank lower bound for a polynomial is not
automatically a Boolean circuit lower bound.

## Navigate

- [Definitions and notation](mathematics/definitions.md)
- [Proofs](proofs/01_single_partition_residual_bound.md) and
  [open problems](mathematics/open_problems.md)
- [Counterexamples](research/failed_approaches.md) and
  [current frontier](research/current_frontier.md)
- [Experiments and reproduction](experiments/README.md)
- [Lean formalization](formalization/README.md)
- [Paper](paper/main.tex) and [build instructions](paper/build_instructions.md)
- [Contribution guide](CONTRIBUTING.md)

The accompanying paper and experiments give their precise assumptions and
parameters. Finite enumerations do not establish asymptotic lower bounds.

## Reproducibility

From the repository root, run:

```sh
python3 experiments/residuals/enumerate.py --labeled
python3 experiments/residuals/enumerate.py --max-all-k
python3 experiments/coefficient_rank/verify_rank.py --max-v 8
python3 -m unittest discover -s experiments -p 'test_*.py'
cd formalization && lake build
```

In a separate shell, compile the paper with:

```sh
cd paper
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

See [experiments/README.md](experiments/README.md) for input sizes, expected
results and the coordinate-convention discrepancy;
[paper/build_instructions.md](paper/build_instructions.md) and the
[Lean guide](formalization/README.md) describe their required toolchains.

## Next research target

Develop a rigorous gate-sharing theorem that converts structural complexity
of the critical-edge function into unrestricted Boolean circuit-size lower
bounds. A proposal must state its assumptions, include a proof attempt and
survive tests on elementary polynomial-size controls.
