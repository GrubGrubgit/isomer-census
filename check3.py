import time
from src.ctree import count_free
for n in (24, 25):
    t0 = time.time()
    print(n, count_free(n), '%.0fs' % (time.time() - t0), flush=True)
