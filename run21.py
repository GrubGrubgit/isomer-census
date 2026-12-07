import time
from src.enumerate import alkane_skeletons
t0 = time.time()
c = sum(1 for _ in alkane_skeletons(21))
print('n21 count=%d secs=%.0f' % (c, time.time() - t0), flush=True)
