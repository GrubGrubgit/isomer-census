"""Background census extension: count_free(n) for n = 25..40, resumable.
Usage: nohup python3 src/sweep_counts.py >> logs/counts.log 2>&1 &
Killed by LMK? Just relaunch: it skips n already in results/census_dp.json.
"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from ctree import count_free
OUT = os.path.join(os.path.dirname(__file__), "..", "results", "census_dp.json")
def load():
    if os.path.exists(OUT):
        with open(OUT) as f:
            return json.load(f)
    return {}
def main(lo=25, hi=40):
    known = load()
    for n in range(lo, hi + 1):
        if str(n) in known:
            continue
        t0 = time.time()
        known[str(n)] = count_free(n)
        with open(OUT, "w") as f:
            json.dump(known, f, indent=1)
        print("n=%d count=%d secs=%.0f" % (n, known[str(n)], time.time() - t0), flush=True)
if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:]))
