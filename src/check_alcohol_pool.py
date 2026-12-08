"""Audit page-counted alcohol classes: recompute via count_dp R/M and bank
confirmed n into results/alcohols.json. Exit nonzero on any mismatch."""
import json, os, sys
from count_dp import R, M
POOL = "/data/data/com.termux/files/home/storage/AiAgent/genetic-code-optimality/results/pool.json"
def classes(n):
    if n == 1:
        return (1, 1, 0, 0)
    p = R(n - 1)
    s = M(2, n - 1, 1, n - 1, -1)
    t = M(3, n - 1, 1, n - 1, -1)
    return (p + s + t, p, s, t)
pool = json.load(open(POOL))
alc = ((pool.get("pools") or {}).get("alcohol") or {})
E, conf = alc.get("E", {}), alc.get("conf", {})
if not E:
    print("no alcohol counts in pool yet")
    raise SystemExit(0)
bad = []
for k, sig in E.items():
    n = int(k)
    t, p, s, tt = classes(n)
    want = "%d|%d|%d|%d" % (t, p, s, tt)
    if sig != want:
        bad.append(n)
if bad:
    print("MISMATCH at n=" + str(bad))
    raise SystemExit(1)
ready = sorted(int(k) for k in conf)
print("all %d pool values recompute clean; confirmed: %s" % (len(E), ready))
if len(sys.argv) > 1 and sys.argv[1] == "bank":
    ap = "/data/data/com.termux/files/home/storage/AiAgent/isomer-census/results/alcohols.json"
    out = {int(k): v for k, v in json.load(open(ap)).items()}
    for n in ready:
        t, p, s, tt = classes(n)
        out[n] = {"total": t, "primary": p, "secondary": s, "tertiary": tt}
    json.dump(out, open(ap, "w"), indent=1)
    print("banked %d confirmed into alcohols.json" % len(ready))
