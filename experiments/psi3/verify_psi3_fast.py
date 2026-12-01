#!/usr/bin/env python3
"""
Simplified Ψ_k Enumeration for v=3 (fast verification)

This is a faster version that tests v=3 (N=6 variables, 6 paths) instead of v=4.
Good for quick verification before running the full v=4 version.
"""

import json
from itertools import permutations, combinations

def vertices_to_edges(vertices):
    """Convert a permutation of vertices to an edge set representation."""
    edge_set = set()
    for i in range(len(vertices) - 1):
        edge_set.add((vertices[i], vertices[i + 1]))
    return frozenset(edge_set)

def generate_all_paths(v):
    """Generate all directed Hamiltonian paths for a v-vertex complete graph."""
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

def compute_H_v(v, paths):
    """Compute truth table for H_v."""
    edges = all_edges(v)
    H_v = {}
    
    for idx in range(1 << len(edges)):
        edge_set = set()
        for i, edge in enumerate(edges):
            if idx & (1 << i):
                edge_set.add(edge)
        edge_set = frozenset(edge_set)
        
        H_v[idx] = any(path.issubset(edge_set) for path in paths)
    
    return H_v

def compute_P_e(v, paths, e, edges, H_v):
    """Compute truth table for P_e."""
    P_e = {}
    
    for idx in range(1 << len(edges)):
        edge_set = set()
        for i, edge in enumerate(edges):
            if idx & (1 << i):
                edge_set.add(edge)
        
        if e not in edge_set:
            P_e[idx] = False
            continue
        
        if not H_v[idx]:
            P_e[idx] = False
            continue
        
        edge_set_without_e = edge_set - {e}
        idx_without_e = 0
        for i, edge in enumerate(edges):
            if edge in edge_set_without_e:
                idx_without_e |= (1 << i)
        
        P_e[idx] = not H_v[idx_without_e]
    
    return P_e

def compute_psi_k(func_table, k, v, edges):
    """Compute Ψ_k for a function: max number of distinct residuals."""
    n = len(edges)
    if k > n or k < 0:
        return 0
    
    max_residuals = 0
    
    for exclude_var in range(n):
        restriction_vars = [i for i in range(n) if i != exclude_var]
        if k > len(restriction_vars):
            continue
        
        residuals_distinct = set()
        
        for restricted_indices in combinations(restriction_vars, k):
            restricted_set = set(restricted_indices)
            restricted_list = sorted(restricted_indices)
            free_vars = [i for i in range(n) if i not in restricted_set]
            
            for assignment in range(1 << k):
                residual_sig = []
                
                for free_idx in range(1 << (n - k)):
                    full_idx = 0
                    free_bit_pos = 0
                    
                    for var_idx in range(n):
                        if var_idx in restricted_set:
                            bit_pos = restricted_list.index(var_idx)
                            if assignment & (1 << bit_pos):
                                full_idx |= (1 << var_idx)
                        else:
                            if free_idx & (1 << free_bit_pos):
                                full_idx |= (1 << var_idx)
                            free_bit_pos += 1
                    
                    residual_sig.append(func_table[full_idx])
                
                # Check if exclude_var is essential
                if exclude_var not in free_vars:
                    # exclude_var is in the restricted set, skip
                    continue
                
                exclude_bit_pos = free_vars.index(exclude_var)
                essential = False
                
                for free_idx in range(1 << (n - k)):
                    free_idx_flipped = free_idx ^ (1 << exclude_bit_pos)
                    if free_idx < free_idx_flipped and len(residual_sig) > free_idx_flipped:
                        if residual_sig[free_idx] != residual_sig[free_idx_flipped]:
                            essential = True
                            break
                
                if essential:
                    residuals_distinct.add(tuple(residual_sig))
        
        max_residuals = max(max_residuals, len(residuals_distinct))
    
    return max_residuals

def main():
    """Main experiment: v=3 (fast version)."""
    v = 3
    edges = all_edges(v)
    n = len(edges)  # Should be 6
    
    print(f"Configuration: v={v}, N={n} variables")
    print(f"Number of edges: {n}")
    
    # Generate all Hamiltonian paths
    paths = generate_all_paths(v)
    print(f"Number of Hamiltonian paths: {len(paths)}")
    assert len(paths) == 6, f"Expected 6 paths for v=3, got {len(paths)}"
    
    # Compute truth tables
    print("Computing truth tables...")
    H_3 = compute_H_v(v, paths)
    P_e = compute_P_e(v, paths, (0, 1), edges, H_3)
    
    print(f"H_3: {sum(1 for x in H_3.values() if x)} true points out of {len(H_3)}")
    print(f"P_e: {sum(1 for x in P_e.values() if x)} true points out of {len(P_e)}")
    
    # Compute Ψ_k
    print("\nComputing Ψ_k residuals...")
    psi_H3 = {}
    psi_Pe = {}
    
    for k in range(n + 1):
        psi_H3[k] = compute_psi_k(H_3, k, v, edges)
        psi_Pe[k] = compute_psi_k(P_e, k, v, edges)
        print(f"k={k}: Ψ_k(H_3)={psi_H3[k]}, Ψ_k(P_e)={psi_Pe[k]}")
    
    # Display results
    print("\n" + "="*50)
    print(f"Ψ_k Enumeration for v={v}, e=(0,1)")
    print("="*50)
    print(f"{'k':<5} {'H_3':<10} {'P_e':<10}")
    print("-"*50)
    
    for k in range(n + 1):
        h3_val = psi_H3.get(k, 0)
        pe_val = psi_Pe.get(k, 0)
        print(f"{k:<5} {h3_val:<10} {pe_val:<10}")
    
    # Save results to JSON
    results = {
        "configuration": {
            "v": v,
            "n": n,
            "critical_edge": [0, 1],
            "note": "Fast v=3 version"
        },
        "paths_count": len(paths),
        "psi_k": {
            "H_3": psi_H3,
            "P_e": psi_Pe
        }
    }
    
    output_file = "results_v3.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\nResults saved to {output_file}")
    return results

if __name__ == "__main__":
    main()
