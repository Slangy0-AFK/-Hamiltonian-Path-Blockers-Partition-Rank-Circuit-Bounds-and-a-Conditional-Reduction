# Computational Verification Experiments

This directory contains reproducible experiments for verifying finite computational results.

---

## Experiment: Exact Ψ₃ Residual Enumeration

**Purpose**: Reproduce the exact computation of residual diversity for v=4.

**Location**: `psi3/`

### Files

- `verify_psi3.py`: Main verification script
- `expected_results.json`: Ground-truth results (to be generated and verified)

### How to Run

```bash
cd psi3
python verify_psi3.py
```

### What It Computes

For a 4-vertex complete directed graph with 12 edge variables:

1. Generates all 24 directed Hamiltonian paths
2. Constructs truth tables for:
   - H₄: Hamiltonian path function
   - P_e: Critical-edge function for edge (0, 1)
   - f₄: Exact-path slice
3. Enumerates all Ψ_k residuals for k = 0, 1, 2, ..., 11
4. Counts distinct residual functions at each k
5. Reports exact results and saves to JSON

### Expected Output

```
Configuration: v=4, N=12 variables
Edges: [(0, 1), (0, 2), ...]
Number of Hamiltonian paths: 24

Computing truth tables...
H_4: [count] true points
P_e: [count] true points
f_4: [count] true points

Enumerating Ψ_3 residuals...

============================================================
Exact Ψ_3 Enumeration for v=4, e=(0,1)
============================================================
k     H_4        P_e        f_4
------------------------------------------------------------
0     1          1          1
1     22         22         22
2     220        220        169
3     1298       1291       503
...
```

### Interpretation

The numbers represent:
- **k**: Restriction size (number of variables fixed)
- **H_4**: Distinct residuals of H_4 where the distinguished variable is essential
- **P_e**: Same for the critical-edge function
- **f_4**: Same for the exact-path slice

### Verification Checklist

After running, verify:

- [ ] 24 Hamiltonian paths generated
- [ ] 12 edge variables correctly identified
- [ ] H_4 truth table has ≥ 1 true point (at least one path exists)
- [ ] P_e ⊆ H_4 (P_e true points are subset of H_4)
- [ ] f_4 ⊆ H_4 (exact paths are subset of H_4)
- [ ] Results match expected values (see `expected_results.json`)
- [ ] No NaN, inf, or negative counts
- [ ] All counts are integers

---

## Experiment: Coefficient-Matrix Rank Verification

**Purpose**: Verify the exponential rank of the coefficient matrix for HP_v.

**Location**: `coefficient_rank/`

### Files

- `verify_rank.py`: Rank computation and verification

### How to Run

```bash
cd coefficient_rank
python verify_rank.py --v 4
```

### What It Computes

For v=4 (and optionally larger v):

1. Generates all 24 Hamiltonian paths (edge sets)
2. Constructs the Hamiltonian-path polynomial HP_v
3. Builds the coefficient matrix M_{A,B}(HP_v) for the partition:
   - A_v: edges from {1} to {2, 3, 4}
   - B_v: remaining edges
4. Finds an identity submatrix of size 2^m × 2^m
5. Computes exact rank over the rationals
6. Verifies the lower bound: rank ≥ 2^⌊(v−2)/2⌋

### Expected Output

```
v=4: 
  Partition size: |A| = 3, |B| = 9
  Matrix dimensions: 8 x 512
  Expected rank ≥ 2^1 = 2
  Actual rank = [computed value]
  Status: PASS ✓

v=5:
  Partition size: |A| = 4, |B| = 16
  Matrix dimensions: 16 x 65536
  Expected rank ≥ 2^1 = 2
  Actual rank = [computed value]
  Status: PASS ✓

v=6:
  Partition size: |A| = 6, |B| = 24
  Matrix dimensions: 64 x 16777216
  Expected rank ≥ 2^2 = 4
  Actual rank = [computed value]
  Status: PASS ✓
```

### Notes

- For v ≥ 6, the matrix becomes very large (exponential in v)
- Use rational arithmetic (Python's `fractions` module) for exact computation
- For large v, consider using sparse matrix representations

---

## Test Data

**Location**: `test_data/`

This directory is intended to store precomputed results for reference:
- Small-instance truth tables
- Coefficient matrices (for small v)
- Residual enumerations

---

## Running All Experiments

```bash
# From experiments/ directory
python psi3/verify_psi3.py --output psi3/results.json
python coefficient_rank/verify_rank.py --v 4 --output coefficient_rank/results.json

# Check all results
echo "Experiment results:"
cat psi3/results.json
cat coefficient_rank/results.json
```

---

## Validation Criteria

For each experiment to pass, results must:

1. **Deterministic**: Same input → same output every time
2. **Exact**: Use exact arithmetic (not floating-point for counts)
3. **Reproducible**: Code must be version-controlled and runnable on standard Python 3.8+
4. **Documented**: Each script must have clear parameter documentation
5. **Verified**: Results must match expected values (ground truth in JSON files)
6. **Fast**: Should complete in < 1 minute for v ≤ 5

---

## Expected Results Storage

Each experiment should save results in JSON format:

```json
{
  "experiment": "psi_3_enumeration",
  "parameters": {
    "v": 4,
    "n": 12,
    "critical_edge": [0, 1]
  },
  "results": {
    "paths_count": 24,
    "psi_3": {
      "H_4": {"0": 1, "1": 22, "2": 220, ...},
      "P_e": {"0": 1, "1": 22, "2": 220, ...},
      "f_4": {"0": 1, "1": 22, "2": 169, ...}
    }
  },
  "metadata": {
    "timestamp": "2024-01-01T00:00:00Z",
    "python_version": "3.9",
    "script_version": "v1"
  }
}
```

---

## Troubleshooting

### Script Crashes

- Verify Python 3.8+ is installed
- Check all imports are available (no external packages needed for psi3 script)
- Run with `python -u` for unbuffered output

### Wrong Results

- Verify v and edge parameters match expected values
- Check that path enumeration generates exactly v! paths
- Manually verify a few residuals for correctness

### Memory Issues (large v)

- For v ≥ 6, coefficient matrix becomes very large
- Consider using sparse matrix formats
- May need to increase Python's recursion limit

---

## Next Experiments to Implement

- [ ] Exact representation-theoretic rank calculation (for Proof 4)
- [ ] Unate residual enumeration (for Proof 5)
- [ ] Measure comparison across multiple functions (AND, OR, XOR, majority)
- [ ] Circuit simulation verification for small instances
- [ ] Lean formal proof verification (optional)

---

## Status

**Current Implementations**: ✅ Ψ₃ enumeration (psi3)

**Planned Implementations**: Coefficient rank verification (coefficient_rank)

**Testing**: Experiments should be run before claiming any result is "verified."
