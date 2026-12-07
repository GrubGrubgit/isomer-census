"""Alkane isomer enumeration: free trees on n nodes, max degree <= 4."""
import networkx as nx
from networkx import nonisomorphic_trees  # (module renamed to generators.nonisomorphic_trees in nx 3.x)

# OEIS A000602: number of alkane structural isomers C(n)H(2n+2).
OEIS_A000602 = {
    1: 1, 2: 1, 3: 1, 4: 2, 5: 3, 6: 5, 7: 9, 8: 18, 9: 35,
    10: 75, 11: 159, 12: 355, 13: 802, 14: 1858, 15: 4347,
    16: 10359, 17: 24894, 18: 60523,
}

def alkane_skeletons(n):
    """Yield carbon skeletons for C(n)H(2n+2) as sorted edge lists.
    One representative per isomorphism class (networkx generates each free
    tree exactly once); kept iff every carbon has degree <= 4."""
    if n == 1:
        yield []
        return
    for T in nonisomorphic_trees(n):
        if max(d for _, d in T.degree()) <= 4:
            yield sorted(sorted(e) for e in T.edges())

def census(n_max):
    """Return {n: isomer count} for 1..n_max."""
    out = {}
    for n in range(1, n_max + 1):
        out[n] = sum(1 for _ in alkane_skeletons(n))
    return out

if __name__ == "__main__":
    import json, sys
    n_max = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    c = census(n_max)
    print(json.dumps(c))
    bad = {n: (c[n], OEIS_A000602[n]) for n in c if OEIS_A000602.get(n) != c[n]}
    if bad:
        print("MISMATCH vs OEIS A000602: " + json.dumps(bad), file=sys.stderr)
        sys.exit(1)
    print("all match OEIS A000602", file=sys.stderr)
