"""Audit page-counted isomer census: recompute via count_dp and bank
confirmed n into results/census_dp.json. Exit nonzero on any mismatch."""
import json, sys
from count_dp import count_free
POOL = "/data/data/com.termux/files/home/storage/AiAgent/genetic-code-optimality/results/pool.json"
pool = json.load(open(POOL))
iso = ((pool.get("pools") or {}).get("isomer") or {})
E, conf = iso.get("E", {}), iso.get("conf", {})
if not E:
    print("no isomer counts in pool yet")
    raise SystemExit(0)
bad = []
for k, sig in E.items():
    n = int(k)
    if str(count_free(n)) != sig:
        bad.append(n)
if bad:
    print("MISMATCH at n=" + str(bad))
    raise SystemExit(1)
ready = sorted(int(k) for k in conf)
print("all %d pool values recompute clean; confirmed: %d (n=%d..%d)" % (len(E), len(ready), ready[0], ready[-1]))
if len(sys.argv) > 1 and sys.argv[1] == "bank":
    ap = "/data/data/com.termux/files/home/storage/AiAgent/isomer-census/results/census_dp.json"
    out = {int(k): v for k, v in json.load(open(ap)).items()}
    for n in ready:
        out[n] = str(count_free(n))
    json.dump({str(k): out[k] for k in sorted(out)}, open(ap, "w"), indent=1)
    print("banked %d confirmed into census_dp.json" % len(ready))
