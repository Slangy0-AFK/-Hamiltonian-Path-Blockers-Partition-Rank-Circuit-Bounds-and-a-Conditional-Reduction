#!/usr/bin/env python3
"""
Exact Ψ₃ Enumeration for Directed Hamiltonian Path

Reproduces the exact finite computation for v=4, N=12, e=(0,1).

This script:
1. Generates all directed Hamiltonian paths for a 4-vertex graph
2. Constructs H_4, P_e, and f_4 as truth tables
3. Enumerates all Ψ_3 residuals for each k
4. Counts distinct residuals
5. Reports exact results
"""

import json
import sys
from itertools import permutations, combinations
from collections import defaultdict

def vertices_to_edges(vertices):
    """Convert a permutation of vertices to an edge set representation."""
    edge_set = set()
    for i in range(len(vertices) - 1):
        edge_set.add((vertices[i], vertices[i + 1]))
    return frozenset(edge_set)

def generate_all_paths(v):
    """Generate all directed Hamiltonian paths for a v-vertex complete graph.
    
    Returns list of frozensets, each representing an edge set of a path.
    """
    vertices = list(range(v))
    paths = []
    for perm in permutations(vertices):
        edge_set = vertices_to_edges(perm)
        paths.append(edge_set)
    return paths

def all_edges(v):
    """Generate all possible directed edges for a v-vertex complete graph."""
    edges = []
    for i in range(v):
        for j in range(v):
            if i != j:
                edges.append((i, j))
    return edges

def edge_set_to_index(edge_set, edges):
    """Convert an edge set to a binary vector index."""
    index = 0
    for i, edge in enumerate(edges):
        if edge in edge_set:
            index |= (1 << i)
    return index

def compute_H_v(v, paths):
    """Compute truth table for H_v (Hamiltonian Path function).
    
    Returns dictionary: edge_set_index -> Boolean value
    """
    edges = all_edges(v)
    H_v = {}
    
    # Enumerate all possible 2^N edge sets
    for idx in range(1 << len(edges)):
        # Reconstruct edge set from binary representation
        edge_set = set()
        for i, edge in enumerate(edges):
            if idx & (1 << i):
                edge_set.add(edge)
        edge_set = frozenset(edge_set)
        
        # H_v = 1 iff the edge set contains at least one Hamiltonian path
        H_v[idx] = any(path.issubset(edge_set) for path in paths)
    
    return H_v

def compute_P_e(v, paths, e):
    """Compute truth table for P_e (critical edge function).
    
    P_e(x) = H_v(x) AND NOT H_v(x with e removed)
    """
    edges = all_edges(v)
    H_v = compute_H_v(v, paths)
    P_e = {}
    
    for idx in range(1 << len(edges)):
        # Check if edge e is in the edge set
        edge_set = set()
        for i, edge in enumerate(edges):
            if idx & (1 << i):
                edge_set.add(edge)
        
        if e not in edge_set:
            P_e[idx] = False
            continue
        
        # H_v(x) must be true
        if not H_v[idx]:
            P_e[idx] = False
            continue
        
        # H_v(x with e = 0) must be false
        # Remove edge e from the set
        edge_set_without_e = edge_set - {e}
        idx_without_e = edge_set_to_index(edge_set_without_e, edges)
        
        P_e[idx] = not H_v[idx_without_e]
    
    return P_e

def compute_f_v(v, paths):
    """Compute truth table for f_v (exact path slice).
    
    f_v(x) = H_v(x) AND (Hamming weight of x = v-1)
    """
    edges = all_edges(v)
    H_v = compute_H_v(v, paths)
    f_v = {}
    
    for idx in range(1 << len(edges)):
        # Count set bits (Hamming weight)
        weight = bin(idx).count('1')
        
        # f_v = 1 iff H_v(x) = 1 AND weight = v-1
        f_v[idx] = H_v[idx] and (weight == v - 1)
    
    return f_v

