"""Alcohol isomers: an alcohol is a carbon skeleton with one distinguished
C-OH carbon. Root the skeleton at that carbon: the root has <= 3 carbon
neighbors, deeper nodes out-degree <= 3. So alcohols(n) = rooted trees
with n nodes and max out-degree 3, split by root out-degree 1/2/3 =
primary/secondary/tertiary. Oracles: A000599 (secondary), A000600
(tertiary); total = primary + secondary + tertiary by construction."""
from functools import lru_cache
from ctree import rooted_list

def _count_parts(rem, k, lo, max_size):
    @lru_cache(maxsize=None)
    def rec(r, kk, lo_code):
        if kk == 0:
            return 1 if r == 0 else 0
        tot = 0
        for size in range(1, min(r - (kk - 1), max_size) + 1):
            for code in rooted_list(size, 3):
                if code < lo_code:
                    continue
                tot += rec(r - size, kk - 1, code)
        return tot
    return rec(rem, k, lo)

def alcohol_classes(n):
    """(total, primary, secondary, tertiary) for C(n)H(2n+1)OH."""
    if n == 1:
        return (1, 1, 0, 0)
    primary = len(rooted_list(n - 1, 3))
    secondary = _count_parts(n - 1, 2, (), n - 1)
    tertiary = _count_parts(n - 1, 3, (), n - 1)
    return (primary + secondary + tertiary, primary, secondary, tertiary)

if __name__ == "__main__":
    import json, os, sys
    n_max = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    outfile = sys.argv[2] if len(sys.argv) > 2 else None
    out = {}
    if outfile and os.path.exists(outfile):
        out = {int(k): v for k, v in json.load(open(outfile)).items()}
    for n in range(1, n_max + 1):
        if n in out:
            continue
        t, p, s, tt = alcohol_classes(n)
        out[n] = {"total": t, "primary": p, "secondary": s, "tertiary": tt}
        print("n=%d total=%d (1:%d 2:%d 3:%d)" % (n, t, p, s, tt), flush=True)
        if outfile:
            json.dump(out, open(outfile, "w"), indent=1)
