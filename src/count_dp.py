"""Alkane census by pure-count DP (no tree generation).
Same totals as ctree.count_free: multiset counting is order-independent,
so grouping types by size (with the bicentroidal s==n//2 exclusion and the
s<=n//2 type bound) gives identical counts. Verified 1..27 vs banked
oracles; spot-checked 28..50 vs OEIS A000602 b-file.
"""
import json, sys
from functools import lru_cache
from math import comb

Rmemo = {1: 1}

def R(s):
    if s < 1:
        return 0
    if s in Rmemo:
        return Rmemo[s]
    t = 0
    for k in range(0, min(3, s - 1) + 1):
        t += M(k, s - 1, 1, s - 1, -1)
    Rmemo[s] = t
    return t

@lru_cache(maxsize=None)
def M(k, m, minS, smax, excl):
    if k == 0:
        return 1 if m == 0 else 0
    t = 0
    for s in range(minS, min(m - k + 1, smax) + 1):
        if s == excl:
            continue
        ts = R(s)
        if ts == 0:
            continue
        for c in range(1, k + 1):
            rem = m - c * s
            rest = k - c
            if rest == 0:
                if rem == 0:
                    t += comb(ts + c - 1, c)
            else:
                if rem < rest * (s + 1):
                    continue
                t += comb(ts + c - 1, c) * M(rest, rem, s + 1, smax, excl)
    return t

def count_free(n):
    if n == 1:
        return 1
    smax = n // 2
    excl = smax if n % 2 == 0 else -1
    uni = sum(M(k, n - 1, 1, smax, excl) for k in range(1, 5))
    bi = 0
    if n % 2 == 0:
        r = R(n // 2)
        bi = r * (r + 1) // 2
    return uni + bi

if __name__ == "__main__":
    known = {}
    for fn in ("results/census.json", "results/census_dp.json"):
        try:
            known.update({int(k): v for k, v in json.load(open(fn)).items()})
        except FileNotFoundError:
            pass
    bad = [n for n in range(1, 28) if count_free(n) != known.get(n)]
    print("mismatch 1..27:", bad if bad else "NONE")
    spots = {28: 617105614, 35: 493782952902, 40: 62481801147341, 50: 1117743651746953270}
    bad2 = [n for n, v in spots.items() if count_free(n) != v]
    print("mismatch spots:", bad2 if bad2 else "NONE")