def psi_k_residuals(func_table, k, v, edges, exclude_var=None):
    """Enumerate distinct residuals for Ψ_k measure (optimized).
    
    For a given function and restriction size k:
    - Choose k variables to restrict (exclude specified variable if given)
    - Find all distinct residual functions
    - Count how many have the excluded variable essential
    
    Returns the count of distinct residuals where the excluded variable is essential.
    """
    n = len(edges)
    residuals_distinct = set()
    
    # Enumerate all size-k restrictions (not including exclude_var if specified)
    if exclude_var is None:
        restriction_vars = list(range(n))
    else:
        restriction_vars = [i for i in range(n) if i != exclude_var]
    
    if k > len(restriction_vars):
        return 0
    
    for restricted_indices in combinations(restriction_vars, k):
        restricted_set = set(restricted_indices)
        restricted_list = sorted(restricted_indices)
        
        # Enumerate all 2^k assignments to these variables
        for assignment in range(1 << k):
            # Compute the residual function signature (compressed)
            # Instead of storing full table, store a hash/signature
            residual_sig = []
            
            for free_idx in range(1 << (n - k)):
                # Reconstruct full assignment
                full_idx = 0
                free_bit_pos = 0
                
                for var_idx in range(n):
                    if var_idx in restricted_set:
                        # Use bit from assignment
                        bit_pos = restricted_list.index(var_idx)
                        if assignment & (1 << bit_pos):
                            full_idx |= (1 << var_idx)
                    else:
                        # Use bit from free_idx
                        if free_idx & (1 << free_bit_pos):
                            full_idx |= (1 << var_idx)
                        free_bit_pos += 1
                
                residual_sig.append(func_table[full_idx])
            
            # Check if exclude_var is essential in this residual
            if exclude_var is None:
                residuals_distinct.add(tuple(residual_sig))
            else:
                # exclude_var is in the free variables (since we excluded it from restricted set)
                # Compute the essential-variable property
                essential = False
                exclude_bit_pos = sum(1 for i in restriction_vars if i < exclude_var)
                
                for free_idx in range(1 << (n - k)):
                    free_idx_flipped = free_idx ^ (1 << exclude_bit_pos)
                    if free_idx != free_idx_flipped and free_idx < free_idx_flipped:
                        if residual_sig[free_idx] != residual_sig[free_idx_flipped]:
                            essential = True
                            break
                
                if essential:
                    residuals_distinct.add(tuple(residual_sig))
    
    return len(residuals_distinct)

def enumerate_psi_3(func_table, v, edges):
    """Enumerate Ψ_3 for all k values and all variables.
    
    Returns dictionary: k -> max_i Ψ_3(f; k, i)
    """
    results = defaultdict(int)
    n = len(edges)
    
    for k in range(n + 1):
        max_residuals = 0
        for exclude_var in range(n):
            count = psi_k_residuals(func_table, k, v, edges, exclude_var)
            max_residuals = max(max_residuals, count)
        results[k] = max_residuals
    
    return dict(results)

def main():
    """Main experiment: reproduce exact Ψ₃ for v=4."""
    v = 4
    edges = all_edges(v)
    n = len(edges)  # Should be 12
    
    print(f"Configuration: v={v}, N={n} variables")
    print(f"Edges: {edges}")
    
    # Generate all Hamiltonian paths
    paths = generate_all_paths(v)
    print(f"Number of Hamiltonian paths: {len(paths)}")
    assert len(paths) == 24, f"Expected 24 paths for v=4, got {len(paths)}"
    
    # Compute truth tables
    print("\nComputing truth tables...")
    H_4 = compute_H_v(v, paths)
    P_e = compute_P_e(v, paths, (0, 1))  # Critical edge (0, 1)
    f_4 = compute_f_v(v, paths)
    
    print(f"H_4: {sum(1 for x in H_4.values() if x)} true points")
    print(f"P_e: {sum(1 for x in P_e.values() if x)} true points")
    print(f"f_4: {sum(1 for x in f_4.values() if x)} true points")
    
    # Enumerate Ψ_3 residuals
    print("\nEnumerating Ψ_3 residuals...")
    psi_3_H4 = enumerate_psi_3(H_4, v, edges)
    psi_3_Pe = enumerate_psi_3(P_e, v, edges)
    psi_3_f4 = enumerate_psi_3(f_4, v, edges)
    
    # Display results
    print("\n" + "="*60)
    print(f"Exact Ψ_3 Enumeration for v={v}, e=(0,1)")
    print("="*60)
    print(f"{'k':<5} {'H_4':<10} {'P_e':<10} {'f_4':<10}")
    print("-"*60)
    
    max_k = max(len(psi_3_H4), len(psi_3_Pe), len(psi_3_f4))
    for k in range(max_k):
        h4_val = psi_3_H4.get(k, 0)
        pe_val = psi_3_Pe.get(k, 0)
        f4_val = psi_3_f4.get(k, 0)
        print(f"{k:<5} {h4_val:<10} {pe_val:<10} {f4_val:<10}")
    
    # Save results to JSON
    results = {
        "configuration": {
            "v": v,
            "n": n,
            "critical_edge": [0, 1]
        },
        "paths_count": len(paths),
        "psi_3": {
            "H_4": psi_3_H4,
            "P_e": psi_3_Pe,
            "f_4": psi_3_f4
        }
    }
    
    output_file = "results.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\nResults saved to {output_file}")
    
    return results

if __name__ == "__main__":
    main()
