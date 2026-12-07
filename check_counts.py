import time
from src.ctree import count_free, count_bounded
for n in range(1, 24):
    a, b = count_free(n), count_bounded(n)
    assert a == b, (n, a, b)
print('agree to 23', flush=True)
for n in (24, 25, 26, 27, 28, 29, 30):
    t0 = time.time()
    print(n, count_free(n), '%.0fs' % (time.time() - t0), flush=True)
