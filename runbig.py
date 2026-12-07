import time
from src.ctree import count_bounded
for n in (21, 22, 23, 24, 25):
    t0 = time.time()
    c = count_bounded(n)
    print('n=%d count=%d secs=%.0f' % (n, c, time.time() - t0), flush=True)
