"""Degree-constrained tree generation (Otter's centroid/bicentroid method).

Free trees with max degree <= 4, each generated exactly once:
- unicentroidal: root at the centroid; its branches have <= n//2 nodes;
- bicentroidal (n even): unordered pair of rooted n/2-node trees.
Non-root nodes have out-degree <= 3 (parent + children <= 4);
the centroid has out-degree <= 4. Codes are nested tuples in
canonical (nondecreasing) order.
"""
from functools import lru_cache

_code_cache = {}

def rooted_list(n, max_out):
    """All rooted-tree codes with n nodes, root out-degree <= max_out,
    deeper nodes out-degree <= 3. Sorted canonical order."""
    key = (n, max_out)
    if key in _code_cache:
        return _code_cache[key]
    codes = []
    if n == 1:
        codes.append(())
    else:
        for k in range(1, min(max_out, n - 1) + 1):
            for combo in _fill(n - 1, k, (), None, n - 1):
                codes.append(combo)
    codes.sort()
    _code_cache[key] = codes
    return codes

def _fill(rem, k, lo, hi, max_size):
    """Nondecreasing k-tuples of rooted codes (out-degree <= 3),
    total nodes rem, each code in [lo, hi], each part size <= max_size."""
    if k == 0:
        if rem == 0:
            yield ()
        return
    for size in range(1, min(rem - (k - 1), max_size) + 1):
        for code in rooted_list(size, 3):
            if code < lo:
                continue
            if hi is not None and code > hi:
                break
            for rest in _fill(rem - size, k - 1, code, hi, max_size):
                yield (code,) + rest

_size_cache = {(): 1}

def _nodes(code):
    if code not in _size_cache:
        _size_cache[code] = 1 + sum(_nodes(c) for c in code)
    return _size_cache[code]

def free_bounded(n):
    """Yield ('C', branches) / ('B', a, b) codes, one per free tree."""
    if n == 1:
        yield ("C",)
        return
    for k in range(1, 5):
        for combo in _fill(n - 1, k, (), None, n // 2):
            if n % 2 == 0 and any(_nodes(b) == n // 2 for b in combo):
                continue  # bicentroidal: handled by the pair loop
            yield ("C",) + combo
    if n % 2 == 0:
        half = rooted_list(n // 2, 3)
        for i, a in enumerate(half):
            for b in half[i:]:
                yield ("B", a, b)

def count_bounded(n):
    return sum(1 for _ in free_bounded(n))

def count_free(n):
    """Count free trees max-degree<=4 WITHOUT generating (DP over the
    same centroid/bicentroid decomposition). Fast to n=40+."""
    from functools import lru_cache
    if n == 1:
        return 1
    types = []
    for s in range(1, n // 2 + 1):
        for code in rooted_list(s, 3):
            types.append((s, code))
    types.sort(key=lambda t: t[1])
    @lru_cache(maxsize=None)
    def fill(rem, k, lo):
        if k == 0:
            return 1 if rem == 0 else 0
        if k > rem:
            return 0
        tot = 0
        for t in range(lo, len(types)):
            s, _ = types[t]
            if s > rem - (k - 1):
                continue
            if n % 2 == 0 and s == n // 2:
                continue  # bicentroidal: counted in pairs
            tot += fill(rem - s, k - 1, t)
        return tot
    total = sum(fill(n - 1, k, 0) for k in range(1, 5))
    if n % 2 == 0:
        m = len(rooted_list(n // 2, 3))
        total += m * (m + 1) // 2
    return total
